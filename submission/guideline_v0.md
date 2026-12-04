# Guideline v0 · Nhóm Welcome · Road v2.0 · Ngày …

> NHÁP do Claude soạn trước buổi. Nhóm (Guideline owner: Nguyễn Tiến Thịnh) xem clip thật, sửa ngưỡng rồi mới xuất PDF `guideline_v0.pdf`. Chỉ gán phần tử đường, không gán xe, người.

## 1. Lớp cốt lõi (5 lớp) và lý do

Dùng đúng 5 lớp này cho cả hai vòng trên overlap `clip_086` và 6 clip riêng.

| Lớp | Kiểu | Thuộc tính bắt buộc | Vì sao chọn (theo clip của nhóm) |
|---|---|---|---|
| lane | polyline | position, style, color, kind | `clip_086` (overlap, đêm) có phần tử chính là lane; cho đo độ lệch polyline và kappa `lane.style`, `lane.color` |
| road_curb | polyline | — | phần tử chính của `clip_024`, `clip_126` |
| crosswalk | polygon | — | phần tử chính của `clip_233` |
| traffic_light | rectangle | color (đổi theo thời gian), type | `clip_011`, `clip_354`; cho đo flicker và kappa `traffic_light.color` |
| traffic_sign | rectangle | group | `clip_157`; cho đo kappa `traffic_sign.group` |

Không gán: drivable, road_arrow, road_text, stop_line (polygon lớn hoặc ít xuất hiện trong clip của nhóm). Mũi tên ở `clip_011` ghi vào edge_cases.csv, không gán.

## 2. Năm quy tắc quan trọng nhất cho video

Khuôn: `[R-<NHÓM>-<số>] Khi <kịch bản>, thì <lớp | thuộc tính | hình học> phải <hành vi>, đạt <tiêu chí đo được>.`
Nguồn: Road v2.0 · phiên bản v0. Ngưỡng trong ngoặc vuông là giá trị nháp, nhóm chốt sau khi xem clip.

1. **[R-TRK-01]** Khi một phần tử còn trong khung hình, thì nó phải giữ đúng một track ID suốt clip, đạt 0 ID switch trên overlap clip. Ví dụ dương: vạch đứt là một polyline. Ví dụ âm: tách vạch đứt thành nhiều track.
2. **[R-TRK-02]** Khi xe hoặc người che phần tử ≤ [5] frame liên tiếp, thì giữ nguyên track và bật `occluded`; không tạo track mới. Đạt: số track mới sau che = 0.
3. **[R-TRK-03]** Khi phần tử rời khung hình hoặc bị che > [5] frame, thì kết thúc track ở frame cuối còn thấy (outside), không kéo nội suy qua khoảng không thấy.
4. **[R-TRK-04]** Khi phần tử xuất hiện lại sau khi đã kết thúc, hoặc là vật mới, thì mở track mới. Chỉ được nối lại vào track cũ khi chắc chắn cùng một vật.
5. **[R-LIGHT-01]** Khi đèn đổi màu thật, thì `traffic_light.color` đổi đúng frame đèn đổi; một đèn không được đổi qua lại trong < [3] frame. Đạt: 0 ca flicker (check_tracks không báo QCV-22).

Hình học: lane và road_curb vẽ từ gần ra xa, nằm trên tâm vạch, lệch ≤ 5 px (quy ước Day 11), thêm điểm ở chỗ cong. Đèn và biển < [8] px không gán, hộp sát mép.

## 3. Ca chưa rõ (để ngỏ, ghi vào edge_cases.csv)

- Vạch mờ hoặc chói đèn trong cảnh đêm (`clip_086`): gán hay bỏ?
- Biển phụ đi kèm biển chính: một hộp hay hai (`group=supplementary`)?
- Đèn đếm ngược và đèn bị che một phần: gán `color` là gì khi không thấy rõ?
