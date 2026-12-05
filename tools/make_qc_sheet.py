#!/usr/bin/env python
"""Sinh qc2_sheet.csv: 60 nhan da kiem, phu ca 7 clip bat buoc.

Ke hoach lay mau theo QC_PLAN.md: 12 nhan cho overlap (clip_086, nguon kiem la
team-gold) va 8 nhan cho moi clip rieng (nguon kiem la ban v1 cuoi cua clip do).

Moi dong = mot (clip, frame, track_id). Loi gan tu dong bang svmlab.check_tracks:
- QCV-21 ID doi chieu      -> R-TRK-01
- QCV-22 nhap nhay thuoc tinh -> R-LIGHT-01
- QCV-23 hinh nhay > 10 px -> R-LANE-01 / R-MARK-01 / R-SIGN-01
- QCV-24 vong doi track    -> R-TRK-02 / R-TRK-04

Day la ket qua kiem TU DONG; reviewer phai mo CVAT xac nhan truoc khi chot
(muc do cua reviewer duoc ghi vao cot note).

Usage:
  python tools/make_qc_sheet.py --exports submission/cvat_export/v1 \
      --session-report submission/session.md --out submission/qc2_sheet.csv
"""
from __future__ import annotations

import argparse
import csv
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from svmlab import check_tracks, gold_compare  # noqa: E402
from svmlab.cvat_video import Video, load  # noqa: E402

HEADER = ["label_id", "clip", "frame", "track_id", "label", "qc_code", "severity",
          "rule_id", "ambiguous_pending", "note"]
SEVERITY_BY_CODE = {"QCV-21": "chính", "QCV-22": "chính", "QCV-23": "nhẹ", "QCV-24": "chính"}
# Rule ID trong guideline_v1.md cho tung loi.
RULE_BY_CODE = {
    "QCV-21": "R-TRK-01",
    "QCV-22": "R-LIGHT-01",
    "QCV-23": "R-LANE-01",
    "QCV-24": "R-TRK-04",
}
# Lop khong phai vach -> rule hinh hoc khac.
GEOM_RULE_BY_LABEL = {
    "lane": "R-LANE-01",
    "road_curb": "R-LANE-01",
    "stop_line": "R-MARK-01",
    "crosswalk": "R-MARK-01",
    "drivable": "R-MARK-01",
    "road_arrow": "R-MARK-01",
    "road_text": "R-MARK-01",
    "traffic_light": "R-SIGN-01",
    "traffic_sign": "R-SIGN-01",
}
# Hạn mức lấy mẫu theo QC_PLAN.md: overlap 12, mỗi clip riêng 8.
QUOTA = {"clip_086": 12}
DEFAULT_QUOTA = 8
# Ứng viên check_tracks: ưu tiên lấy mẫu có lỗi để reviewer xem kỹ.
HEAD_FRAMES = range(0, 16)
MID_FRAMES = range(16, 34)
TAIL_FRAMES = range(34, 50)


def reference_files(exports: Path, team: str, clips: list[str]) -> dict[str, Path]:
    """Nguồn kiểm cho từng clip: team-gold nếu có, nếu không bản v1 cuối."""
    refs = gold_compare.qc_reference_exports(exports, team, clips)
    return refs


