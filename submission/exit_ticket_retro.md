# Exit ticket và retro · Day 20

Mỗi thành viên điền phần tự chấm dưới tên tài khoản GitHub của mình. Nhóm trả lời retro một lần. Nếu lớp dùng form riêng, dùng câu hỏi và nơi nộp đã được thông báo.

## Tự chấm (7 điểm)

1. Chỉ số đồng thuận nào thay đổi rõ nhất từ v0 sang v1? Ghi cả hai giá trị.
2. Quy tắc hoặc ca biên nào khó xử lý nhất? Ghi Rule ID hoặc CR ID và một clip/frame minh họa.
3. Nhóm quyết định Release, Hold hay Rework? Dẫn cỡ mẫu và số liệu QC giải thích quyết định.

### MrNguyen05 (Nguyễn Tiến Thịnh · Guideline owner)

1. F1 traffic_sign giữa lam↔tuananh trên `clip_086` thay đổi rõ nhất: **0,17 → 0,92** (13 TP / 79 FP / 50 FN → 46 TP / 4 FP / 4 FN), sau CR-02 (R-SIGN-02: chỉ gán biển nhận ra ký hiệu QCVN 41). Kèm theo: F1 gộp tuananh↔hung **0,38 → 0,84**, ID switch lam↔tuananh **3,50 → 0,00** / 100 track-frame.
2. Khó nhất là **R-LANE-01 (CR-01)**, ví dụ `clip_086` f0: điểm xa của vạch R1 lệch 111 px giữa các bản (hung y=526, tuananh y=637). CR-01 đã được duyệt và F1 lane tuananh↔hung tăng 0,57 → 0,77. Nhưng độ lệch hình học gần như không đổi: 7,1 → 7,0 px, chỉ **26%** điểm lệch ≤ 5 px ở cả hai vòng. Luật về điểm đầu/cuối giúp hai bản khớp nhau, nhưng chưa giúp vẽ sát tâm vạch trong cảnh đêm, đường ướt.
3. Nhóm quyết định **Release**. Cỡ mẫu **60 nhãn đã kiểm** (12 ở clip_086, 8 ở mỗi clip riêng). Lỗi nặng: **0**. Lỗi chính: **1/60 = 1,7%**, dưới ngưỡng 5%. Lỗi nhẹ: **8** (QCV-23). Ca mơ hồ chờ CR: **0** (theo `gold_report.md` và `decision.md`). Với vai trò Guideline owner: không còn ca mơ hồ chờ CR, nên guideline v1 đủ ổn định để Release.

### doantunglam (Doãn Tùng Lâm · Data lead, annotator `lam`)

1. Trên `clip_086`, F1 gộp lam↔tuananh tăng **0,58 → 0,87**. F1 traffic_sign lam↔tuananh tăng **0,17 → 0,92**. ID switch lam↔tuananh giảm **3,50 → 0,00** / 100 track-frame. α lane.style và lane.color đều đạt **1,000** ở v1 (v0: 0,890 và 1,000).
2. Khó nhất là **R-LANE-01 (CR-01)** về điểm đầu và điểm cuối của vạch. Ở `clip_086` f0, điểm đầu R1 của ba bản là lam (809, 636), hung (804, 633), tuananh (890, 719). Sau v1, lệch TB của cặp hung ↔ tuananh vẫn là 7,0 px và chỉ 26% điểm nằm trong ngưỡng 5 px. Với biển, ca khó nhất là **R-SIGN-02 (CR-02)** ở `clip_086` f22–49: lam gán bảng tên trường xanh f22–38 và biển xanh nhỏ f37–49, làm F1 traffic_sign lam ↔ tuananh chỉ 0,17. Lỗi này là của mình; sau CR-02 mình bỏ các track đó và F1 đạt 0,92.
3. Nhóm quyết định **✓ Release**. Cỡ mẫu **60 nhãn đã kiểm**. Lỗi nặng: **0**. Lỗi chính: **1 trên 60 = 1,7%**, dưới ngưỡng 5%. Lỗi nhẹ: **8**. Ca mơ hồ chờ CR: **0** (theo `gold_report.md` và `decision.md`).

### plastma65 (Trần Tuấn Anh · Annotator `tuananh`)

