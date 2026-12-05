# Guideline v1 (BẢN SOẠN SẴN · áp CR-01…CR-06) · Nhóm WELCOME · Road v2.0 · Ngày 04/12/2026

> **Bản soạn sẵn, chưa phải v1 chính thức.** Đã áp CR-05 (duyệt) và CR-01, 02, 03, 04, 06 (chờ duyệt). Chỉ chép phần của CR nào **đã duyệt** vào `submission/guideline_v1.md`. Tối đa một trang. Chỉ gán phần tử đường, **không gán xe, người**. Clip 10 s · 5 fps · 50 frame · 1280×720. CVAT **Track mode**, xuất CVAT for video 1.1. Pre-label (YOLOE-26s-seg) chỉ có `traffic_light`/`traffic_sign` và luôn để `group=other`: **phải sửa**, không nhận nguyên.

## 1. Lớp cốt lõi (5 lớp) và lý do

| Lớp | Kiểu | Thuộc tính bắt buộc | Vì sao chọn (theo clip của nhóm) |
|---|---|---|---|
| lane | polyline | position, style, color, kind | Overlap `clip_086` (đêm): vạch vàng liền bên trái, vạch trắng đứt bên phải làn xe mình; đo độ lệch polyline, kappa `style`, `color` |
| road_curb | polyline | — | `clip_024`, `clip_126` (vỉa hè); vỉa sơn đỏ-trắng ở `clip_011`, `clip_157`, đảo giao thông `clip_354` |
| crosswalk | polygon | — | `clip_233` (f49), `clip_354` (cả clip), `clip_011` (f0) |
| traffic_light | rectangle | color (đổi theo thời gian), type | `clip_354`: 3 cụm đèn đỏ ở xa, có đèn mũi tên và bảng đếm ngược; đo flicker, kappa `color` |
| traffic_sign | rectangle | group | `clip_157`, `clip_243`; `clip_086` có biển chỉ dẫn xanh (f≈20–30) và biển cấm đỗ (f≈40–49) |

Không gán: `drivable`, `road_text`, `stop_line`, `road_arrow` (không clip nào có làm phần tử chính; ghi vào edge_cases.csv nếu gặp). *(CR-04)* **[R-AMB-01]** Khi gán bất kỳ clip nào (overlap, riêng), thì gán đủ cả 5 lớp nếu phần tử xuất hiện và đạt ngưỡng; cột "vì sao chọn" chỉ là lý do, không giới hạn clip.

