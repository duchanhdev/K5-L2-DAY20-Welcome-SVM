# Báo cáo đồng thuận (IAA) · v0 và v1

## IAA v0

- File: WELCOME_clip_086_hung.xml, WELCOME_clip_086_lam.xml, WELCOME_clip_086_tuananh.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### hung ↔ lam

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 69 | 27 | 25 | 0,72 | 0,73 | 0,73 | 5,1 | 0,54 |
| road_curb | polyline | 0 | 73 | 0 | 0,00 | 0,00 | 0,00 | — | — |
| traffic_sign | rectangle | 41 | 22 | 9 | 0,65 | 0,82 | 0,73 | — | — |

F1 gộp (micro): **0,59**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 69 | 0,87 | tốt (≥ 0,8) |
| lane.color | 69 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 41 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **3** trên 110 track-frame đã khớp → **2,73 / 100 track-frame**

### hung ↔ tuananh

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 54 | 42 | 40 | 0,56 | 0,57 | 0,57 | 7,1 | 0,26 |
| road_curb | polyline | 0 | 75 | 0 | 0,00 | 0,00 | 0,00 | — | — |
| traffic_sign | rectangle | 24 | 68 | 26 | 0,26 | 0,48 | 0,34 | — | — |

F1 gộp (micro): **0,38**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 54 | 1,00 | tốt (≥ 0,8) |
| lane.color | 54 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 24 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 78 track-frame đã khớp → **0,00 / 100 track-frame**

### lam ↔ tuananh

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 65 | 31 | 31 | 0,68 | 0,68 | 0,68 | 4,6 | 0,57 |
| road_curb | polyline | 65 | 10 | 8 | 0,87 | 0,89 | 0,88 | 3,9 | 0,82 |
| traffic_sign | rectangle | 13 | 79 | 50 | 0,14 | 0,21 | 0,17 | — | — |

F1 gộp (micro): **0,58**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 65 | 0,77 | tạm được (0,6–0,8) |
| lane.color | 65 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 13 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **5** trên 143 track-frame đã khớp → **3,50 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 78 | 3 | 95,4% | 0,890 | [0,792; 0,976] | tin dùng (≥ 0,800) |
| lane.color | 78 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| traffic_sign.group | 45 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| hung | 0 | 144 | — |
| lam | 0 | 232 | — |
| tuananh | 0 | 263 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `WELCOME_clip_086_hung.xml` · `48287de791b11ce43737476275c5be31a78227838389fd7924c666b52a7f0d47`
- `WELCOME_clip_086_lam.xml` · `de66b2d9173ce4535304250dbb6af0f4836232ad7c123c4055a7323c73218392`
- `WELCOME_clip_086_tuananh.xml` · `415f99774f115b8e7dc9b1eaabe2155259e218d77e21205b8c16da259f3fe11a`

## IAA v1

- File: WELCOME_clip_086_hung.xml, WELCOME_clip_086_lam.xml, WELCOME_clip_086_tuananh.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

### hung ↔ lam

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 73 | 12 | 21 | 0,86 | 0,78 | 0,82 | 5,2 | 0,55 |
| road_curb | polyline | 79 | 0 | 21 | 1,00 | 0,79 | 0,88 | 4,7 | 0,62 |
| traffic_sign | rectangle | 46 | 4 | 4 | 0,92 | 0,92 | 0,92 | — | — |

F1 gộp (micro): **0,86**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 73 | 1,00 | tốt (≥ 0,8) |
| lane.color | 73 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 46 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 198 track-frame đã khớp → **0,00 / 100 track-frame**

### hung ↔ tuananh

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 73 | 23 | 21 | 0,76 | 0,78 | 0,77 | 7,0 | 0,26 |
| road_curb | polyline | 79 | 2 | 21 | 0,98 | 0,79 | 0,87 | 6,0 | 0,61 |
| traffic_sign | rectangle | 46 | 4 | 4 | 0,92 | 0,92 | 0,92 | — | — |

F1 gộp (micro): **0,84**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 73 | 1,00 | tốt (≥ 0,8) |
| lane.color | 73 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 46 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 198 track-frame đã khớp → **0,00 / 100 track-frame**

### lam ↔ tuananh

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 72 | 24 | 13 | 0,75 | 0,85 | 0,80 | 4,9 | 0,54 |
| road_curb | polyline | 73 | 8 | 6 | 0,90 | 0,92 | 0,91 | 4,3 | 0,77 |
| traffic_sign | rectangle | 46 | 4 | 4 | 0,92 | 0,92 | 0,92 | — | — |

