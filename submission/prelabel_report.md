# Báo cáo pre-label

- Model: YOLOE-26s-seg (nhóm tự chạy, prompt: traffic light, traffic sign, conf 0.15)
- Pre-label: WELCOME_clip_354_model.xml (9 track)
- Đã sửa: WELCOME_clip_354_review.xml (4 track)
- Đã review: 9/9 track pre-label

| Accept | Edit | Delete | Missed |
|---|---|---|---|
| 0 (0%) | 1 (11%) | 8 (89%) | 3 |

Tỉ lệ accept / edit / delete tính trên số track pre-label đã review.
Missed là số track chỉ có trong bản đã sửa. Số này phản ánh các track bỏ sót mà nhóm đã bổ sung.

## Model bỏ sót (dài nhất trước, chọn tối đa 3 điểm cho báo cáo)

| Track | Lớp | Frame | Số frame |
|---|---|---|---|
| #1 | traffic_light | f0–f49 | 50 |
| #2 | traffic_sign | f0–f49 | 50 |
| #3 | traffic_sign | f0–f49 | 50 |

## Chi tiết theo track

| Trạng thái | Track model | Track đã sửa | Lớp | Lý do sửa |
|---|---|---|---|---|
| edit | 0 | 0 | traffic_light | thuộc tính |
| delete | 1 | — | traffic_light | — |
| delete | 2 | — | traffic_light | — |
| delete | 3 | — | traffic_light | — |
| delete | 4 | — | traffic_light | — |
| delete | 5 | — | traffic_light | — |
| delete | 6 | — | traffic_light | — |
| delete | 7 | — | traffic_light | — |
| delete | 8 | — | traffic_light | — |

## Ghi chú review (Task 2 · `clip_354` · người review: `tuananh`)

- **Nguồn pre-label:** YOLOE-26s-seg (open-vocabulary), nhóm tự chạy bằng `tools/prelabel_yoloe.py`, prompt `traffic light`, `traffic sign`, conf 0,15, nối track theo IoU. Model không sinh lane, road_curb, crosswalk.
- **Track đã review:** cả 9 track của model, ID `0,1,2,3,4,5,6,7,8` (≤ 10 track). Review trong CVAT local (task `clip_354`), export CVAT for video 1.1. File `WELCOME_clip_354_review.xml` chỉ giữ hai lớp model phụ trách (traffic_light, traffic_sign), để số missed không tính lớp model không được giao. Bản đầy đủ có thêm crosswalk và road_curb nằm ở `cvat_export/v0/WELCOME_clip_354_tuananh.xml`.
- **Bối cảnh clip:** xe dừng đèn đỏ ở nút giao, camera gần như đứng yên (trôi lên khoảng 15 px trong 50 frame).

### Lý do từng quyết định

| Track model | Quyết định | Lý do |
|---|---|---|
| 0 | edit (thuộc tính) | Đúng đèn xe chính trên giá, hộp giữ nguyên. Model ghi `color=unknown` ở 22/50 frame vì LED bị chụp lúc tối (5 fps). Bóng sáng luôn là bóng trên cùng nên sửa thành `red` cả 50 frame, không đổi màu, 0 flicker. |
| 1 | delete | Hộp ôm **đồng hồ đếm ngược** (số đỏ), không phải bóng đèn. Ghi vào edge case. |
| 2, 7, 8 | delete (gộp lại thành track mới) | Cùng một **đèn mũi tên rẽ trái** nhưng model tách thành 3 track (f0–17, f28–31, f47–49) và hộp lệch sang tán cây, rộng 22 px so với thân đèn khoảng 11 px. Gán lại 1 track, hộp sát thân đèn, f0–f49, `color=red`. Script không ghép được với hộp cũ (IoU < 0,5) nên tính là delete + missed. |
| 3, 4, 5, 6 | delete | Hai đĩa tròn tối ở mép trái là **mặt sau của 2 biển báo tròn** trên cột sơn đỏ trắng, không phải đèn. Model còn tách chúng thành 4 track chồng nhau. Mặt biển không nhìn thấy nên không gán. |

### Ví dụ model bỏ sót (3 track missed)

1. **Biển cấm đi ngược chiều** (`traffic_sign`, `group=prohibitory`, f0–f49): khoảng 18×17 px, nằm trước nền pano quảng cáo đỏ, nên prompt `traffic sign` ở conf 0,15 không bắt được.
2. **Biển cấm đỗ xe** (`traffic_sign`, `prohibitory`, f0–f49), ngay dưới biển trên: nền xanh, nhỏ, có người đi bộ che một phần ở vài frame (bật `occluded`, giữ nguyên track).
3. **Đèn mũi tên rẽ trái** (`traffic_light`, f0–f49): model có thấy nhưng định vị sai và đứt track (xem bảng trên). Đây là lỗi tracking và định vị, không phải lỗi phát hiện.

### Rút ra

- 0% accept: pre-label của YOLOE cho đèn và biển ở clip này **không dùng thẳng được**. Lỗi chính là nhầm vật thể giống đèn (mặt sau biển, đồng hồ đếm ngược) và tách một vật thành nhiều track.
- Đề xuất cho guideline/CR (Thịnh quyết định): (a) đồng hồ đếm ngược không gán là `traffic_light`; (b) mặt sau biển không gán; (c) đèn LED tối ở một vài frame do tốc độ chụp vẫn giữ màu bóng đang bật, không đổi sang `off`.