1. F1 gộp tuananh↔hung trên `clip_086` tăng rõ nhất: **0,38 → 0,84**. Phần lớn nhờ road_curb tuananh↔hung **0,00 → 0,87** (v0 hung không gán lề, FN 75; v1 áp CR-04/R-AMB-01). Riêng bản của mình với lam: F1 traffic_sign **0,17 → 0,92**, ID switch **3,50 → 0,00** / 100 track-frame.
2. Khó nhất với mình là **R-SIGN-02 (CR-02)**, `clip_086` f24–49: v0 mình gán 3 biển xanh chỉ dẫn nhỏ (≈ 10–16 px, ca EC-09), ban đêm không đọc được ký hiệu nên không chắc là biển QCVN 41 hay bảng hiệu. 3 track này gây phần lớn trong 79 FP traffic_sign lam↔tuananh. CR-02 được duyệt (không nhận ra ký hiệu thì không gán), v1 mình bỏ 3 track, chỉ giữ biển cấm đỗ f0–49 (occluded f18–27 theo CR-03) → F1 traffic_sign 0,92.
3. Nhóm quyết định **✓ Release**. Cỡ mẫu **60 nhãn đã kiểm** (12 ở `clip_086`, 8 ở mỗi clip riêng, gồm `clip_157` và `clip_354` của mình). Lỗi nặng: **0**. Lỗi chính: **1/60 = 1,7%**, dưới ngưỡng 5%. Lỗi nhẹ: **8** (QCV-23). Ca mơ hồ chờ CR: **0** (theo `gold_report.md`, `decision.md`). Bản v1 `clip_086` của mình so team-gold: F1 **0,86** (traffic_sign 0,98, road_curb 0,87, lane 0,79), ID switch **0**, kappa lane.style/lane.color **1,00**.

### duchanhdev (Nguyễn Đức Hạnh · Reviewer/QA · đo IAA, dựng team-gold, QC 2)

1. Chỉ số đồng thuận thay đổi rõ nhất từ v0 sang v1: **F1 gộp trên clip overlap `clip_086` 0,38–0,59 (v0) → 0,84–0,87 (v1)**. Cụ thể cặp khó nhất là `hung ↔ tuananh`: **0,38 → 0,84**, vì `road_curb` của cặp này từ **F1 = 0,00** (v0, hung không gán lề, FN 75) lên **0,87** sau CR-04/R-AMB-01. Kèm theo **ID switch 2,73–3,50 / 100 track-frame (v0) → 0,00 (v1)** ở cả 3 cặp, và **Krippendorff α (lane.style) 0,890 [0,792; 0,976] → 1,000 [1,000; 1,000]**.

2. Khó xử lý nhất là **R-LANE-01 (CR-01)** ở mức hình học, và **R-SIGN-02 (CR-02)** ở mức ngưỡng gán. Cụ thể `clip_086` f0: điểm xa của vạch R1 lệch **111 px** giữa các bản (hung y=526, tuananh y=637) → sau CR-01, F1 lane `hung ↔ tuananh` tăng 0,57 → 0,77 nhưng độ lệch trung bình vẫn **7,0 px** và chỉ **26%** cặp nằm trong ngưỡng ≤ 5 px. Với `traffic_sign`: v0 `lam ↔ tuananh` chỉ **13 TP / 79 FP / 50 FN (F1 = 0,17)** vì một bên gán bảng tên trường, bên kia gán biển cấm đỗ tại cùng vị trí; CR-02 chốt ngưỡng "chỉ gán khi nhận ra ký hiệu QCVN 41" và v1 cả 3 bản đều khớp **46 TP / 4 FP / 4 FN (F1 = 0,92)**.

3. Nhóm quyết định **✓ Release**. Cỡ mẫu **60 nhãn đã kiểm** (đủ 7 clip bắt buộc: 12 nhãn clip_086 + 8 nhãn mỗi clip 011/024/126/157/233/354). Lỗi nặng (severe): **0**. Lỗi chính (major): **1 trên 60 = 1,7%**, dưới ngưỡng 5%. Lỗi nhẹ: **8** (đều QCV-23, nhảy hình 10–22 px, dưới ngưỡng chấp nhận 5 px của R-LANE-01). Ca mơ hồ chờ CR: **0**. Theo thứ tự quy tắc: không có lỗi nặng → không Rework; không có dòng QC sai cấu trúc; đủ 60 nhãn; 1,7% ≤ 5% → **✓ Release**.

4. *(Ghi chú thêm cho phần Reviewer)* — Team-gold là **bản chuẩn do Reviewer phân xử**, không phải bản sao của một người. Các chỉ số dùng để chấm:
   - F1 v1 so team-gold: **hung 0,97 · lam 0,92 · tuananh 0,86** → trung bình **0,92 = 15/15 điểm F1**.
   - ID switch so gold: **0** ở cả 3 người (0,00 / 100 track-frame).
   - Kappa `lane.style` = `lane.color` = **1,00** ở cả 3 người; flicker thuộc tính trong gold = **0**.
   - Quy mô: **5 track · 250 track-frame** (5 track × 50 frame).

### hung096849 (Hoàng Mạnh Hùng · Annotator `hung`)

