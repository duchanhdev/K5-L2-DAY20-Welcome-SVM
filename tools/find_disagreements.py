#!/usr/bin/env python
"""Tim diem bat dong giua cac ban gan nhan de reviewer kiem nhanh tren CVAT.

Bao cao theo frame, theo lop, cho 2 hoac nhieu ban:
- Vat thu chi co o mot ban (thieu / thua).
- Hinh hoc lech nhau qua nguong (polyline > 20 px, box/polygon IoU < 0,5).
- Thuoc tinh khac nhau (chi cac thuoc tinh do sanh: color, style, group...).

Tien do doc: mo CVAT tai frame bao, doi task giua cac ban.

Usage:
  python tools/find_disagreements.py --v1 submission/cvat_export/v1/WELCOME_clip_086_*.xml \
      --out drafts/disagreements_clip_086.md
"""
from __future__ import annotations

import argparse
import math
import sys
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from svmlab import geometry  # noqa: E402
from svmlab.cvat_video import Shape, Video, load  # noqa: E402

IOU_THRESHOLD = 0.5
POLYLINE_MATCH_PX = 20.0
POLYLINE_GOOD_PX = 5.0
# Thuoc tinh theo lop (chi so sanh thuoc tinh ma moi lop co)
ATTR_BY_LABEL = {
    "lane": ["position", "style", "color", "kind"],
    "traffic_light": ["color", "type"],
    "traffic_sign": ["group"],
}


@dataclass
class Item:
    annotator: str
    track_id: int
    label: str
    kind: str
    shape: Shape

    @property
    def key(self) -> str:
        return f"{self.annotator}#{self.track_id}"


def similarity(kind: str, a: Shape, b: Shape) -> float:
    if kind == "polyline":
        dev = geometry.polyline_deviation(a.points, b.points)
        return 1.0 / (1.0 + dev) if math.isfinite(dev) else 0.0
    return geometry.similarity(kind, a.points, b.points)


def deviation(kind: str, a: Shape, b: Shape) -> float:
    """Lech: px cho polyline, 1-IoU cho box/polygon."""
    if kind == "polyline":
        dev = geometry.polyline_deviation(a.points, b.points)
        return dev if math.isfinite(dev) else float("inf")
    return 1.0 - geometry.similarity(kind, a.points, b.points)


def build_items(videos: dict[str, Video]) -> dict[int, list[Item]]:
    out: dict[int, list[Item]] = {}
    for name, video in videos.items():
        for track in video.tracks:
            for frame, shape in track.shapes.items():
                out.setdefault(frame, []).append(
                    Item(name, track.id, track.label, shape.kind, shape))
    return out


