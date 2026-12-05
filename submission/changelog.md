# Changelog guideline v0 → v1

Mỗi dòng trỏ tới một đề xuất (CR) đã được Coach duyệt trên form lớp. Chi tiết bằng chứng ở `cr_form.csv` và `edge_cases.csv`.

| Rule ID | Thay đổi (thêm / sửa / bỏ) | CR | Lý do (có số liệu) |
|---|---|---|---|
| R-LANE-01 | sửa: điểm đầu ở vết sơn gần camera nhất, điểm cuối không vượt y = 520 (clip_086), 4–6 điểm | CR-01 | clip_086 (EC-07): điểm xa R1 hung y=526 vs tuananh y=637 (lệch 111 px); lane lệch TB 7,1 px, chỉ 26% ≤ 5 px; F1 lane 0,57–0,73 |
| R-SIGN-02 | sửa: chỉ gán khi nhận ra ký hiệu QCVN 41; bảng tên trường, cơ quan không gán; group khác other | CR-02 | clip_086 (EC-08, EC-09): traffic_sign F1 lam↔tuananh 0,17 (13 TP / 79 FP / 50 FN) |
| R-TRK-02, R-TRK-03 | sửa: phần tử đứng yên bị che giữ một track + occluded, không giới hạn số frame | CR-03 | clip_086 f18–26 (EC-10): lam tách biển cấm thành 2 track, hung giữ 1 track; ID switch lam↔tuananh 3,50/100 track-frame |
| R-AMB-01 | thêm: mọi clip gán đủ 5 lớp nếu xuất hiện; bảng lý do không giới hạn clip | CR-04 | clip_086 (EC-12): road_curb F1 với hung 0,00 (FN 73, 75) vs 0,88 lam↔tuananh |
| R-LANE-02 | sửa: bắt buộc L1, R1; L2/R2 chỉ khi thấy ≥ 10 frame và ≥ 100 px; vạch bị che gần hết giữ track + occluded | CR-05 | clip_086 (EC-13, EC-06): L2/R2 chỉ lam gán, mỗi track 4–6 frame; lane FP 31 và 25 |
| R-LANE-02 | sửa: xe đổi làn giữ một track, position theo frame đầu | CR-06 | clip_157 (EC-14): L1 #7 qua giữa ảnh ở f44, chân vạch x=277 → 688 |
