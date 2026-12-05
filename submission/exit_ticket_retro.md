# Exit ticket và retro · Day 20

Nếu Coach thu trong repo, sao chép mẫu vào `submission/exit_ticket_retro.md`. Mỗi thành viên điền phần tự chấm dưới tên tài khoản GitHub của mình. Nhóm trả lời retro một lần. Nếu Coach phát form, dùng câu hỏi và nơi nộp do Coach cung cấp.

## Tự chấm (7 điểm)

1. Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1? Ghi cả hai giá trị.
2. Quy tắc hoặc ca biên nào khó xử lý nhất? Ghi Rule ID hoặc CR ID và một clip/frame minh họa.
3. Nhóm quyết định Release, Hold hay Rework? Dẫn cỡ mẫu và số liệu QC giải thích quyết định.

### MrNguyen05 (Nguyễn Tiến Thịnh · Guideline owner)

1. F1 traffic_sign giữa lam↔tuananh trên `clip_086` thay đổi rõ nhất: **0,17 → 0,92** (13 TP / 79 FP / 50 FN → 46 TP / 4 FP / 4 FN), sau CR-02 (R-SIGN-02: chỉ gán biển nhận ra ký hiệu QCVN 41). Kèm theo: F1 gộp tuananh↔hung **0,38 → 0,84**, ID switch lam↔tuananh **3,50 → 0,00** / 100 track-frame.
2. Khó nhất là **R-LANE-01 (CR-01)**, ví dụ `clip_086` f0: điểm xa của vạch R1 lệch 111 px giữa các bản (hung y=526, tuananh y=637). CR-01 đã được duyệt và F1 lane tuananh↔hung tăng 0,57 → 0,77. Nhưng độ lệch hình học gần như không đổi: 7,1 → 7,0 px, chỉ **26%** điểm lệch ≤ 5 px ở cả hai vòng. Luật về điểm đầu/cuối giúp hai bản khớp nhau, nhưng chưa giúp vẽ sát tâm vạch trong cảnh đêm, đường ướt.
3. …
   <!-- Gợi ý: lấy dòng quyết định trong gold_report.md: số nhãn đã kiểm, số lỗi nặng/chính, % lỗi chính, có nhãn ambiguous_pending không. -->

### doantunglam (Doãn Tùng Lâm · Data lead, annotator `lam`)

<!-- BẢN NHÁP: Lâm xem và sửa trước khi nộp. -->

1. Trên `clip_086`, F1 gộp lam↔tuananh tăng **0,58 → 0,87**. F1 traffic_sign lam↔tuananh tăng **0,17 → 0,92**. ID switch lam↔tuananh giảm **3,50 → 0,00** / 100 track-frame. α lane.style và lane.color đều đạt **1,000** ở v1 (v0: 0,890 và 1,000).
2. Khó nhất với mình là **R-LANE-02 (CR-05 và CR-06)** trên `clip_011`. Track L1 #1 (f0–16) và L2 #9 (f22–49) có thể là cùng một vạch, chưa xác nhận trong CVAT. Bản v1 có 85 cảnh báo QCV-23 (hình nhảy > 10 px) và 8 cảnh báo QCV-21 (ID nhảy) cần mở CVAT kiểm. <!-- Lâm bổ sung ví dụ cụ thể nếu có. -->
3. <!-- chờ gold_report.md: số nhãn đã kiểm, lỗi nặng/chính, % lỗi chính, quyết định Release/Hold/Rework. -->

### plastma65 (Trần Tuấn Anh · Annotator `tuananh`)

1. F1 gộp tuananh↔hung trên `clip_086` tăng rõ nhất: **0,38 → 0,84**. Phần lớn nhờ road_curb tuananh↔hung **0,00 → 0,87** (v0 hung không gán lề, FN 75; v1 áp CR-04/R-AMB-01). Riêng bản của mình với lam: F1 traffic_sign **0,17 → 0,92**, ID switch **3,50 → 0,00** / 100 track-frame.
2. Khó nhất với mình là **R-SIGN-02 (CR-02)**, `clip_086` f24–49: v0 mình gán 3 biển xanh chỉ dẫn nhỏ (≈ 10–16 px, ca EC-09), ban đêm không đọc được ký hiệu nên không chắc là biển QCVN 41 hay bảng hiệu. 3 track này gây phần lớn trong 79 FP traffic_sign lam↔tuananh. CR-02 được duyệt (không nhận ra ký hiệu thì không gán), v1 mình bỏ 3 track, chỉ giữ biển cấm đỗ f0–49 (occluded f18–27 theo CR-03) → F1 traffic_sign 0,92.
3. … <!-- chờ gold_report.md của Hạnh: số nhãn đã kiểm, lỗi nặng/chính, % lỗi chính, quyết định -->

## Retro nhóm (3 điểm)

1. Bước nào trong quy trình nhóm muốn giữ lại? Vì sao?
2. Bước nào khiến nhóm mất thời gian hoặc bất đồng nhiều nhất? Nêu một tình huống cụ thể.
3. Lần sau nhóm sẽ đổi việc gì và ai sẽ phụ trách?
