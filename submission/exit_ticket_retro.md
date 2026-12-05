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

## Retro nhóm (3 điểm)

1. Bước nào trong quy trình nhóm muốn giữ lại? Vì sao?
2. Bước nào khiến nhóm mất thời gian hoặc bất đồng nhiều nhất? Nêu một tình huống cụ thể.
3. Lần sau nhóm sẽ đổi việc gì và ai sẽ phụ trách?