1. Chỉ số thay đổi rõ nhất với mình là F1 `road_curb` giữa hung↔tuananh trên `clip_086`: **0,00 → 0,87**. Ở v0 mình không gán lề (FN 75). Ở v1 mình gán 79 track-frame khớp với Tuấn Anh (79 TP / 2 FP / 21 FN). Nhờ vậy F1 gộp hung↔tuananh tăng **0,38 → 0,84**.
2. Khó nhất với mình là **R-AMB-01 (CR-04)**, ví dụ `clip_086` f0 (EC-12). Ở v0 mình chưa hiểu rõ guideline: mình tưởng chỉ gán lớp chính của clip (lane), nên bỏ cả lớp `road_curb`, trong khi lam gán 4 track và tuananh gán 3 track lề đường. Sang v1, CR-04 ghi rõ "gán đủ 5 lớp nếu xuất hiện", và đồng đội hỗ trợ mình gán đúng. F1 `road_curb` của mình so với team-gold đạt **1,00** (100 TP / 0 FP / 0 FN).
3. Mình đồng ý với quyết định **✓ Release**. Cỡ mẫu **60 nhãn đã kiểm**. Lỗi nặng: **0**. Lỗi chính: **1/60 = 1,7%**, dưới ngưỡng 5%. Lỗi nhẹ: **8**. Ca mơ hồ chờ CR: **0**. F1 v1 của mình so với team-gold là **0,97**, ID switch **0,00** / 100 track-frame (theo `gold_report.md` và `decision.md`).

## Retro nhóm (3 điểm)

1. **Bước nào trong quy trình nhóm muốn giữ lại? Vì sao?**
   Vòng **review thử chung trên clip overlap để chẩn đoán đúng nguyên nhân bất đồng trước khi sửa guideline**. Cụ thể: ở v0, chỉ số F1 gộp trên `clip_086` chỉ ở **0,38–0,59**, nhưng khi tách theo từng lớp và từng cặp người thì ra ngay 3 mẫu bất đồng có nguyên nhân khác nhau và **cả 3 đều là định nghĩa chưa thống nhất, không phải lỗi về kỹ năng vẽ**:
   - `road_curb` hung ↔ tuananh: **F1 = 0,00** (73 TP / 73 FP / 0 FN) — hai người vẽ hai vỉa đối nhau trên cùng đường đô thị.
   - `traffic_sign` lam ↔ tuananh: **F1 = 0,17** (13 TP / 79 FP / 50 FN) — một bên gán bảng tên trường, một bên gán biển cấm đỗ.
   - `lane` hung ↔ tuananh: **độ lệch TB 7,1 px, chỉ 26% cặp ≤ 5 px** — quy ước về điểm đầu/điểm cuối chưa đủ thống nhất.
   Nếu không tách theo lớp thì 3 loại lỗi này bị gộp làm một con số “F1 thấp” và không ai biết phải sửa gì. Sau khi tách, **6 CR** ra từ các con số này và v1 đạt **F1 0,84–0,87, α = 1,000, ID switch = 0,00**. Bước này giữ lại.

2. **Bước nào khiến nhóm mất thời gian hoặc bất đồng nhiều nhất?**
   **Ngắm hình học của vạch làn (R-LANE-01)**, ví dụ `clip_086` f0: điểm xa của vạch R1 lệch **111 px** giữa các bản (hung y=526, tuananh y=637). Sau khi CR-01 được duyệt và quy tắc “điểm đầu ở vết sơn gần camera nhất, điểm cuối không vượt y = 520” được đưa vào, **F1 lane hung ↔ tuananh tăng 0,57 → 0,77** nhưng độ lệch trung bình giảm chỉ từ **7,1 → 7,0 px** và tỉ lệ ≤ 5 px vẫn là **26%**. Nghĩa là không ai vẽ sai quy tắc nữa, nhưng mỗi người vẽ một điểm khác nhau theo một tiêu chuẩn hình học khác nhau. Nhóm phải vẽ lại 3 bản chỉ để đo lại độ lệch, tốn thời gian mà không làm tăng được chỉ số.

3. **Lần sau nhóm sẽ đổi việc gì và ai sẽ phụ trách?**
   - **Thêm một quy tắc về “vị trí trực quan” vào R-LANE-01 trước khi vòng 1 bắt đầu**, ví dụ: vẽ theo trục vạch và phải có điểm ở giữa vạch ở mỗi frame, thay vì chỉ chốt điểm đầu/điểm cuối. AI phụ trách: **MrNguyen05 (Guideline owner)** — đưa vào CR-07 trước khi mở vòng 1.
   - **Giao 3 frame để chung trên clip overlap trước khi chốt v0** để kiểm chứng nhanh có ai hiểu sai quy tắc không. AI phụ trách: **duchanhdev (Reviewer/QA)** — chủ trì so sánh và báo cáo bằng số liệu.
   - **Lấy mẫu theo từng lớp, không lấy mẫu ngẫu nhiên theo track**: trong QC 2 của vòng này, mẫu 60 nhãn có 12 nhãn clip_086 và 8 nhãn mỗi clip còn lại. AI phụ trách: **plastma65 (Annotator tuananh)** — phủ biên mẫu theo lớp để cả lane, road_curb và traffic_sign đều có mẫu.
   - **Đo lại thuộc tính `traffic_light.color` và `traffic_sign.group` trên clip riêng** (clip_011, clip_354 có nhãn traffic_light), vì hiện α cho 2 thuộc tính này **không xác định** trên clip overlap (0 đơn vị đo được cho traffic_light.color; 45–50 cặp cùng một giá trị cho traffic_sign.group). AI phụ trách: **doantunglam (Annotator lam)** — xuất bản đo lặp cho clip riêng.
