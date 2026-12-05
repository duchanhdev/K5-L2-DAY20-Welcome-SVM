"""Pre-label clip Day 20 bằng SAM 3 (gõ chữ -> mọi instance + mask), xuất CVAT for video 1.1.

Lớp sinh ra (theo guideline v0 của nhóm):
  traffic_light, traffic_sign -> rectangle (hộp bao mask)
  crosswalk                   -> polygon (viền mask)
  lane, road_curb             -> polyline (đường tâm mask, đi từ gần ra xa)
Hậu xử lý mỗi frame: NMS theo mask trong cùng lớp; gộp các sọc vạch qua đường; bỏ "vạch làn" nằm trên
vạch qua đường; gộp các đoạn vạch đứt thẳng hàng thành một vạch; gán vị trí L1/R1/L2/R2 theo x ở đáy ảnh.
Nối track giữa các frame bằng IoU/khoảng cách tâm trong cùng lớp (cho phép hụt 1 frame); thuộc tính
không đổi (mutable=false) lấy theo đa số trong track.

SAM 3 là model gated: xin quyền tại https://huggingface.co/facebook/sam3 rồi `hf auth login`.
Chạy trong môi trường có torch + transformers>=5 (vd. .venv của Day 08):
    python tools/prelabel_sam3.py --team WELCOME --out data/prelabel_sam3 data/clips/clip_086.mp4 ...
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))
from svmlab.cvat_video import Shape, Track, Video, write  # noqa: E402
from prelabel_yoloe import MIN_FRAMES, MIN_SIDE, iou, light_color, link_score, simplify  # noqa: E402

# prompt -> (lớp Road v2.0, ngưỡng điểm riêng)
PROMPTS = {
    "traffic light": ("traffic_light", 0.40),
    "traffic sign": ("traffic_sign", 0.40),
    "crosswalk": ("crosswalk", 0.45),
    "lane marking": ("lane", 0.40),
    "curb": ("road_curb", 0.45),
}
# prompt phụ: không sinh nhãn, chỉ cho điểm để phân nhóm biển (QCVN 41) và loại vật không gán (R-SIGN-02)
AUX = {
    "nopark": "no parking sign",
    "redcirc": "red circle prohibitory traffic sign",
    "bluecirc": "blue circle mandatory traffic sign",
    "tri": "triangle warning traffic sign",
    "info": "blue rectangular road information sign",
    "shop": "shop signboard",
    "back": "back of a traffic sign",
}
AUX_THR = 0.2
ROW_STEP = 12  # px giữa hai điểm khi lấy đường tâm của mask vạch
MAX_PTS = 6    # R-LANE-01: polyline 3-6 điểm; R-MARK-01: polygon 4-6 điểm


def mask_bbox(mask: np.ndarray) -> tuple[float, float, float, float] | None:
    ys, xs = np.nonzero(mask)
    if len(xs) == 0:
        return None
    return float(xs.min()), float(ys.min()), float(xs.max() + 1), float(ys.max() + 1)


def _band_centerline(mask: np.ndarray) -> list[tuple[float, float]]:
    ys, xs = np.nonzero(mask)
    pts = []
    for y in range(int(ys.max()), int(ys.min()) - 1, -ROW_STEP):
        band = xs[(ys <= y) & (ys > y - ROW_STEP)]
        if len(band):
            pts.append((float(band.mean()), float(y)))
    return pts


def centerline(mask: np.ndarray) -> list[tuple[float, float]]:
    """Đường tâm của mask dạng dải, xếp từ dưới (gần) lên trên (xa).

    Mask đã gộp nhiều đoạn (vạch đứt) thì lấy tâm từng đoạn rồi nối theo thứ tự y, không lấy trung bình
    x của các đoạn khác nhau trên cùng một hàng (gây zigzag)."""
    n, lab, stats, _ = cv2.connectedComponentsWithStats(mask.astype(np.uint8))
    comps = [i for i in range(1, n) if stats[i, cv2.CC_STAT_AREA] >= 20]
    comps.sort(key=lambda i: -(stats[i, cv2.CC_STAT_TOP] + stats[i, cv2.CC_STAT_HEIGHT]))
    pts: list[tuple[float, float]] = []
    for i in comps:
        for x, y in _band_centerline(lab == i):
            if not pts or y < pts[-1][1]:  # luôn đi lên (ra xa)
                pts.append((x, y))
    if len(pts) > 2:  # bỏ điểm thừa nằm gần thẳng hàng
        approx = cv2.approxPolyDP(np.array(pts, np.float32).reshape(-1, 1, 2), 2.0, False)
        pts = [(float(x), float(y)) for x, y in approx.reshape(-1, 2)]
    return pts


def limit_points(pts: list, closed: bool, lo: int, hi: int = MAX_PTS) -> list:
    """Giảm số điểm về [lo, hi] bằng Douglas-Peucker; thiếu điểm thì chèn trung điểm."""
    arr = np.array(pts, np.float32).reshape(-1, 1, 2)
    eps = 1.0
    out = arr
    while len(out) > hi:
        out = cv2.approxPolyDP(arr, eps, closed)
        eps *= 1.4
    pts = [(float(x), float(y)) for x, y in out.reshape(-1, 2)]
    while not closed and 2 <= len(pts) < lo:
        i = max(range(len(pts) - 1), key=lambda k: abs(pts[k + 1][1] - pts[k][1]) + abs(pts[k + 1][0] - pts[k][0]))
        mid = ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
        pts.insert(i + 1, mid)
    return pts


def color_stats(hsv_pix: np.ndarray) -> dict[str, float]:
    """Tỉ lệ điểm ảnh đỏ / xanh dương / vàng (đã nới cho cảnh đêm) trong một vùng."""
    if hsv_pix.size == 0:
        return {"red": 0.0, "blue": 0.0, "yellow": 0.0, "green": 0.0}
    h, sat, v = hsv_pix[:, 0].astype(int), hsv_pix[:, 1].astype(int), hsv_pix[:, 2].astype(int)
    return {"red": float((((h < 10) | (h > 165)) & (sat > 90) & (v > 60)).mean()),
            "blue": float(((h >= 95) & (h <= 130) & (sat > 90) & (v > 40)).mean()),
            "yellow": float(((h >= 12) & (h <= 38) & (sat > 60) & (v > 80)).mean()),
            "green": float(((h >= 45) & (h <= 95) & (sat > 90) & (v > 80)).mean())}


def lane_attrs(frame: np.ndarray, mask: np.ndarray) -> dict[str, str]:
    ys, _ = np.nonzero(mask)
    span = ys.max() - ys.min() + 1
    covered = len(np.unique(ys)) / span  # vạch đứt để lại nhiều hàng trống
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)[mask]
    yellow = ((hsv[:, 0] >= 15) & (hsv[:, 0] < 35) & (hsv[:, 1] > 80)).mean() > 0.4
    return {"position": "other", "style": "dashed" if covered < 0.7 else "solid",
            "color": "yellow" if yellow else "white", "kind": "single"}


def to_shape(label: str, frame: np.ndarray, mask: np.ndarray, box) -> Shape | None:
    bw, bh = box[2] - box[0], box[3] - box[1]
    if label in ("traffic_light", "traffic_sign"):
        if min(bw, bh) < MIN_SIDE:
            return None
        attrs = ({"color": light_color(frame, box), "type": "vehicle"} if label == "traffic_light"
                 else {"group": "other"})
        return Shape("rectangle", [(box[0], box[1]), (box[2], box[3])], attrs)
    if label == "crosswalk":
        closed = cv2.morphologyEx(mask.astype(np.uint8), cv2.MORPH_CLOSE,
                                  cv2.getStructuringElement(cv2.MORPH_RECT, (41, 21)))
        cnts, _ = cv2.findContours(closed, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
        if not cnts:
            return None
        hull = cv2.convexHull(np.vstack(cnts)).reshape(-1, 2).astype(np.float32)  # vạch qua đường là vùng lồi
        h, w = frame.shape[:2]
        hull[:, 0] = hull[:, 0].clip(0, w)  # phần ngoài khung cắt theo mép ảnh
        hull[:, 1] = hull[:, 1].clip(0, h)
        pts = limit_points([tuple(p) for p in hull], True, 4)
        return Shape("polygon", pts) if len(pts) >= 4 else None
    pts = centerline(mask)
    if len(pts) < 2 or bh < 20:
        return None
    return Shape("polyline", limit_points(pts, False, 3), lane_attrs(frame, mask) if label == "lane" else {})


class Sam3:
    """Một lần mã hóa ảnh cho mỗi frame, dùng lại cho mọi prompt (nhanh hơn ~prompt lần)."""

    def __init__(self, model_id: str):
        import torch
        from transformers import Sam3Model, Sam3Processor

        self.torch = torch
        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.proc = Sam3Processor.from_pretrained(model_id)
        self.model = Sam3Model.from_pretrained(model_id).to(self.device).eval()
        self.text = {}

    def _text(self, phrase: str):
        if phrase not in self.text:
            self.text[phrase] = self.proc(text=phrase, return_tensors="pt").to(self.device)
        return self.text[phrase]

    def segment_all(self, rgb: np.ndarray, prompts: dict[str, float]) -> dict[str, list]:
        from PIL import Image

        img = Image.fromarray(rgb)
        inp = self.proc(images=img, return_tensors="pt").to(self.device)
        out_all = {}
        with self.torch.no_grad():
            vis = self.model.get_vision_features(pixel_values=inp.pixel_values)
            for phrase, thr in prompts.items():
                t = self._text(phrase)
                out = self.model(vision_embeds=vis, input_ids=t.input_ids, attention_mask=t.attention_mask)
                res = self.proc.post_process_instance_segmentation(
                    out, threshold=thr, mask_threshold=0.5, target_sizes=[img.size[::-1]])[0]
                masks = res["masks"].cpu().numpy().astype(bool) if len(res["masks"]) else []
                out_all[phrase] = list(zip(res["scores"].tolist(), masks))
        return out_all

    def segment(self, rgb: np.ndarray, phrase: str, threshold: float):
        return self.segment_all(rgb, {phrase: threshold})[phrase]


LANE_TOL = 6.0           # px: tâm của đoạn vạch phải nằm gần đường thẳng của đoạn kia (+1.5% theo y)
LANE_MAX_ANGLE = 0.17    # sin(10°): hai đoạn vạch cùng một đường thì gần song song
LANE_MIN_SLOPE = 0.25    # |vy| < 0.25 (~14° so với phương ngang) thì không phải vạch dọc (thường là vạch qua đường)


def mask_iou(a: np.ndarray, b: np.ndarray) -> float:
    inter = np.logical_and(a, b).sum()
    union = np.logical_or(a, b).sum()
    return float(inter / union) if union else 0.0


def nms(items: list, thr: float = 0.5) -> list:
    """Bỏ instance trùng trong cùng lớp: IoU mask > thr hoặc nằm gần trọn trong instance điểm cao hơn."""
    keep = []
    for sc, m in sorted(items, key=lambda x: -x[0]):
        area = m.sum()
        if all(mask_iou(m, k) < thr and np.logical_and(m, k).sum() < 0.8 * area for _, k in keep):
            keep.append((sc, m))
    return keep


def merge_crosswalk(items: list) -> list:
    """SAM 3 hay trả từng sọc riêng: gộp các sọc gần nhau thành một vạch qua đường."""
    if not items:
        return []
    union = np.zeros_like(items[0][1])
    for _, m in items:
        union |= m
    dil = cv2.dilate(union.astype(np.uint8), cv2.getStructuringElement(cv2.MORPH_RECT, (41, 21)))
    n, lab = cv2.connectedComponents(dil)
    out = []
    for i in range(1, n):
        comp = (lab == i) & union
        out.append((max(sc for sc, m in items if np.logical_and(m, comp).any()), comp))
    return out


def line_fit(mask: np.ndarray):
    ys, xs = np.nonzero(mask)
    vx, vy, x0, y0 = cv2.fitLine(np.stack([xs, ys], 1).astype(np.float32), cv2.DIST_L2, 0, 0.01, 0.01).ravel()
    if vy < 0:
        vx, vy = -vx, -vy
    return (float(vx), float(vy), float(xs.mean()), float(ys.mean()), float(ys.max() - ys.min() + 1),
            float(ys.min()), float(ys.max()))


def same_line(a, b) -> bool:
    long, short = (a, b) if a[4] >= b[4] else (b, a)
    vx, vy = long[0], long[1]
    overlap = min(a[6], b[6]) - max(a[5], b[5])
    if overlap > 0.3 * short[4]:  # hai đoạn cùng hàng y: là hai vạch song song, không phải một vạch đứt
        return False
    if short[4] > 30 and abs(vx * short[1] - vy * short[0]) > LANE_MAX_ANGLE:
        return False
    if vy < LANE_MIN_SLOPE:  # đoạn dài nằm ngang: không làm "trục" để gộp
        return False
    cx, cy = short[2] - long[2], short[3] - long[3]
    dist = (cx * cx + cy * cy) ** 0.5
    if dist > 1 and abs(cx * vy - cy * vx) / dist > LANE_MAX_ANGLE:  # nối hai tâm phải chạy dọc theo vạch
        return False
    for p, q in ((long, short), (short, long)):
        if p[4] < 15:  # đoạn quá ngắn: hướng không tin được
            continue
        d = abs((q[2] - p[2]) * p[1] - (q[3] - p[3]) * p[0])
        if d > LANE_TOL + 0.015 * q[3]:
            return False
    return True


def merge_lanes(items: list) -> list:
    """Gộp các đoạn của cùng một vạch đứt (thẳng hàng) thành một mask: R-TRK-01, vạch đứt là một polyline."""
    fits = [line_fit(m) for _, m in items]
    parent = list(range(len(items)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    ok = [[same_line(fits[i], fits[j]) for j in range(len(items))] for i in range(len(items))]
    members = {i: [i] for i in range(len(items))}
    # liên kết đầy đủ: chỉ gộp hai nhóm khi mọi cặp đoạn giữa hai nhóm đều thẳng hàng
    pairs = sorted((abs(fits[i][3] - fits[j][3]), i, j) for i in range(len(items)) for j in range(i + 1, len(items))
                   if ok[i][j])
    for _d, i, j in pairs:
        ri, rj = find(i), find(j)
        if ri != rj and all(ok[a][b] for a in members[ri] for b in members[rj]):
            parent[ri] = rj
            members[rj] += members.pop(ri)
    groups: dict[int, list[int]] = {}
    for i in range(len(items)):
        groups.setdefault(find(i), []).append(i)
    out = []
    for idx in groups.values():
        m = np.zeros_like(items[idx[0]][1])
        for i in idx:
            m |= items[i][1]
        out.append((max(items[i][0] for i in idx), m))
    return out


def row_x(mask: np.ndarray) -> dict[int, float]:
    ys, xs = np.nonzero(mask)
    out: dict[int, list] = {}
    for x, y in zip(xs, ys):
        out.setdefault(int(y) // 4, []).append(x)
    return {k: float(np.mean(v)) for k, v in out.items()}


def merge_double(items: list) -> tuple[list, set]:
    """R-LANE-02: hai vạch song song sát nhau (vạch kép) -> một mask, đánh dấu kind=double."""
    rx = [row_x(m) for _, m in items]
    used, out, doubles = set(), [], set()
    for i in range(len(items)):
        if i in used:
            continue
        for j in range(i + 1, len(items)):
            if j in used:
                continue
            common = sorted(set(rx[i]) & set(rx[j]))
            if len(common) < 0.5 * min(len(rx[i]), len(rx[j])) or len(common) < 8:
                continue
            d = np.median([abs(rx[i][k] - rx[j][k]) for k in common])
            y = 4 * float(np.mean(common))
            if 3 <= d <= 10 + 0.05 * y:
                used |= {i, j}
                doubles.add(len(out))
                out.append((max(items[i][0], items[j][0]), items[i][1] | items[j][1]))
                break
        else:
            used.add(i)
            out.append(items[i])
    return out, doubles


def x_at_bottom(mask: np.ndarray, h: int) -> float:
    vx, vy, x0, y0 = line_fit(mask)[:4]
    return x0 + (h - y0) * vx / vy if vy > 1e-3 else x0


def frame_dets(sam: Sam3, frame: np.ndarray) -> list:
    """Một frame -> danh sách (label, box, shape) đã hậu xử lý."""
    h, w = frame.shape[:2]
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    prompts = {phrase: thr for phrase, (_, thr) in PROMPTS.items()}
    prompts.update({phrase: AUX_THR for phrase in AUX.values()})
    raw = sam.segment_all(rgb, prompts)
    aux_boxes = {k: [(sc, mask_bbox(m)) for sc, m in raw[phrase]] for k, phrase in AUX.items()}
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    by_label = {label: nms(raw[phrase]) for phrase, (label, _) in PROMPTS.items()}
    by_label["crosswalk"] = merge_crosswalk(by_label["crosswalk"])
    cw = np.zeros((h, w), bool)
    for _, m in by_label["crosswalk"]:
        cw |= m
    cw = cv2.dilate(cw.astype(np.uint8), np.ones((15, 15), np.uint8)).astype(bool)
    lanes = []
    for sc, m in by_label["lane"]:
        if np.logical_and(m, cw).sum() > 0.3 * m.sum():
            continue  # sọc vạch qua đường bị nhận là vạch làn
        if m.sum() >= 20 and line_fit(m)[1] < LANE_MIN_SLOPE and line_fit(m)[4] < 0.1 * h:
            continue  # vệt nằm ngang: không phải vạch làn dọc
        lanes.append((sc, m))
    by_label["lane"] = [(sc, m) for sc, m in merge_lanes(lanes)
                        if line_fit(m)[1] >= LANE_MIN_SLOPE or line_fit(m)[4] >= 0.1 * h]
    by_label["lane"], doubles = merge_double(by_label["lane"])
    # vị trí L1/R1/L2/R2 theo x của vạch khi kéo dài xuống đáy ảnh, so với giữa ảnh (xe mình)
    pos = {}
    xs = [(x_at_bottom(m, h), i) for i, (_, m) in enumerate(by_label["lane"])]
    left = sorted([t for t in xs if t[0] < w / 2], reverse=True)
    right = sorted([t for t in xs if t[0] >= w / 2])
    for side, lst in (("L", left), ("R", right)):
        for k, (_, i) in enumerate(lst[:2]):
            pos[i] = f"{side}{k + 1}"
    dets = []
    for label, items in by_label.items():
        for i, (_sc, mask) in enumerate(items):
            box = mask_bbox(mask)
            if box is None:
                continue
            shape = to_shape(label, frame, mask, box)
            if shape is None:
                continue
            key = box
            info = color_stats(hsv[mask])
            if label == "lane":
                shape.attributes["position"] = pos.get(i, "other")
                key = line_fit(mask)[:4]
                if i in doubles:  # một polyline ở giữa hai vạch
                    shape.points = limit_points(_band_centerline(mask), False, 3)
                    shape.attributes["kind"] = "double"
            if label in ("traffic_light", "traffic_sign"):
                info["fill"] = float(mask.sum() / max(1.0, (box[2] - box[0]) * (box[3] - box[1])))
                info["aux"] = {k: max([sc for sc, b in v if b is not None and iou(box, b) > 0.5] or [0.0])
                               for k, v in aux_boxes.items()}
            shape.info = info  # đặc trưng màu/hình để lọc và phân nhóm sau (theo guideline), không ghi ra XML
            dets.append((label, key, shape))
    return dets


def lane_x(line, y: float) -> float:
    vx, vy, x0, y0 = line
    return x0 + (y - y0) * vx / vy if vy > 1e-3 else x0


def link(label: str, a, b, h: int) -> float:
    """Điểm nối track. Vạch làn: so hai đường thẳng (x ở vài mức y nửa dưới ảnh), vì ở 5 fps các đoạn
    vạch đứt trôi xa và hộp bao thay đổi. Hộp (a là vị trí dự đoán): IoU/khoảng cách tâm, và hai hộp phải
    cùng cỡ, cùng tỉ lệ cạnh (biển tròn không nối sang biển chữ nhật bên cạnh)."""
    if label == "lane":
        d = sum(abs(lane_x(a, y) - lane_x(b, y)) for y in (0.6 * h, 0.8 * h, h)) / 3
        angle = abs(a[0] * b[1] - a[1] * b[0])
        return 0.5 * (1 - d / 60) if d < 60 and angle < 0.26 else 0.0
    if label in ("traffic_light", "traffic_sign"):
        wa, ha, wb, hb = a[2] - a[0], a[3] - a[1], b[2] - b[0], b[3] - b[1]
        if min(wa, ha, wb, hb) <= 0:
            return 0.0
        area = (wa * ha) / (wb * hb)
        aspect = (wa / ha) / (wb / hb)
        if not (0.4 < area < 2.5 and 0.67 < aspect < 1.5):
            return 0.0
    if label in ("road_curb", "crosswalk"):  # dải dài, mảnh: so hộp đã nới 20 px
        return link_score(pad(a), pad(b))
    return link_score(a, b)


def pad(box, m: float = 20.0):
    return (box[0] - m, box[1] - m, box[2] + m, box[3] + m)


def dedupe_curbs(dets: list) -> list:
    """Hai mask lề đường song song sát nhau (mép trên/mép dưới của bó vỉa) -> giữ cái dài hơn."""
    curbs = sorted((d for d in dets if d[0] == "road_curb"), key=lambda d: -(d[1][2] - d[1][0] + d[1][3] - d[1][1]))
    keep = []
    for d in curbs:
        if all(iou(pad(d[1]), pad(k[1])) < 0.6 and near_polyline(d[2].points, k[2].points) < 0.7 for k in keep):
            keep.append(d)
    return [d for d in dets if d[0] != "road_curb"] + keep


def near_polyline(pts, line, tol: float = 15.0) -> float:
    """Tỉ lệ điểm của pts nằm cách polyline `line` không quá tol px."""
    seg = np.array(line, np.float32)
    hit = 0
    for x, y in pts:
        best = 1e9
        for (x1, y1), (x2, y2) in zip(seg[:-1], seg[1:]):
            dx, dy = x2 - x1, y2 - y1
            t = max(0.0, min(1.0, ((x - x1) * dx + (y - y1) * dy) / (dx * dx + dy * dy + 1e-6)))
            best = min(best, ((x - x1 - t * dx) ** 2 + (y - y1 - t * dy) ** 2) ** 0.5)
        hit += best <= tol
    return hit / max(1, len(pts))


def outside_curb(lane: list, curb: list, w: int) -> bool:
    """Lane nằm phía vỉa hè của lề đường (trái lề trái / phải lề phải): mép gạch lát, không phải vạch làn."""
    pa, pb = sorted(lane, key=lambda p: p[1]), sorted(curb, key=lambda p: p[1])
    lo, hi = max(pa[0][1], pb[0][1]), min(pa[-1][1], pb[-1][1])
    if hi - lo < 30:
        return False
    ys = np.linspace(lo, hi, 8)
    xl = np.interp(ys, [p[1] for p in pa], [p[0] for p in pa])
    xc = np.interp(ys, [p[1] for p in pb], [p[0] for p in pb])
    left_curb = float(np.mean(xc)) < w / 2
    return bool(np.mean(xl < xc - 10) >= 0.7) if left_curb else bool(np.mean(xl > xc + 10) >= 0.7)


def drop_lane_on_curb(dets: list, w: int = 1280) -> list:
    """Mép bó vỉa hay bị nhận cả là vạch làn: polyline lane chạy dọc theo road_curb, hoặc nằm hẳn phía
    vỉa hè của lề đường, thì bỏ lane."""
    curbs = [d[2].points for d in dets if d[0] == "road_curb"]
    return [d for d in dets if not (d[0] == "lane" and any(near_polyline(d[2].points, c) >= 0.7
                                                          or outside_curb(d[2].points, c, w) for c in curbs))]


def predict(hist: list, f: int):
    """Vị trí dự đoán của hộp ở frame f theo vận tốc không đổi từ hai lần thấy gần nhất."""
    (f1, k1) = hist[-1]
    if len(hist) < 2:
        return k1
    (f0, k0) = hist[-2]
    r = (f - f1) / (f1 - f0)
    # chỉ dời tâm theo vận tốc, giữ cỡ hộp cuối (cỡ hộp nhỏ dao động vài px, ngoại suy cỡ sẽ sai)
    dx = r * ((k1[0] + k1[2]) - (k0[0] + k0[2])) / 2
    dy = r * ((k1[1] + k1[3]) - (k0[1] + k0[3])) / 2
    return (k1[0] + dx, k1[1] + dy, k1[2] + dx, k1[3] + dy)


MAX_GAP = 5          # R-TRK-02: bị che <= 5 frame thì giữ track
LANE_YELLOW = 0.25   # tỉ lệ điểm ảnh vàng trong mask để coi là vạch vàng (đã nới ngưỡng cho cảnh đêm)
LANE_REFLECT = 0.30  # tỉ lệ đỏ: vệt phản chiếu đèn hậu trên đường ướt, không phải vạch (R-LANE-01)


def sign_group(info: dict, box) -> str | None:
    """R-SIGN-02: nhóm biển QCVN 41 theo màu, hình và điểm prompt phụ; None = không gán
    (bảng hiệu cửa hàng, biển quảng cáo, mặt sau biển, vật không rõ)."""
    a = info.get("aux", {})
    bw, bh = box[2] - box[0], box[3] - box[1]
    if a.get("back", 0) >= 0.4 or min(bw, bh) > 100:
        return None
    red, blue, yellow, fill = info["red"], info["blue"], info["yellow"], info.get("fill", 1.0)
    ar = bw / max(bh, 1e-6)
    # mask nhỏ bị bo tròn nên fill không phân biệt được tròn/vuông: dựa thêm vào điểm prompt tròn vs chữ nhật
    round_ = 0.6 <= fill and 0.7 <= ar <= 1.4 and (fill <= 0.84 or a.get("bluecirc", 0) >= a.get("info", 0) + 0.1)
    tri = fill < 0.62 and 0.7 <= ar <= 1.5
    specific = max(a.get(k, 0) for k in ("nopark", "redcirc", "bluecirc", "tri", "info"))
    if red >= 0.75 and bh >= 1.5 * bw:
        return None  # bóng đèn đỏ đang sáng trong thân đèn đứng, không phải biển
    if red >= 0.10 and specific >= 0.2 and (round_ or a.get("nopark", 0) >= 0.2 or a.get("redcirc", 0) >= 0.2):
        return "prohibitory"
    if a.get("shop", 0) >= 0.45 and a.get("shop", 0) > specific + 0.05:
        return None
    if tri and (yellow >= 0.2 or red >= 0.08 or a.get("tri", 0) >= 0.2):
        return "warning"
    if round_ and (blue >= 0.3 or a.get("bluecirc", 0) >= 0.3):
        # biển cấm đỗ (nền xanh, viền đỏ mảnh) rất phổ biến; viền đỏ mất khi biển nhỏ
        return "prohibitory" if a.get("nopark", 0) >= 0.2 or red >= 0.03 else "mandatory"
    if blue >= 0.3 and fill > 0.8 and specific >= 0.2:
        if ar >= 1.4 and bh <= 20:
            return None  # biển tên đường: tấm xanh nằm ngang, nhỏ (EC-03: không gán)
        return "information"
    return None


def merge_housing(lights: list) -> list:
    """R-SIGN-02: đèn mũi tên và đèn tròn chung một thân -> một hộp cho cả thân."""
    out = []
    for d in sorted(lights, key=lambda d: d[1][1]):
        b = d[1]
        for k, o in enumerate(out):
            c = o[1]
            ox = min(b[2], c[2]) - max(b[0], c[0])
            gap = max(b[1], c[1]) - min(b[3], c[3])
            if ox >= 0.5 * min(b[2] - b[0], c[2] - c[0]) and gap <= 0.5 * max(b[3] - b[1], c[3] - c[1]):
                u = (min(b[0], c[0]), min(b[1], c[1]), max(b[2], c[2]), max(b[3], c[3]))
                shape = o[2]
                shape.points = [(u[0], u[1]), (u[2], u[3])]
                if shape.attributes.get("color") == "unknown":
                    shape.attributes["color"] = d[2].attributes.get("color", "unknown")
                out[k] = (o[0], u, shape)
                break
        else:
            out.append(d)
    return out


def refine_frame(dets: list) -> list:
    """Lọc và gán thuộc tính một frame theo guideline v0 của nhóm."""
    out, lights = [], []
    for label, key, shape in dets:
        info = getattr(shape, "info", None) or {}
        if label == "traffic_light":
            bw, bh = key[2] - key[0], key[3] - key[1]
            if bw > 1.15 * bh or info.get("aux", {}).get("back", 0) >= 0.4 or info.get("blue", 0) >= 0.3:
                continue  # bảng đếm ngược (ngang), mặt sau biển tròn, vật màu xanh dương: không phải đèn
            if shape.attributes.get("color") == "unknown" and info:
                order = sorted(("red", "yellow", "green"), key=lambda c: -info.get(c, 0))
                best, second = info.get(order[0], 0), info.get(order[1], 0)
                if best >= 0.1 and second < 0.1:  # chỉ khi có đúng một màu (nền đỏ cạnh bóng xanh thì để unknown)
                    shape.attributes["color"] = order[0]
            lights.append((label, key, shape))
            continue
        if label == "traffic_sign":
            g = sign_group(info, key)
            if g is None:
                continue
            shape.attributes["group"] = g
        if label == "crosswalk" and key[2] - key[0] < 60:
            continue  # mảnh vụn, không phải một dải vạch qua đường
        if label == "lane" and info:
            if info["red"] >= LANE_REFLECT:
                continue
            shape.attributes["color"] = "yellow" if info["yellow"] >= LANE_YELLOW else "white"
        out.append((label, key, shape))
    lights = merge_housing(lights)
    boxes = [d[1] for d in lights]
    # đèn tín hiệu hay bị nhận cả là biển: hộp biển trùng hộp đèn thì bỏ hộp biển
    out = [d for d in out if not (d[0] == "traffic_sign" and any(iou(d[1], b) > 0.3 for b in boxes))]
    return out + lights


def poly_dist(a: list, b: list) -> float | None:
    """Khoảng cách x trung bình giữa hai polyline trên khoảng y chung (None nếu chung < 30 px)."""
    for ax in (1, 0):  # so theo y (vạch dọc); lề đường gần nằm ngang thì so theo x
        pa, pb = sorted(a, key=lambda p: p[ax]), sorted(b, key=lambda p: p[ax])
        lo, hi = max(pa[0][ax], pb[0][ax]), min(pa[-1][ax], pb[-1][ax])
        if hi - lo >= 30:
            t = np.linspace(lo, hi, 8)
            va = np.interp(t, [p[ax] for p in pa], [p[1 - ax] for p in pa])
            vb = np.interp(t, [p[ax] for p in pb], [p[1 - ax] for p in pb])
            return float(np.abs(va - vb).mean())
    return None


def majority(t: Track, k: str):
    vals = [s.attributes.get(k) for s in t.shapes.values()]
    return max(set(vals), key=vals.count)


def merge_fragments(tracks: list) -> list:
    """R-TRK-01: vạch làn / lề đường bị model đứt thành nhiều track nối tiếp -> một track.
    Nối khi track sau bắt đầu trong <= MAX_GAP frame sau track trước, cùng lớp (lane: cùng position,
    khác 'other'), và polyline ở hai đầu gần nhau."""
    tracks = sorted(tracks, key=lambda t: t.frames[0])
    merged = True
    while merged:
        merged = False
        for a in tracks:
            if a.label not in ("lane", "road_curb", "traffic_sign", "traffic_light"):
                continue
            for b in tracks:
                # cho phép chồng tối đa 2 frame (model ra hai bản cùng vị trí ở chỗ nối)
                if (b is a or b.label != a.label or not (-2 <= b.frames[0] - a.frames[-1] <= MAX_GAP + 1)
                        or b.frames[-1] <= a.frames[-1]):
                    continue
                if a.label == "lane" and (majority(a, "position") != majority(b, "position")
                                          or majority(a, "position") == "other"):
                    continue
                if a.label in ("traffic_sign", "traffic_light"):
                    if a.label == "traffic_sign" and majority(a, "group") != majority(b, "group"):
                        continue
                    (x1, y1), (x2, y2) = a.shapes[a.frames[-1]].points
                    (u1, v1), (u2, v2) = b.shapes[b.frames[0]].points
                    size = max(x2 - x1, y2 - y1, u2 - u1, v2 - v1)
                    d = ((x1 + x2 - u1 - u2) ** 2 + (y1 + y2 - v1 - v2) ** 2) ** 0.5 / 2
                    ok = d < 2 * size and 0.5 < (u2 - u1) * (v2 - v1) / max(1.0, (x2 - x1) * (y2 - y1)) < 2
                else:
                    d = poly_dist(a.shapes[a.frames[-1]].points, b.shapes[b.frames[0]].points)
                    ok = d is not None and d < 60
                if ok:
                    a.shapes.update({f: sh for f, sh in b.shapes.items() if f not in a.shapes})
                    tracks.remove(b)
                    merged = True
                    break
            if merged:
                break
    return tracks


def smooth_light_color(t: Track) -> None:
    """R-LIGHT-01: unknown vài frame (LED chụp lúc tắt) giữ màu đang sáng; mỗi màu giữ >= 3 frame."""
    if t.label != "traffic_light":
        return
    fr = t.frames
    col = [t.shapes[f].attributes.get("color", "unknown") for f in fr]
    known = [c for c in col if c != "unknown"]
    if known:
        last = None
        for i, c in enumerate(col):  # điền unknown bằng màu đã biết gần nhất (trước, rồi sau)
            if c != "unknown":
                last = c
            elif last:
                col[i] = last
        nxt = next(c for c in col if c != "unknown")
        col = [nxt if c == "unknown" else c for c in col]
    runs = []
    for c in col:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    changed = True
    while changed and len(runs) > 1:
        changed = False
        for i, (c, n) in enumerate(runs):
            if n < 3:
                j = i - 1 if i > 0 else i + 1
                runs[j][1] += n
                runs.pop(i)
                changed = True
                break
        k = 0
        while k < len(runs) - 1:
            if runs[k][0] == runs[k + 1][0]:
                runs[k][1] += runs.pop(k + 1)[1]
            else:
                k += 1
    col = [c for c, n in runs for _ in range(n)]
    for f, c in zip(fr, col):
        t.shapes[f].attributes["color"] = c


def night_rule(t: Track) -> None:
    """Ban đêm màu vàng/trắng của vạch không đọc được qua HSV (đèn đường làm mọi vạch ngả cam).
    QCVN 41: vạch liền tim đường phân chia hai chiều là vạch vàng -> L1 liền thì color=yellow (guideline:
    clip_086 vàng liền = L1)."""
    if t.label == "lane" and majority(t, "position") == "L1" and majority(t, "style") == "solid":
        for s in t.shapes.values():
            s.attributes["color"] = "yellow"


def vote_immutable(t: Track) -> None:
    """Thuộc tính mutable=false phải cố định trong một track: lấy giá trị xuất hiện nhiều nhất."""
    keys = {"lane": ("position", "style", "color", "kind"), "traffic_light": ("type",),
            "traffic_sign": ("group",)}.get(t.label, ())
    for k in keys:
        vals = [s.attributes.get(k) for s in t.shapes.values() if k in s.attributes]
        if vals:
            best = max(set(vals), key=vals.count)
            if k == "style" and vals.count("dashed") >= 0.25 * len(vals):
                best = "dashed"  # vạch đứt thường chỉ lộ một đoạn mỗi frame, nên trông như vạch liền
            for s in t.shapes.values():
                s.attributes[k] = best


def fill_gaps(t: Track) -> None:
    """R-TRK-02: track hụt <= 5 frame (model bỏ sót, thường do bị che) thì giữ track, điền shape và bật occluded.

    Hộp: nội suy tuyến tính giữa hai frame hai bên. Polyline/polygon: chép shape frame trước."""
    frames = t.frames
    for f0, f1 in zip(frames, frames[1:]):
        for f in range(f0 + 1, f1):
            a, b = t.shapes[f0], t.shapes[f1]
            s = a.copy()
            if a.kind == "rectangle":
                r = (f - f0) / (f1 - f0)
                s.points = [(pa[0] + r * (pb[0] - pa[0]), pa[1] + r * (pb[1] - pa[1]))
                            for pa, pb in zip(a.points, b.points)]
            s.occluded = True
            t.shapes[f] = s


ROAD_MAX_SAT = 170  # trung vị độ bão hòa quanh vạch; mặt đường xám ≤ ~135 (kể cả clip chỉnh màu), thân xe đỏ > 200


def on_road(frame: np.ndarray, label: str, shape: Shape) -> bool:
    """Vạch làn phải nằm trên mặt đường: dải quanh polyline có màu xám (độ bão hòa thấp).
    Loại vạch trắng trên thân/mép kính xe buýt."""
    if label != "lane":
        return True
    h, w = frame.shape[:2]
    ys = [y for _, y in shape.points]
    if max(ys) < 0.55 * h or min(ys) < 0.4 * h:  # vạch làn nằm dưới đường chân trời
        return False
    line = np.zeros((h, w), np.uint8)
    cv2.polylines(line, [np.array(shape.points, np.int32)], False, 1, 9)
    ring = cv2.dilate(line, np.ones((25, 25), np.uint8)) - line
    sat = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)[..., 1][ring > 0]
    return sat.size == 0 or float(np.median(sat)) <= ROAD_MAX_SAT


def road_filter(clip: Path, per_frame: list) -> list:
    cap = cv2.VideoCapture(str(clip))
    out = []
    for dets in per_frame:
        ok, frame = cap.read()
        out.append([d for d in dets if not ok or on_road(frame, d[0], d[2])])
    cap.release()
    return out


def detect_clip(sam: Sam3 | None, clip: Path, cache: Path | None) -> tuple[list, int, int]:
    """Detect mọi frame; có cache thì đọc lại (chỉnh phần nối track không phải chạy lại SAM 3)."""
    import pickle

    cf = cache / f"{clip.stem}.pkl" if cache else None
    if cf and cf.exists():
        return pickle.loads(cf.read_bytes())
    cap = cv2.VideoCapture(str(clip))
    per_frame, width, height = [], 0, 0
    while True:
        ok, frame = cap.read()
        if not ok:
            break
        height, width = frame.shape[:2]
        per_frame.append(frame_dets(sam, frame))
        print(f"  {clip.stem} f{len(per_frame) - 1}: {len(per_frame[-1])} det", end="\r", flush=True)
    cap.release()
    if cf:
        cf.parent.mkdir(parents=True, exist_ok=True)
        cf.write_bytes(pickle.dumps((per_frame, width, height)))
    return per_frame, width, height


def build_tracks(per_frame: list, width: int, height: int, name: str, source: str, night: bool = False) -> Video:
    """Nối track tham lam trong cùng lớp (cho phép hụt tối đa MAX_GAP frame, R-TRK-02)."""
    tracks: list[tuple[Track, list]] = []  # (track, lịch sử [(frame, key)])
    for f, dets in enumerate(per_frame):
        dets = drop_lane_on_curb(dedupe_curbs(refine_frame(dets)), width)
        pairs = []
        for di, (label, key, _) in enumerate(dets):
            for ti, (t, hist) in enumerate(tracks):
                if t.label == label and f - hist[-1][0] <= MAX_GAP:
                    ref = hist[-1][1] if label == "lane" else predict(hist, f)
                    sc = link(label, ref, key, height)
                    if sc > 0.05:
                        pairs.append((sc, di, ti))
        used_d, used_t = set(), set()
        for _sc, di, ti in sorted(pairs, reverse=True):
            if di in used_d or ti in used_t:
                continue
            used_d.add(di)
            used_t.add(ti)
            t, hist = tracks[ti]
            t.shapes[f] = dets[di][2].copy()
            hist.append((f, dets[di][1]))
        for di, (label, key, shape) in enumerate(dets):
            if di not in used_d:
                tracks.append((Track(0, label, {f: shape.copy()}), [(f, key)]))
    kept = merge_fragments([t for t, _ in tracks if len(t.shapes) >= 2])
    kept = [t for t in kept if len(t.shapes) >= MIN_FRAMES]  # R-TRK-04: không tạo track < 3 frame
    kept.sort(key=lambda t: (min(t.shapes), t.label))
    for i, t in enumerate(kept):
        t.id = i
        vote_immutable(t)
        if night:
            night_rule(t)
        fill_gaps(t)
        smooth_light_color(t)
    return Video(name, width, height, len(per_frame), kept, source_name=source)


def prelabel(sam: Sam3 | None, clip: Path, team: str, cache: Path | None = None) -> Video:
    per_frame, width, height = detect_clip(sam, clip, cache)
    per_frame = road_filter(clip, per_frame)
    return build_tracks(per_frame, width, height, f"{team}_{clip.stem}_model", clip.name, is_night(clip))


def is_night(clip: Path) -> bool:
    """Cảnh đêm: độ sáng trung vị của nửa trên ảnh (trời) thấp."""
    cap = cv2.VideoCapture(str(clip))
    ok, frame = cap.read()
    cap.release()
    if not ok:
        return False
    top = cv2.cvtColor(frame[: frame.shape[0] // 3], cv2.COLOR_BGR2HSV)[..., 2]
    return float(np.median(top)) < 70


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--weights", default="facebook/sam3", help="id HF hoặc thư mục local của SAM 3")
    ap.add_argument("--team", default="WELCOME")
    ap.add_argument("--out", default="data/prelabel_sam3")
    ap.add_argument("--cache", help="thư mục lưu detection từng frame (.pkl) để chỉnh phần nối track nhanh")
    a = ap.parse_args()
    cache = Path(a.cache) if a.cache else None
    sam = None
    if not (cache and all((cache / f"{Path(c).stem}.pkl").exists() for c in a.clips)):
        try:
            sam = Sam3(a.weights)
        except Exception as e:  # noqa: BLE001
            print(f"Không tải được {a.weights}: {e}\nXin quyền tại https://huggingface.co/facebook/sam3 rồi `hf auth login`.")
            return 2
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    for clip in map(Path, a.clips):
        video = prelabel(sam, clip, a.team, cache)
        dst = out / f"{video.name}.xml"
        write(video, dst)
        counts: dict[str, int] = {}
        for t in video.tracks:
            counts[t.label] = counts.get(t.label, 0) + 1
        print(f"{clip.stem}: {video.n_frames} frame, {len(video.tracks)} track {counts} -> {dst}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
