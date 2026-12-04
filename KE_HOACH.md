# Kế hoạch Day 20 · Nhóm WELCOME

Mã nhóm: `WELCOME` · Mã phiên: `D20-AI20k` · Hình thức: nhóm 5 người · Nộp trước 23:59 ngày lab.

Trước khi làm: `git pull`, và trên Windows đặt `$env:PYTHONUTF8='1'` (không thì script báo lỗi mã hóa). Lệnh mẫu nằm ở mục [Lệnh](#lệnh-chạy-script).

## Clip được phân (từ mã phiên + mã nhóm)

| Vai trò | Clip | Phần tử chính (metadata) | Ai gán |
|---|---|---|---|
| **Overlap** (mọi annotator gán độc lập) | `clip_086` | lane, đêm | Lâm, Tuấn Anh, Hùng |
| Riêng 1 | `clip_011` | road_arrow / traffic_light | Lâm |
| Riêng 2 | `clip_024` | road_curb | Hùng |
| Riêng 3 | `clip_126` | road_curb | Hùng |
| Riêng 4 | `clip_157` | traffic_sign | Tuấn Anh |
| Riêng 5 | `clip_233` | crosswalk | Lâm |
| Riêng 6 | `clip_354` | traffic_light | Tuấn Anh (cũng là clip làm pre-label) |
| Stretch (không tính điểm) | `clip_226`, `clip_243` | — | ai xong sớm |

Kết quả này tính bằng `svmlab.session assign` trên 30 clip của `clip_metadata.csv`. Nếu `pool.txt` của Coach khác thì chạy lại `assign` và chia lại clip riêng.

## Ai làm gì

| Thành viên | Bí danh | Vòng 1 | Vòng 2 (đổi vai ở Task 6) | Tệp phụ trách |
|---|---|---|---|---|
| **Doãn Tùng Lâm** | `lam` | Data lead + Annotator | Kiểm chéo clip của Hùng | `session.md`, chạy script (check_tracks, iaa_video, scrub, verify), `clip_metadata.csv`, commit và push cuối |
| **Trần Tuấn Anh** | `tuananh` | Annotator; Task 2 pre-label trên `clip_354` | Kiểm chéo clip của Lâm | `prelabel_report.md`, `prelabel/` (XML gốc + XML đã review) |
| **Hoàng Mạnh Hùng** | `hung` | Annotator | Kiểm chéo clip của Tuấn Anh | export `cvat_export/v0` và `v1` của mình |
| **Nguyễn Đức Hạnh** | — | Reviewer/QA: setup Project CVAT, đo IAA v0 cùng Lâm, ghi 3 bất đồng | Phân xử team-gold, kiểm ≥ 60 nhãn | `qc2_sheet.csv`, `gold_report.md`, `decision.md`, mục Phân tích bất đồng trong `iaa_report.md` |
| **Nguyễn Tiến Thịnh** | — | Guideline owner: guideline v0, edge-case log, gửi CR | Guideline v1 + changelog, QA phụ (lấy mẫu QC cùng Hạnh), làm slide | `guideline_v0.pdf`, `guideline_v1.pdf`, `changelog.md`, `edge_cases.csv`, `cr_ids.txt`, `present.pdf` |

Mỗi người tự điền `exit_ticket_retro.md` của mình (hoặc form nếu Coach thu qua form). Bí danh dùng đúng một kiểu, viết liền không dấu, giữ nguyên ở cả v0 và v1.

## Lớp nhãn (đề xuất cho guideline v0)

`lane`, `road_curb`, `crosswalk`, `traffic_light`, `traffic_sign`. Lý do và 5 quy tắc nháp nằm ở [submission/guideline_v0.md](submission/guideline_v0.md). Thịnh chốt lại ở Task 1 sau khi xem clip thật.

## Trước buổi

- [ ] **Lâm**: hỏi Coach link tải pool clip đã làm mờ, `pool.txt` và XML pre-label (hiện `data/clips/` trống). Không tự tải YouTube rồi cắt.
- [ ] **Hạnh**: tạo Project trên CVAT lớp, dán `cvat/labels.json` vào Labels → Raw.
- [ ] **Tuấn Anh, Hùng, Thịnh**: gửi tài khoản GitHub cho Lâm để điền `TEAM.md`; Hạnh cấp quyền ghi vào fork.
- [ ] **Thịnh**: đọc nháp `guideline_v0.md` và quy tắc Road v2.0.
- [ ] **Cả nhóm**: `git pull`, chạy `py check_setup.py`.

## Lịch trong buổi (240′)

| Mốc | Task | Ai | Kết quả |
|---|---|---|---|
| 0′ | Phân clip | Lâm | `submission/session.md` |
| 0–20′ | 1 Guideline v0 | Thịnh chủ trì, cả nhóm | 5 lớp + 5 rule, gán thử 3 frame `clip_086`, edge case ≥ 3. Lưu `guideline_v0.pdf` **trước khi** gán |
| 20–40′ | 2 Pre-label | Tuấn Anh | Review ≤ 10 track `clip_354`, đo accept/edit/delete/missed |
| 40–75′ | 3 Round 1 | Lâm, Tuấn Anh, Hùng | Gán `clip_086` **độc lập, không trao đổi**, rồi clip riêng. Export CVAT for video 1.1 vào `cvat_export/v0/` |
| 75–95′ | 4 IAA v0 | Hạnh + Lâm | Báo cáo v0, chọn 3 bất đồng (clip, frame, mỗi người gán gì) |
| 95–115′ | 5 Triage + CR | Thịnh + cả nhóm | Phân loại A/B/C, ≥ 5 edge case, ≥ 3 CR qua form, ≥ 1 được duyệt; có v1 và changelog |
| 115–140′ | 6 Round 2 + QA | 3 annotator, sau đó Hạnh + Thịnh | Gán lại `clip_086` theo v1, export `v1/` **trước khi** phân xử. Hạnh làm team-gold; lấy mẫu ≥ 60 nhãn trên 7 clip (~8 nhãn/clip + 4); `gold_compare`; `decision.md` |
| 140–150′ | 7 Slide | Thịnh + Hạnh | 5 slide, mọi chỉ số có số |
| 150–195′ | Present | Hạnh hoặc Thịnh | 4′ trình bày + 1′ hỏi đáp |

## Lưu ý điểm số

- Kết quả nhãn (25đ): điểm F1 so với team-gold tăng từ 0 đ ở F1 0,50 đến 15 đ ở F1 0,85, nên vòng 2 trên `clip_086` quan trọng nhất. Lỗi chính ≤ 5% được thêm 10 đ.
- Mọi kết luận phải có số liệu: thiếu −5 mỗi kết luận (tối đa −10).
- Mọi thay đổi guideline phải đi qua form CR: sửa miệng −5.
- Phải có ≥ 3 CR, trong đó ≥ 1 được duyệt. Phải có ≥ 5 edge case và mẫu QC ≥ 60 nhãn, mỗi clip bắt buộc có nhãn đều có mẫu.

## Nộp bài (Lâm phụ trách)

1. `iaa_report.md` hai vòng; Hạnh điền mục Phân tích bất đồng.
2. `cvat_video scrub submission`, rồi chạy lại `check_tracks`, `iaa_video`, `gold_compare`.
3. `session verify ... --submission submission` cho tới khi sạch lỗi.
4. `git add -- TEAM.md submission/`, kiểm danh sách file (không video, ảnh, email) rồi commit và push.
5. Mở fork ở cửa sổ ẩn danh để kiểm tra; cả 5 người nộp **cùng link fork** lên LMS.

## Lệnh chạy script

Thay `$team = 'WELCOME'`, `$ov = 'clip_086'`. Tên export: `WELCOME_clip_086_lam.xml`, `..._tuananh.xml`, `..._hung.xml`, `..._team-gold.xml`.

```powershell
$env:PYTHONUTF8 = '1'
py -m svmlab.session assign --team WELCOME --code 'D20-AI20k' --pool data/pool.txt --clips-dir data/clips --out submission/session.md
py -m svmlab.iaa_video submission/cvat_export/v0/WELCOME_clip_086_lam.xml submission/cvat_export/v0/WELCOME_clip_086_tuananh.xml submission/cvat_export/v0/WELCOME_clip_086_hung.xml --out iaa_v0.md
```

Danh sách đầy đủ các lệnh (prelabel, check_tracks, iaa hai vòng, gold_compare, scrub, verify) xem `SUBMISSION.md` mục 3.