def match_frame(items: list[Item], label: str, kind: str) -> tuple[list[tuple[Item, Item, float]], list[Item], list[Item]]:
    """Ghep cac item cung lop trong 1 frame (Hungarian theo do tuong xung)."""
    from svmlab import hungarian
    pool = [it for it in items if it.label == label]
    if not pool:
        return [], [], []
    names = sorted({it.annotator for it in pool})
    n = len(pool)
    cost = [[float("inf")] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            if i == j or pool[i].annotator == pool[j].annotator:
                continue
            d = deviation(kind, pool[i].shape, pool[j].shape)
            if kind == "polyline":
                ok = d <= POLYLINE_MATCH_PX
            else:
                ok = d <= (1 - IOU_THRESHOLD)
            if ok:
                cost[i][j] = d
    BIG = 1e6
    matrix = [[(c if math.isfinite(c) else BIG) for c in row] for row in cost]
    pairs = []
    matched_i: set[int] = set()
    matched_j: set[int] = set()
    for i, j in hungarian.solve(matrix):
        if i == j or pool[i].annotator == pool[j].annotator:
            continue
        if matrix[i][j] >= BIG:
            continue
        pairs.append((pool[i], pool[j], cost[i][j]))
        matched_i.add(i)
        matched_j.add(j)
    only_a = [pool[i] for i in range(n) if i not in matched_i]
    only_b = [pool[j] for j in range(n) if j not in matched_j]
    # Chi lay phan "chi thieu" cua mot nguoi duy nhat.
    only_a = [it for it in only_a if sum(1 for o in only_b if o.annotator == it.annotator) == 0]
    only_b = [it for it in only_b if sum(1 for o in only_a if o.annotator == it.annotator) == 0]
    return pairs, only_a, only_b


def describe(it: Item) -> str:
    attrs = ", ".join(f"{k}={v}" for k, v in sorted(it.shape.attributes.items()))
    return f"{it.annotator} #{it.track_id}" + (f" [{attrs}]" if attrs else "")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--v1", nargs="+", required=True, type=Path)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--clip", default=None)
    ap.add_argument("--max-frames", type=int, default=6, help="so frame vi du toi da lai moi cap")
    args = ap.parse_args(argv)

    videos = {p.stem.rsplit("_", 1)[-1]: load(p) for p in args.v1}
    names = sorted(videos)
    clip = args.clip or next((v.source_clip for v in videos.values() if v.source_clip), "clip")
    by_frame = build_items(videos)

    # Gom theo cap: (lop, annotator_a#track_a, annotator_b#track_b) -> frames
    pair_frames: dict[tuple[str, str, str], list[tuple[int, float]]] = {}
    pair_attr: dict[tuple[str, str, str], list[tuple[int, str, str, str]]] = {}
    missing: dict[tuple[str, str, int], list[int]] = {}
    for frame in sorted(by_frame):
        items = by_frame[frame]
        for label in sorted({it.label for it in items}):
            kind = next(it.kind for it in items if it.label == label)
            pairs, only_a, only_b = match_frame(items, label, kind)
            for it in list(only_a) + list(only_b):
                missing.setdefault((label, it.annotator, it.track_id), []).append(frame)
            for a, b, d in pairs:
                key = (label, f"{a.annotator}#{a.track_id}", f"{b.annotator}#{b.track_id}")
                if key[1] > key[2]:
                    key = (label, key[2], key[1])
                pair_frames.setdefault(key, []).append((frame, d))
                for attr in ATTR_BY_LABEL.get(label, []):
                    va = a.shape.attributes.get(attr, "")
                    vb = b.shape.attributes.get(attr, "")
                    if va and vb and va != vb:
                        pair_attr.setdefault(key, []).append((frame, attr, va, vb))

    lines: list[str] = [
        f"# Điểm bất đồng · {clip} · {len(videos)} bản: {', '.join(names)}",
        "",
        "Nguyên tắc: cùng lớp, cùng frame. Polyline lệch > 20 px hoặc box/polygon IoU < 0,5 "
        "là 'khác hẳn' (xem lại); lệch 5–20 px là 'chênh lệch'; thuộc tính khác nhau là "
        "'sai quy tắc'.",
        "",
        "## A. Vật thể chỉ 1 người gán (thiếu) — sắp xếp theo số frame giảm dần",
        "",
        "| Lớp | Track | Số frame | Frame đầu |",
        "|---|---|---|---|",
    ]
    for (label, who, tid), frames in sorted(missing.items(), key=lambda kv: -len(kv[1])):
        lines.append(f"| {label} | {who} #{tid} | {len(frames)} | f{frames[0]} |")

    lines += ["", "## B. Cặp track hình học lệch nhau", "",
              "| Lớp | Cặp A | Cặp B | Số frame | Lệch TB | Lệch lớn nhất | Frame ví dụ |",
              "|---|---|---|---|---|---|---|"]
    geo_rows = []
    for (label, a, b), items in pair_frames.items():
        devs = [d for _, d in items]
        worst = max(items, key=lambda x: x[1])
        geo_rows.append((len(items), label, a, b, sum(devs) / len(devs), worst[1],
                         ", ".join(f"f{f}" for f, _ in items[:args.max_frames])))
    for n, label, a, b, avg, worst, sample in sorted(geo_rows, reverse=True):
        lines.append(f"| {label} | {a} | {b} | {n} | {avg:.1f} | {worst:.1f} | {sample} |")

    lines += ["", "## C. Thuộc tính khác nhau", "",
              "| Lớp | Cặp A | Cặp B | Thuộc tính | Giá trị A | Giá trị B | Số frame | Frame ví dụ |",
              "|---|---|---|---|---|---|---|---|"]
    for (label, a, b), items in sorted(pair_attr.items()):
        by_attr: dict[str, list[tuple[int, str, str]]] = {}
        for frame, attr, va, vb in items:
            by_attr.setdefault(attr, []).append((frame, va, vb))
        for attr, rows in by_attr.items():
            vals = {(r[1], r[2]) for r in rows}
            va, vb = sorted(vals)[0]
            sample = ", ".join(f"f{r[0]}" for r in rows[:args.max_frames])
            lines.append(f"| {label} | {a} | {b} | {attr} | {va} | {vb} | {len(rows)} | {sample} |")

    lines += ["", "## Tổng hợp", "",
              f"- Vật thể chỉ 1 người gán: {len(missing)} cặp track",
              f"- Cặp track lệch hình học: {len(pair_frames)} cặp",
              f"- Cặp track lệch thuộc tính: {len(pair_attr)} cặp",
              ""]

    text = "\n".join(lines) + "\n"
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text, encoding="utf-8")
        print(f"Da ghi {args.out}")
    else:
        print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