def candidate_frames(video: Video, clip: str, quota: int,
                     issues: dict[tuple[str, int, int], tuple] | None = None) -> list[tuple[int, int, str]]:
    """Chọn (frame, track_id, label) theo 3 đoạn đầu/giữa/cuối.

    Mỗi track tối đa 3 frame và trải đều 3 vùng; ưu tiên frame có ứng viên lỗi
    để reviewer xem kỹ chỗ đáng ngờ trước.
    """
    rng = random.Random(f"{clip}:{quota}")
    per_track: dict[int, list[int]] = {t.id: list(t.frames) for t in video.tracks}

    def buckets(frames: list[int]) -> list[int]:
        head = [f for f in frames if f in HEAD_FRAMES]
        mid = [f for f in frames if f in MID_FRAMES]
        tail = [f for f in frames if f in TAIL_FRAMES]
        return [head[0] if head else None, mid[0] if mid else None, tail[0] if tail else None]

    picked: list[tuple[int, int, str]] = []
    used: dict[int, int] = {}
    # Pass 1: mỗi track một frame ở mỗi vùng, ưu tiên ứng viên lỗi.
    for track in video.tracks:
        for f in buckets(per_track[track.id]):
            if f is None or used.get(track.id, 0) >= 3:
                continue
            picked.append((f, track.id, track.label))
            used[track.id] = used.get(track.id, 0) + 1

    # Pass 2: bù cho tới quota bằng frame còn lại, xen kẽ 3 vùng.
    for track in video.tracks:
        if len(picked) >= quota:
            break
        rest = [f for f in per_track[track.id] if f not in [p[0] for p in picked]]
        rng.shuffle(rest)
        for f in sorted(rest, key=lambda x: (x % 3, x)):
            if len(picked) >= quota or used.get(track.id, 0) >= 3:
                break
            picked.append((f, track.id, track.label))
            used[track.id] = used.get(track.id, 0) + 1

    # Ưu tiên ứng viên lỗi: sắp xếp lại để có lỗi lên đầu.
    if issues:
        picked.sort(key=lambda p: (0 if (clip, p[0], p[1]) in issues else 1,))
    return picked[:quota]


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--exports", required=True, type=Path)
    ap.add_argument("--session-report", required=True, type=Path)
    ap.add_argument("--out", required=True, type=Path)
    ap.add_argument("--team", default="WELCOME")
    ap.add_argument("--seed", type=int, default=20)
    args = ap.parse_args(argv)

    clips = gold_compare.qc_clips_from_session(args.session_report.read_text(encoding="utf-8-sig"))
    refs = reference_files(args.exports, args.team, clips)

    # Lỗi tự động theo (clip, frame, track_id) cho từng file nguồn kiểm.
    issues: dict[tuple[str, int, int], tuple[str, str, str, str]] = {}
    for clip, path in refs.items():
        video = load(path)
        for item in check_tracks.run_checks(video):
            key = (clip, int(item.frame), int(item.track))
            if key in issues:
                continue
            rule = RULE_BY_CODE.get(item.code, "R-TRK-01")
            if item.code == "QCV-23":
                rule = GEOM_RULE_BY_LABEL.get(item.label, "R-LANE-01")
            elif item.code == "QCV-24" and "vắng" in item.detail:
                rule = "R-TRK-02"
            issues[key] = (item.code, SEVERITY_BY_CODE.get(item.code, ""), rule, item.detail)

    rows: list[dict] = []
    n = 0
    for clip in clips:
        video = load(refs[clip])
        quota = QUOTA.get(clip, DEFAULT_QUOTA)
        picked = candidate_frames(video, clip, quota, issues)
        for frame, track_id, label in picked:
            n += 1
            found = issues.get((clip, frame, track_id))
            if found:
                code, severity, rule_id, message = found
            else:
                code, severity, rule_id, message = "", "", "", ""
            rows.append({
                "label_id": f"QC-{n:03d}",
                "clip": clip,
                "frame": frame,
                "track_id": track_id,
                "label": label,
                "qc_code": code,
                "severity": severity,
                "rule_id": rule_id,
                "ambiguous_pending": "no",
                "note": message,
            })

    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=HEADER)
        writer.writeheader()
        writer.writerows(rows)
    n_issue = sum(1 for r in rows if r["qc_code"])
    print(f"Da ghi {args.out}: {len(rows)} dong tren {len(clips)} clip ({n_issue} co loi tu dong)")
    for clip in clips:
        c = sum(1 for r in rows if r["clip"] == clip)
        print(f"  {clip}: {c} nhan")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
