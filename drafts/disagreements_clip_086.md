# Điểm bất đồng · clip_086 · 3 bản: hung, lam, tuananh

Nguyên tắc: cùng lớp, cùng frame. Polyline lệch > 20 px hoặc box/polygon IoU < 0,5 là 'khác hẳn' (xem lại); lệch 5–20 px là 'chênh lệch'; thuộc tính khác nhau là 'sai quy tắc'.

## A. Vật thể chỉ 1 người gán (thiếu) — sắp xếp theo số frame giảm dần

| Lớp | Track | Số frame | Frame đầu |
|---|---|---|---|
| lane | tuananh #2 | 21 | f4 |
| lane | hung #0 | 12 | f29 |
| road_curb | hung #4 | 10 | f0 |
| road_curb | hung #3 | 9 | f41 |
| lane | lam #0 | 6 | f22 |
| traffic_sign | tuananh #0 | 4 | f0 |
| traffic_sign | hung #1 | 4 | f19 |
| road_curb | tuananh #3 | 4 | f21 |
| lane | hung #2 | 3 | f5 |
| lane | lam #1 | 1 | f3 |
| road_curb | tuananh #4 | 1 | f16 |
| road_curb | lam #4 | 1 | f41 |

## B. Cặp track hình học lệch nhau

| Lớp | Cặp A | Cặp B | Số frame | Lệch TB | Lệch lớn nhất | Frame ví dụ |
|---|---|---|---|---|---|---|
| lane | lam#1 | tuananh#1 | 52 | 3.3 | 8.6 | f0, f1, f2, f4, f5, f5 |
| traffic_sign | lam#3 | tuananh#0 | 50 | 0.2 | 0.5 | f2, f3, f5, f6, f7, f8 |
| traffic_sign | hung#1 | lam#3 | 50 | 0.2 | 0.5 | f0, f0, f1, f1, f2, f3 |
| lane | hung#2 | tuananh#1 | 48 | 6.8 | 10.7 | f0, f1, f2, f3, f3, f4 |
| lane | hung#2 | lam#1 | 46 | 4.5 | 10.5 | f0, f1, f2, f4, f8, f9 |
| traffic_sign | hung#1 | tuananh#0 | 42 | 0.2 | 0.5 | f2, f3, f5, f6, f7, f8 |
| road_curb | hung#3 | lam#2 | 42 | 7.2 | 18.6 | f0, f1, f2, f3, f4, f5 |
| road_curb | hung#4 | lam#4 | 41 | 1.9 | 4.6 | f12, f13, f14, f15, f16, f17 |
| road_curb | lam#2 | tuananh#4 | 40 | 4.7 | 16.1 | f0, f1, f2, f3, f4, f5 |
| road_curb | hung#3 | tuananh#4 | 40 | 8.1 | 16.1 | f0, f1, f2, f3, f4, f5 |
| road_curb | hung#4 | tuananh#3 | 39 | 3.9 | 19.8 | f10, f10, f11, f11, f12, f13 |
| lane | hung#0 | lam#0 | 36 | 7.1 | 16.7 | f0, f1, f2, f3, f4, f4 |
| road_curb | lam#4 | tuananh#3 | 33 | 3.9 | 19.0 | f12, f13, f14, f15, f16, f17 |
| lane | hung#0 | tuananh#2 | 28 | 7.9 | 14.1 | f0, f1, f2, f3, f9, f10 |
| lane | lam#0 | tuananh#2 | 22 | 8.1 | 17.8 | f0, f1, f2, f3, f9, f10 |

## C. Thuộc tính khác nhau

| Lớp | Cặp A | Cặp B | Thuộc tính | Giá trị A | Giá trị B | Số frame | Frame ví dụ |
|---|---|---|---|---|---|---|---|

## Tổng hợp

- Vật thể chỉ 1 người gán: 12 cặp track
- Cặp track lệch hình học: 15 cặp
- Cặp track lệch thuộc tính: 0 cặp