## 2. Năm quy tắc quan trọng nhất cho video

Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.` Nguồn: Road v2.0 · v1.

1. **[R-TRK-01] ID ổn định.** Khi một phần tử còn thấy trong khung hình, thì nó giữ **một track ID** suốt clip; vạch đứt là **một** polyline nối qua các khoảng trống. Đạt: 0 ID switch, 0 ứng viên QCV-21. (−) pre-label `clip_354` tách một đèn ở x≈585 thành 3 track #2, #7, #8.
2. **[R-TRK-02] Khi bị che.** *(CR-03)* Khi xe/người che phần tử **đứng yên** (biển, đèn, vạch, vỉa, crosswalk) — **không giới hạn số frame** — hoặc phần tử khác ≤ 5 frame, thì giữ track, bật `occluded`, vẽ vị trí ước lượng. Vạch làn bị xe máy che một đoạn mà hai đầu vẫn thấy → vẽ liền qua chỗ che. Đạt: 0 track mới sau che, 0 QCV-24 "vắng giữa chừng". (−) pre-label `clip_157` #0 tắt/bật ở f32, f35, f37.
3. **[R-TRK-03] Kết thúc track.** *(CR-03)* Khi phần tử ra khỏi khung hình, phần tử **không đứng yên** bị che **> 5 frame**, hoặc nhỏ hơn ngưỡng ở R-SIGN-01, thì đặt `outside` từ frame đầu tiên không còn thấy; không nội suy qua đoạn không thấy.
4. **[R-TRK-04] Bắt đầu track mới.** Khi một vật mới vào khung hình và đạt ngưỡng R-SIGN-01, thì mở track ở **frame đầu tiên** thấy rõ nó; vật đã kết thúc rồi quay lại → track mới. Không tạo track **< 3 frame**. Đạt: 0 QCV-24 track ngắn.
5. **[R-LIGHT-01] Màu đèn theo thời gian.** Khi đèn đổi màu thật, thì `color` đổi **đúng frame** màu mới sáng; mỗi màu giữ **≥ 3 frame**. Mũi tên sáng → màu của mũi tên. Đèn bị cây che hoặc không đọc được màu → `unknown`; tắt rõ → `off`; vàng nhấp nháy → `type=beacon`, giữ `yellow`. Đạt: 0 QCV-22. (−) pre-label `clip_354` #0: red 28 / unknown 22 frame, 3 ứng viên flicker.

## 3. Quy ước hình học và đối tượng

- **[R-LANE-01]** lane, road_curb: *(CR-01)* điểm đầu ở **vết sơn (mép vỉa) gần camera nhất còn thấy**, không kéo tới mép ảnh nếu ở đó không có sơn; đi một chiều, **4–6 điểm**; lane nằm trên **tâm vạch**, curb trên mép tiếp giáp mặt đường; lệch ≤ 5 px. Điểm cuối ở vết sơn xa nhất còn thấy, **không vượt lên trên y = 520** (ở `clip_086`); điểm cuối giữa các bản lệch ≤ 20 px. Vệt phản chiếu đèn hậu trên mặt đường ướt (`clip_086` f40–49) **không** phải vạch. Keyframe ≤ 5 frame; không nhảy > 10 px giữa 2 frame (QCV-23).
- **[R-LANE-02]** `position`: L1/R1 = vạch trái/phải sát làn xe mình (ở `clip_086`: vàng liền = L1, trắng đứt = R1); L2/R2 = vạch kế tiếp; xa hơn = `other`. `kind=double` → **một** polyline ở giữa hai vạch. *(v1 · CR-05)* Khi gán lane, thì **bắt buộc gán L1 và R1**; chỉ gán L2/R2 khi vạch đó thấy liên tục **≥ 10 frame** và dài **≥ 100 px**; vạch bị xe che gần hết (không còn đoạn sơn nào thấy) thì giữ track L1/R1, bật `occluded`, không mở track mới. Đạt: 0 track L2/R2 < 10 frame. *(CR-06)* Xe đổi làn làm vạch đi qua giữa ảnh → **giữ một track**, `position` theo frame đầu của track, không cắt track để đổi position.
- **[R-MARK-01]** crosswalk: **một** polygon 4–6 điểm bao toàn bộ dải vạch; phần ngoài khung cắt theo mép ảnh.
- **[R-SIGN-01]** traffic_light, traffic_sign: hộp sát mép vật, gán khi cạnh ngắn **≥ 8 px** (đèn xa ở `clip_354` rộng 9–12 px). Vật bị mép ảnh cắt: hộp phần thấy được.
- **[R-SIGN-02]** Là `traffic_sign`: *(CR-02)* chỉ khi **nhận ra ký hiệu** biển QCVN 41 nhìn **mặt trước**; bảng tên trường, cơ quan, tổ dân phố và biển không nhận ra ký hiệu thì **không gán**; mọi hộp có `group` khác `other`; `group` cấm (P) `prohibitory`, hiệu lệnh (R) `mandatory`, cảnh báo (W) `warning`, chỉ dẫn (I) `information`, biển phụ (S) `supplementary`. **Không** gán: biển quảng cáo, bảng hiệu cửa hàng, mặt sau biển. Bảng **đếm ngược** không phải đèn riêng. Biển tên đường, biển số nhà không gán. Biển tròn treo dưới cầu vượt là `traffic_sign` (`clip_157` f30–36). Đèn mũi tên và đèn tròn chung một thân đèn → **một** hộp cho cả thân, `color` theo đèn đang sáng (`clip_354` f10). (−) pre-label `clip_157` #1 f45–48 hộp 551 px là billboard; `clip_354` #3–#6 ở mép trái là mặt sau biển tròn, không phải đèn.

## 4. Review pre-label và xuất file

- **Review:** nạp `_model.xml` vào task cùng video (Upload annotations → CVAT for video 1.1). Mỗi track xét theo mục 2–3: đúng → **accept**; sai hình, thuộc tính, vòng đời → **edit**; không phải vật cần gán → **delete**; vật bị bỏ sót → thêm track (**missed**). Giữ nguyên file `_model.xml` gốc.
- **Xuất:** Actions → Export task dataset → **CVAT for video 1.1**, **tắt Save images**; giải nén, chỉ lấy `annotations.xml`.
- **Tên:** `WELCOME_<clip>_<bídanh>.xml` (bí danh liền, không dấu, giữ nguyên ở v0 và v1: `lam`, `tuananh`, `hung`, `team-gold`); bản review pre-label `WELCOME_clip_354_review.xml`. Task CVAT đặt tên đúng mã clip, giữ tên video gốc.
- **Nơi lưu:** `prelabel/` · vòng 1 `cvat_export/v0/` (lưu **trước khi** trao đổi) · vòng 2 `cvat_export/v1/` (lưu **trước khi** phân xử). Chạy `cvat_video scrub` trước khi nộp; sai định dạng thì xuất lại, không sửa tay XML.

## 5. Ca chưa rõ (để ngỏ, ghi vào edge_cases.csv)

- Không còn ca để ngỏ (ca đổi làn → CR-06).