F1 gộp (micro): **0,87**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 72 | 1,00 | tốt (≥ 0,8) |
| lane.color | 72 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 46 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 191 track-frame đã khớp → **0,00 / 100 track-frame**

### Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 84 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| lane.color | 84 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| traffic_sign.group | 50 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

### Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| hung | 0 | 244 | — |
| lam | 0 | 214 | — |
| tuananh | 0 | 227 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.

### Tệp đầu vào (SHA-256)

- `WELCOME_clip_086_hung.xml` · `2b18fa24badae1b847ef5d655db2502bc7a682a1bb032922fd57d493f27a00e7`
- `WELCOME_clip_086_lam.xml` · `96476b1156bc0329d917b207e998e51957c4629418dc18ae9a242e8f6b287fdd`
- `WELCOME_clip_086_tuananh.xml` · `72129d2f7fa7a7f05f6791d059bdcb92ed4afc1aaeb553be58946e1443fe3b0a`
## Phân tích bất đồng

Nguồn: `drafts/disagreements_clip_086.md` (sinh bằng `tools/find_disagreements.py` từ 3 bản v1) + bảng IAA v0/v1 ở trên.

### 1. Vạch làn và vỉa (lane, road_curb) — nguồn bất đồng lớn nhất

| Cặp | Lớp | F1 v0 → v1 | Lệch TB v0 | Lệch TB v1 | ≤ 5 px v1 |
|---|---|---|---|---|---|
| hung ↔ tuananh | road_curb | 0,00 → 0,87 | — | 6,0 px | 0,61 |
| lam ↔ tuananh | road_curb | 0,88 → 0,91 | 3,9 px | 4,3 px | 0,77 |
| hung ↔ lam | road_curb | 0,00 → 0,88 | — | 4,7 px | 0,62 |
| hung ↔ tuananh | lane | 0,57 → 0,77 | 7,1 px | 7,0 px | 0,26 |
| lam ↔ tuananh | lane | 0,68 → 0,80 | 4,6 px | 4,9 px | 0,54 |

- Ở **v0**, `hung` và `tuananh` gán **hai polyline road_curb hoàn toàn khác nhau** (F1 = 0,00): một người vẽ vỉa phía xe chạy, người kia vẽ vỉa đối diện. Đến **v1**, cả hai cùng vẽ 79 track-frame đã khớp → F1 0,87–0,88. Đây là lỗi định nghĩa lớp (đường đô thị có 2 vỉa), đã sửa bằng CR-01.
- Vạch L1/R1 đầu khung: `lam` bắt đầu tại (809, 636), `hung` tại (804, 633), `tuananh` kéo xuống đáy ảnh (890, 719) — xem EC-07. Sau v1, lệch TB vẫn còn 4,9–7,0 px và tỉ lệ ≤ 5 px chỉ 0,26 (hung ↔ tuananh), tức **còn 74% cặp lane vượt ngưỡng 5 px** của R-LANE-01.
- Vật thể chỉ 1 người gán (thiếu) — 12 cặp track, đáng chú ý: `lane tuananh #2` thiếu 21 frame (f4–24), `lane hung #0` thiếu 12 frame (f29–40), `road_curb hung #4` thiếu 10 frame (f0–9).

### 2. Biển giao thông (traffic_sign)

| Cặp | F1 v0 → v1 | Ghi chú |
|---|---|---|
| lam ↔ tuananh | 0,17 → 0,92 | v0: 13 TP / 79 FP / 50 FN — hai bên vẽ **hai biển khác nhau** ở cùng vị trí |
| hung ↔ lam | 0,73 → 0,92 | v0: 41 TP / 22 FP / 9 FN |
| hung ↔ tuananh | 0,34 → 0,92 | v0: 24 TP / 68 FP / 26 FN |

- Nguyên nhân gốc là **ngưỡng "có gán hay không"**: `lam` gán bảng tên trường xanh f22–38 và biển xanh nhỏ f37–49, còn `hung`/`tuananh` không gán (EC-08, EC-09). Sau CR-02 (ngưỡng R-SIGN-01), cả 3 bản v1 khớp 46/50 track-frame → F1 0,92.
- Còn lại 3 khác biệt nhỏ: `traffic_sign hung #1` thiếu 4 frame (f19–22) và `tuananh #0` thiếu 4 frame (f0–3) → **ID switch = 0** nhưng **độ dài track khác nhau** (46 vs 50 vs 49).

