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

- `WELCOME_clip_086_hung.xml` · `9bbac8e9274d88abdc6234819e11338b9d63fe758df5942c909c90bd8c149953`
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

- `WELCOME_clip_086_hung.xml` · `6f158ffc5abf2aa05a0fd6d4268eb69c162d4864cda09acfefd0e808e08f9dab`
- `WELCOME_clip_086_lam.xml` · `96476b1156bc0329d917b207e998e51957c4629418dc18ae9a242e8f6b287fdd`
- `WELCOME_clip_086_tuananh.xml` · `72129d2f7fa7a7f05f6791d059bdcb92ed4afc1aaeb553be58946e1443fe3b0a`

## Phân tích bất đồng

