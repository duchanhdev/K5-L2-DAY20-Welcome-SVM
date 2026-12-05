# Phương án lấy mẫu QC 2 · Nhóm WELCOME

Tài liệu nội bộ cho Hạnh (Reviewer/QA) và Thịnh (QA phụ). Đây là **kế hoạch**, không phải kết quả: chỉ điền `submission/qc2_sheet.csv` sau khi mở CVAT kiểm từng nhãn trên bản **v1 cuối**.

## 1. Nguồn kiểm

| Clip | Vai | Nguồn kiểm (v1 cuối) | Lớp có nhãn (theo export hiện có) |
|---|---|---|---|
| clip_086 | Overlap | `WELCOME_clip_086_team-gold.xml` | lane, road_curb, traffic_sign |
| clip_011 | Riêng 1 (Lâm) | `WELCOME_clip_011_lam.xml` | lane, road_curb, crosswalk, traffic_light, traffic_sign |
| clip_024 | Riêng 2 (Hùng) | `WELCOME_clip_024_hung.xml` | road_curb, lane, crosswalk, traffic_sign |
| clip_126 | Riêng 3 (Hùng) | `WELCOME_clip_126_hung.xml` | road_curb (3 track) |
| clip_157 | Riêng 4 (Tuấn Anh) | `WELCOME_clip_157_tuananh.xml` | traffic_sign, lane, road_curb |
| clip_233 | Riêng 5 (Lâm) | `WELCOME_clip_233_lam.xml` | lane, road_curb, traffic_sign, crosswalk |
| clip_354 | Riêng 6 (Tuấn Anh) | `WELCOME_clip_354_tuananh.xml` | traffic_light, traffic_sign, crosswalk, road_curb |

Cả 7 clip đều có nhãn, nên clip nào cũng phải có mẫu. Stretch `clip_226`, `clip_243` không lấy mẫu.

## 2. Hạn mức: 60 nhãn = 12 (overlap) + 6 × 8

Một nhãn = bộ `clip, frame, track_id` trong XML v1 cuối. Lấy ở **đầu (f0–15), giữa (f16–33), cuối (f34–49)**, mỗi track tối đa 2 frame.

| Clip | Số mẫu | Phân theo lớp | Ưu tiên kiểm |
|---|---|---|---|
| clip_086 | 12 | lane 4 (L1, R1 × đầu/giữa/cuối), road_curb 4, traffic_sign 4 | Biển cấm bị che f18–26 (EC-10), bảng tên trường f25 (EC-08), biển xanh nhỏ f40 (EC-09), vạch R1 f0 (EC-07) |
| clip_011 | 8 | lane 3, road_curb 2, crosswalk 1 (f0–4), traffic_light 1, traffic_sign 1 | Vạch bị xe buýt che f10–30 |
| clip_024 | 8 | road_curb 4, lane 2, traffic_sign 1, crosswalk 1 | Ứng viên check_tracks (xem mục 3) |
| clip_126 | 8 | road_curb 8 (cả 3 track) | Chạng vạng, vỉa tối |
| clip_157 | 8 | traffic_sign 3, lane 3, road_curb 2 | Biển tròn dưới cầu vượt f30–36 (EC-01), billboard f45 (EC-05) |
| clip_233 | 8 | lane 3, road_curb 2, traffic_sign 2, crosswalk 1 (f45–49) | Vạch trắng sát vỉa |
| clip_354 | 8 | traffic_light 4 (2 track), traffic_sign 2, crosswalk 1, road_curb 1 | Màu đèn đỏ liền mạch, đèn mũi tên một hộp (EC-02) |

Clip ít nhãn hơn hạn mức thì lấy hết, phần thiếu bù sang `clip_086`.

## 3. Ứng viên lỗi đã biết (check_tracks trên v1 hiện có, ngày 05/12)

Chỉ là **ứng viên**, phải mở CVAT xác nhận rồi mới ghi mã QC.

- `clip_024_hung.xml`: 8 ứng viên QCV-21 (traffic_sign #1 nhảy 66–97 px ở f6–f8; #2 nhảy 42–103 px ở f4–f8; road_curb #4 dừng f45, #7 bắt đầu f46) và 9 ứng viên QCV-23 (crosswalk #0 nhảy 10–74 px ở f2–f10; road_curb #3 14,2 px ở f8). → đưa f6–f8 của #1, #2 và f46 của #7 vào mẫu.
- `clip_126_hung.xml`: 0 ứng viên.
- Các clip còn lại: chạy lại khi có v1: `py -m svmlab.check_tracks submission/cvat_export/v1/<file>.xml`.

## 4. Cách điền `qc2_sheet.csv`

- Cột: `label_id,clip,frame,track_id,label,qc_code,severity,rule_id,ambiguous_pending,note`.
- `label_id` đặt `QC-001` … ; một nhãn nhiều lỗi → nhiều dòng **cùng** `label_id` và cùng `clip,frame,track_id`.
- Nhãn đạt: để trống `qc_code` và `severity`.
- Có lỗi: điền đủ `qc_code`, `severity`, `rule_id` (đúng Rule ID trong guideline, ví dụ `R-TRK-01`).
  - QCV-21 ID (chính) · QCV-22 flicker thuộc tính (chính) · QCV-23 hình nhảy > 10 px (nhẹ) · QCV-24 vòng đời track (chính).
- `ambiguous_pending=yes` khi nhãn còn bất đồng vì CR **chờ duyệt** (CR-01…CR-04); còn lại `no`.

## 5. Sau khi điền

```powershell
$env:PYTHONUTF8 = '1'
py -m svmlab.gold_compare --gold submission/cvat_export/v1/WELCOME_clip_086_team-gold.xml submission/cvat_export/v1/WELCOME_clip_086_lam.xml submission/cvat_export/v1/WELCOME_clip_086_tuananh.xml submission/cvat_export/v1/WELCOME_clip_086_hung.xml --qc submission/qc2_sheet.csv --qc-exports submission/cvat_export/v1 --team WELCOME --session-report submission/session.md --out submission/gold_report.md
```

Quyết định theo thứ tự: ≥ 1 lỗi nặng → ↻ Rework · phiếu sai → sửa và chạy lại · < 60 nhãn → kiểm thêm · lỗi chính > 5% → ↻ Rework · còn nhãn chờ CR → ⏸ Hold · còn lại → ✓ Release. Với 60 nhãn, **4 lỗi chính** (6,7%) đã là Rework; tối đa 3 lỗi chính (5,0%).
