# Báo cáo đồng thuận (IAA)

- File: WELCOME_clip_086_lam.xml, WELCOME_clip_086_tuananh.xml, WELCOME_clip_086_hung.xml
- Frame dùng: tất cả 50
- Ghép box/polygon khi IoU ≥ 0,50; polyline khi lệch ≤ 20 px

## lam ↔ tuananh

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

## lam ↔ hung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 69 | 25 | 27 | 0,73 | 0,72 | 0,73 | 5,1 | 0,54 |
| road_curb | polyline | 0 | 0 | 73 | 0,00 | 0,00 | 0,00 | — | — |
| traffic_sign | rectangle | 41 | 9 | 22 | 0,82 | 0,65 | 0,73 | — | — |

F1 gộp (micro): **0,59**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 69 | 0,87 | tốt (≥ 0,8) |
| lane.color | 69 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 41 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **3** trên 110 track-frame đã khớp → **2,73 / 100 track-frame**

## tuananh ↔ hung

| Lớp | Kiểu | TP | FP | FN | Precision | Recall | F1 | Lệch TB (px) | ≤ 5 px |
|---|---|---|---|---|---|---|---|---|---|
| lane | polyline | 54 | 40 | 42 | 0,57 | 0,56 | 0,57 | 7,1 | 0,26 |
| road_curb | polyline | 0 | 0 | 75 | 0,00 | 0,00 | 0,00 | — | — |
| traffic_sign | rectangle | 24 | 26 | 68 | 0,48 | 0,26 | 0,34 | — | — |

F1 gộp (micro): **0,38**

| Thuộc tính | Số cặp | Kappa | Đọc |
|---|---|---|---|
| traffic_light.color | 0 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |
| lane.style | 54 | 1,00 | tốt (≥ 0,8) |
| lane.color | 54 | 1,00 | tốt (≥ 0,8) |
| traffic_sign.group | 24 | — | không xác định (không có cặp hoặc mọi cặp cùng một giá trị) |

ID switch: **0** trên 78 track-frame đã khớp → **0,00 / 100 track-frame**

## Krippendorff α (nominal, gộp mọi annotator)

| Thuộc tính | Số đơn vị | Số annotator | % thô | α | CI 95% (bootstrap, seed 20) | Đọc |
|---|---|---|---|---|---|---|
| traffic_light.color | 0 | 3 | — | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |
| lane.style | 78 | 3 | 95,4% | 0,890 | [0,790; 0,977] | tin dùng (≥ 0,800) |
| lane.color | 78 | 3 | 100,0% | 1,000 | [1,000; 1,000] | tin dùng (≥ 0,800) |
| traffic_sign.group | 45 | 3 | 100,0% | — | — | không xác định (thiếu dữ liệu hoặc mọi người cùng một giá trị) |

α có thể thấp dù % thô cao khi một giá trị áp đảo (vd. phần lớn đèn đỏ).
CI bootstrap lấy mẫu lại theo track-frame trong clip này. Các frame liền nhau có thể phụ thuộc nhau.

## Flicker (thuộc tính đổi giữa frame liền kề mà không phải đổi thật)

| Annotator | Flicker | Track-frame | Track có flicker |
|---|---|---|---|
| lam | 0 | 232 | — |
| tuananh | 0 | 263 | — |
| hung | 0 | 144 | — |

Đổi thật được ước lượng bằng cách bỏ đoạn ngắn hơn `--min-run` frame; nếu có file `--real-changes`, dùng file đó.
