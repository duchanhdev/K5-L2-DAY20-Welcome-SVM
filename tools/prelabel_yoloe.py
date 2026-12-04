"""Pre-label clip Day 20 bằng YOLOE-26s-seg (open-vocabulary) + nối track theo IoU, xuất CVAT for video 1.1.

Chỉ sinh 2 lớp model làm được ổn: traffic_light, traffic_sign (rectangle).
Không sinh lane / road_curb / crosswalk: annotator tự vẽ.

Chạy trong môi trường có ultralytics (vd. .venv của Day 08):
    python tools/prelabel_yoloe.py --weights yoloe-26s-seg.pt --team WELCOME --out data/prelabel data/clips/clip_354.mp4 ...
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import cv2
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from svmlab.cvat_video import Shape, Track, Video, write  # noqa: E402

PROMPTS = {"traffic light": "traffic_light", "traffic sign": "traffic_sign"}
# Đã thử crosswalk ("zebra crosswalk", "white stripes on road"): tô nhầm mặt đường (clip_126) và bỏ sót vạch thật
# (clip_354), nên không pre-label crosswalk. Để lại nhánh polygon bên dưới nếu muốn thử prompt khác.
CROSSWALK_MIN_CONF = 0.30  # prompt "white stripes" cũng bắt vạch làn nên lọc thêm theo độ tin cậy và hình dạng
MIN_SIDE = 8        # R-guideline: đèn/biển < 8 px không gán
MIN_FRAMES = 3      # bỏ track quá ngắn (nhiễu)
MAX_POLY_PTS = 24


def light_color(frame: np.ndarray, box: tuple[float, float, float, float]) -> str:
    """Ước lượng màu đèn đang sáng bằng HSV; không chắc thì 'unknown'."""
    x1, y1, x2, y2 = (int(round(v)) for v in box)
    crop = frame[max(y1, 0):max(y2, 0), max(x1, 0):max(x2, 0)]
    if crop.size == 0:
        return "unknown"
    hsv = cv2.cvtColor(crop, cv2.COLOR_BGR2HSV)
    bright = (hsv[..., 2] > 170) & (hsv[..., 1] > 90)
    h = hsv[..., 0][bright]
    if h.size < max(4, 0.03 * crop.shape[0] * crop.shape[1]):
        return "unknown"
    votes = {"red": int(((h < 10) | (h > 165)).sum()), "yellow": int(((h >= 15) & (h < 35)).sum()),
             "green": int(((h >= 45) & (h < 95)).sum())}
    best = max(votes, key=votes.get)
    return best if votes[best] >= 0.5 * h.size else "unknown"


def attrs_for(label: str, frame: np.ndarray, box) -> dict[str, str]:
    if label == "traffic_light":
        return {"color": light_color(frame, box), "type": "vehicle"}
    if label == "traffic_sign":
        return {"group": "other"}
    return {}


def simplify(poly: np.ndarray) -> list[tuple[float, float]]:
    pts = poly.astype(np.float32).reshape(-1, 1, 2)
    eps = 1.0
    approx = cv2.approxPolyDP(pts, eps, True)
    while len(approx) > MAX_POLY_PTS:
        eps *= 1.5
        approx = cv2.approxPolyDP(pts, eps, True)
    return [(float(x), float(y)) for x, y in approx.reshape(-1, 2)]


def iou(a, b) -> float:
    ix = max(0.0, min(a[2], b[2]) - max(a[0], b[0]))
    iy = max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    inter = ix * iy
    union = (a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - inter
    return inter / union if union > 0 else 0.0


def link_score(a, b) -> float:
    """IoU; nếu không chồng nhau (5 fps, xe chạy nhanh) thì dùng khoảng cách tâm so với cỡ hộp."""
    v = iou(a, b)
    if v > 0:
        return v
    ca = ((a[0] + a[2]) / 2, (a[1] + a[3]) / 2)
    cb = ((b[0] + b[2]) / 2, (b[1] + b[3]) / 2)
    size = max(a[2] - a[0], a[3] - a[1], b[2] - b[0], b[3] - b[1])
    d = ((ca[0] - cb[0]) ** 2 + (ca[1] - cb[1]) ** 2) ** 0.5
    return 0.1 * (1 - d / (1.5 * size)) if d < 1.5 * size else 0.0


def prelabel(model, clip: Path, team: str, conf: float) -> Video:
    """Detect từng frame rồi nối track tham lam theo IoU/khoảng cách trong cùng lớp (cho phép hụt 1 frame)."""
    tracks: list[tuple[Track, list]] = []  # (track, [box cuối, frame cuối])
    width = height = n = 0
    for f, r in enumerate(model.predict(source=str(clip), stream=True, conf=conf, verbose=False)):
        n = f + 1
        height, width = r.orig_shape
        if r.boxes is None or len(r.boxes) == 0:
            continue
        polys = r.masks.xy if r.masks is not None else [None] * len(r.boxes)
        dets = []
        for c, box, poly, sc in zip(r.boxes.cls.int().tolist(), r.boxes.xyxy.tolist(), polys, r.boxes.conf.tolist()):
            label = PROMPTS[r.names[c]]
            bw, bh = box[2] - box[0], box[3] - box[1]
            if label == "crosswalk":
                if poly is None or len(poly) < 3 or sc < CROSSWALK_MIN_CONF or bw < 0.2 * width or bw < 2 * bh:
                    continue
                shape = Shape("polygon", simplify(poly))
            else:
                if min(bw, bh) < MIN_SIDE:
                    continue
                shape = Shape("rectangle", [(box[0], box[1]), (box[2], box[3])], attrs_for(label, r.orig_img, box))
            dets.append((label, box, shape))
        pairs = []
        for di, (label, box, _) in enumerate(dets):
            for ti, (t, last) in enumerate(tracks):
                if t.label == label and f - last[1] <= 2:
                    sc = link_score(last[0], box)
                    if sc > 0.05:
                        pairs.append((sc, di, ti))
        used_d, used_t = set(), set()
        for sc, di, ti in sorted(pairs, reverse=True):
            if di in used_d or ti in used_t:
                continue
            used_d.add(di); used_t.add(ti)
            t, last = tracks[ti]
            t.shapes[f] = dets[di][2]
            last[:] = [dets[di][1], f]
        for di, (label, box, shape) in enumerate(dets):
            if di not in used_d:
                tracks.append((Track(0, label, {f: shape}), [box, f]))
    kept = [t for t, _ in tracks if len(t.shapes) >= MIN_FRAMES]
    kept.sort(key=lambda t: (min(t.shapes), t.label))
    for i, t in enumerate(kept):
        t.id = i
    return Video(f"{team}_{clip.stem}_model", width, height, n, kept, source_name=clip.name)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("clips", nargs="+")
    ap.add_argument("--weights", required=True)
    ap.add_argument("--team", default="WELCOME")
    ap.add_argument("--conf", type=float, default=0.15)
    ap.add_argument("--out", default="data/prelabel")
    a = ap.parse_args()
    from ultralytics import YOLOE

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    phrases = list(PROMPTS)
    model = YOLOE(a.weights)
    model.set_classes(phrases, model.get_text_pe(phrases))
    for clip in map(Path, a.clips):
        video = prelabel(model, clip, a.team, a.conf)
        dst = out / f"{video.name}.xml"
        write(video, dst)
        counts = {}
        for t in video.tracks:
            counts[t.label] = counts.get(t.label, 0) + 1
        print(f"{clip.stem}: {video.n_frames} frame, {len(video.tracks)} track {counts} -> {dst}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