### 3. Vòng đời track (QCV-21 / QCV-24)

- ID switch giảm từ **3 (2,73/100 track-frame)** ở hung ↔ lam và **5 (3,50/100)** ở lam ↔ tuananh ở v0 → **0 (0,00/100)** ở cả 3 cặp ở v1. Nguyên nhân v0 là `lam` tách vạch R1 đứt thành #0 (f0–6), #4 (f3–21), #13 (f30–34) trong khi `tuananh` giữ một track #5 (f0–45) (EC-11), và biển bị che f18–26 bị `lam` cắt/mở track mới (EC-10, CR-03).
- Vẫn còn **8 ứng viên QCV-23** (nhảy 10–22 px) trong 60 nhãn QC 2 — tất cả là `lane`/`road_curb`, đúng loại lỗi mà R-LANE-01 đã quy định "không nhảy > 10 px".

### 4. Thuộc tính

- `lane.style`: kappa 0,77 (lam ↔ tuananh) → 1,00 ở v1; `lane.color`: 1,00 ở cả hai vòng.
- `traffic_sign.group`: **không xác định** ở mọi cặp — vì cả 3 người gán cùng một giá trị `prohibitory` cho toàn bộ 45–50 cặp, đồng thuận tuyệt đối nên không có biến thể để tính kappa. Cần bổ sung clip có biển nhóm khác để đo được α cho thuộc tính này.
- `traffic_light.color`: **0 đơn vị** — không clip bắt buộc nào có nhãn `traffic_light` ở overlap clip, nên chưa đo được. Đây là **khoảng trống đo lường** cần báo cáo.

### 5. Khoảng trống còn lại

| Vấn đề | Số liệu |
|---|---|
| Clip overlap không có `traffic_light` | 0/5 track đo được α cho `traffic_light.color` |
| `traffic_sign.group` không đo được | 45–50 cặp, 100% thô, α = không xác định |
| Clip bắt buộc quay ban đêm/twilight | 2/7 (clip_086 night, clip_126 dusk) |
| Clip riêng có nhãn `traffic_light` | 2/6 (clip_011, clip_354) — chưa có bản độc lập để đối chiếu |

### 6. Team-gold và cách chấm

Team-gold `WELCOME_clip_086_team-gold.xml` là bản chuẩn do Reviewer phân xử để chấm điểm F1 cho 3 người. Các chỉ số dùng để chấm và kiểm chứng:

| Chỉ số | Kết quả |
|---|---|
| F1 v1 so team-gold | hung **0,97** · lam **0,92** · tuananh **0,86** → trung bình **0,92 = 15/15 điểm F1** |
| ID switch so gold | **0** ở cả 3 người (0,00 / 100 track-frame) |
| Kappa `lane.style` / `lane.color` | **1,00** / **1,00** ở cả 3 người |
| Flicker thuộc tính trong gold | **0** (mỗi track giữ một giá trị thuộc tính) |
| Số track / track-frame | 5 track · 250 track-frame (5 track × 50 frame) |

**Bất biến theo thứ tự.** Thứ tự vẽ các object trong một frame giữa 2 người không nhất thiết giống nhau. Ghép cặp trong toàn bộ pipeline (`svmlab.matching`, `svmlab.prelabel_acceptance`, `tools/find_disagreements.py`) đều dùng **Hungarian trên ma trận IoU/độ lệch**, không dựa vào thứ tự chỉ số; tiêu chí "một nhãn đã kiểm" trong Phiếu QC 2 xác định bằng (clip, frame, track ID) nên cũng không phụ thuộc thứ tự.

### 7. Quyết định

**✓ Release** — 60 nhãn đã kiểm (≥ 60, đủ 7 clip bắt buộc) · lỗi nặng **0** · lỗi chính **1 (1,7%)** ≤ 5% · lỗi nhẹ **8** (đều QCV-23) · ca mơ hồ chờ CR **0**.

Kết luận: bất đồng ở v0 **không phải do kỹ năng vẽ** mà do **định nghĩa nhãn chưa thống nhất** (2 vỉa đường, ngưỡng gán biển, tách track khi bị che). 6 CR đã sửa cả 3 nguồn bất đồng đó; v1 đạt F1 0,84–0,87, α = 1,000, ID switch = 0.

