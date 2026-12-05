# So với team-gold và quyết định

Team-gold: `WELCOME_clip_086_team-gold.xml`

| Annotator | F1 (micro) | Điểm F1 /15 | ID switch | IDsw/100 track-frame |
|---|---|---|---|---|
| WELCOME_clip_086_hung | 0,97 | 15,0 | 0 | 0,00 |
| WELCOME_clip_086_lam | 0,92 | 15,0 | 0 | 0,00 |
| WELCOME_clip_086_tuananh | 0,86 | 15,0 | 0 | 0,00 |

F1 theo lớp:

| Annotator | Lớp | TP | FP | FN | F1 |
|---|---|---|---|---|---|
| WELCOME_clip_086_hung | lane | 93 | 1 | 7 | 0,96 |
| WELCOME_clip_086_hung | road_curb | 100 | 0 | 0 | 1,00 |
| WELCOME_clip_086_hung | traffic_sign | 47 | 3 | 3 | 0,94 |
| WELCOME_clip_086_lam | lane | 84 | 1 | 16 | 0,91 |
| WELCOME_clip_086_lam | road_curb | 79 | 0 | 21 | 0,88 |
| WELCOME_clip_086_lam | traffic_sign | 50 | 0 | 0 | 1,00 |
| WELCOME_clip_086_tuananh | lane | 77 | 19 | 23 | 0,79 |
| WELCOME_clip_086_tuananh | road_curb | 79 | 2 | 21 | 0,87 |
| WELCOME_clip_086_tuananh | traffic_sign | 49 | 1 | 1 | 0,98 |

Kappa thuộc tính trên cặp khớp với gold (n = số cặp):

| Annotator | Thuộc tính | n | kappa |
|---|---|---|---|
| WELCOME_clip_086_hung | lane.style | 93 | 1,00 |
| WELCOME_clip_086_hung | lane.color | 93 | 1,00 |
| WELCOME_clip_086_hung | traffic_sign.group | 47 | — |
| WELCOME_clip_086_lam | lane.style | 84 | 1,00 |
| WELCOME_clip_086_lam | lane.color | 84 | 1,00 |
| WELCOME_clip_086_lam | traffic_sign.group | 50 | — |
| WELCOME_clip_086_tuananh | lane.style | 77 | 1,00 |
| WELCOME_clip_086_tuananh | lane.color | 77 | 1,00 |
| WELCOME_clip_086_tuananh | traffic_sign.group | 49 | — |

## Phiếu QC 2

Mẫu kiểm: 60 nhãn (≥ 60) · lỗi nặng: 0 · lỗi chính: 1 (1,7%) · lỗi nhẹ: 8 · ca mơ hồ chờ duyệt: 0

**Quyết định: ✓ Release** — lý do: 0 lỗi nặng, lỗi chính 1,7% ≤ 5%, không còn ca mơ hồ chờ.

| Clip | Nhãn đã kiểm | Nhãn trong XML | Trạng thái mẫu |
|---|---:|---:|---|
| clip_086 | 12 | 250 | Đã lấy mẫu |
| clip_011 | 8 | 297 | Đã lấy mẫu |
| clip_024 | 8 | 176 | Đã lấy mẫu |
| clip_126 | 8 | 77 | Đã lấy mẫu |
| clip_157 | 8 | 315 | Đã lấy mẫu |
| clip_233 | 8 | 231 | Đã lấy mẫu |
| clip_354 | 8 | 300 | Đã lấy mẫu |

Chép số liệu vào memo 5 dòng (templates/decision.md). Rủi ro còn lại lấy từ thẻ metadata clip.

## Tệp đầu vào (SHA-256)

- `WELCOME_clip_011_lam.xml` · `a1163ba09bbe6fa3dbd3f97aa9d3a16f01f14b686aa560d26d7b38c84d6af2de`
- `WELCOME_clip_024_hung.xml` · `8974b5d4366a9af161578a4709a547fbe26edfe97f78fc8319cba4ea16ffd659`
- `WELCOME_clip_086_hung.xml` · `2b18fa24badae1b847ef5d655db2502bc7a682a1bb032922fd57d493f27a00e7`
- `WELCOME_clip_086_lam.xml` · `96476b1156bc0329d917b207e998e51957c4629418dc18ae9a242e8f6b287fdd`
- `WELCOME_clip_086_team-gold.xml` · `ec02961f54b45f0da4edd1f3fff0c97fdc44b9f1663eddb04752173f321b0d04`
- `WELCOME_clip_086_tuananh.xml` · `72129d2f7fa7a7f05f6791d059bdcb92ed4afc1aaeb553be58946e1443fe3b0a`
- `WELCOME_clip_126_hung.xml` · `d4f0aba7b48a2eacc8493b076211716d12bbd7076e2d915d929ac2ad182814a2`
- `WELCOME_clip_157_tuananh.xml` · `4365df3d30d231de8bdfad0092e7a885a0126e9937942974b565fe1985674c25`
- `WELCOME_clip_233_lam.xml` · `65121beb94b1041f6f439d0cd4b152acb20237d44f0945910dd63e955ae68a32`
- `WELCOME_clip_354_tuananh.xml` · `a8f3db13295c19a4b360c9c2e9b8d6f3095b98df952050b68bfb3cabe53efa28`
- `qc2_sheet.csv` · `8574f55338901b6dc746e8ec8a6bf1ee35bd759e1ae57b0a520c4b87e97e7f0f`
