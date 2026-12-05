# Memo quyết định (5 dòng)

<!-- Điền số liệu thật. Mỗi kết luận phải có số đi kèm (−5 điểm cho mỗi kết luận không số liệu). -->
<!-- Chọn đúng một kết luận từ gold_report.md: ✓ Release, ⏸ Hold hoặc ↻ Rework. -->

Nhóm: WELCOME Guideline: v1 Ngày: 05/12/2026
Mẫu kiểm: 60 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 1,7% · lỗi nhẹ: 8
Đồng thuận (overlap clip_086): F1 0,38–0,59 (v0) → 0,84–0,87 (v1), kappa lane.style 0,77–1,00 (v1), α 0,890 → 1,000 (CI 95% [1,000; 1,000]), ID switch/100 track-frame 2,73–3,50 (v0) → 0,00 (v1)
F1 v1 so team-gold: hung 0,97 · lam 0,92 · tuananh 0,86 (TB 0,92 = 15/15 điểm F1); gold là bản chuẩn do Reviewer phân xử, không phải bản sao của một người: 5 track · 250 track-frame, ID switch 0/100 track-frame ở cả 3 người, kappa lane.style = lane.color = 1,00, flicker 0
Quyết định: ✓ Release — lý do: 0 lỗi nặng, lỗi chính 1/60 = 1,7% ≤ 5%, 0 ca mơ hồ chờ CR.
Rủi ro còn lại: 2/7 clip bắt buộc quay ban đêm/twilight (clip_086 night, clip_126 dusk) nên độ sáng thấp hơn 5/7 clip ban ngày; 8 lỗi nhẹ QCV-23 (nhảy hình 10–22 px) chưa sửa vì ≤ 5 px là ngưỡng chấp nhận được trong R-LANE-01 và sửa cần chạy lại IAA; CHƯA làm mờ khuôn mặt và biển số trong 9 clip (theo thẻ metadata) nên clip chỉ lưu trên máy nhóm và CVAT lớp, không commit lên repo.
