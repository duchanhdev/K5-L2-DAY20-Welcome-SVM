# Nội dung CR gửi Coach · Nhóm WELCOME

Dán từng khối vào form Coach. Gửi xong đổi `status` trong `submission/cr_form.csv`.

## CR-01 · R-LANE-01 · trạng thái: chờ duyệt – đã gửi form lớp

- **Bằng chứng:** clip_086 f0 (EC-07): điểm đầu R1 lam (809,636), hung (804,633), tuananh (890,719); điểm xa R1 (trung vị đỉnh) hung y=526, lam y=567–634, tuananh y=637; điểm xa L1 y=489–497 ở cả 3 bản; lane lệch TB tuananh↔hung 7,1 px, ≤ 5 px chỉ 26%; F1 lane 0,57 / 0,68 / 0,73
- **Quy tắc hiện tại:** lane, road_curb: vẽ từ đáy ảnh lên xa, đi một chiều, 3–6 điểm
- **Vấn đề:** "Từ đáy ảnh" và "chỗ vạch còn phân biệt rõ" bị hiểu khác nhau: điểm đầu kéo xuống mép ảnh hay ở vết sơn gần nhất; điểm cuối R1 lệch tới 111 px; số điểm 2–6 khác nhau
- **Câu chữ đề nghị:** Khi vẽ lane/road_curb, thì điểm đầu đặt tại vết sơn (hoặc mép vỉa) gần camera nhất còn thấy, không kéo tới mép ảnh nếu ở đó không có sơn; điểm cuối tại vết sơn xa nhất còn thấy nhưng không vượt lên trên y = 520 (ở clip_086); 4–6 điểm. Đạt: lệch ≤ 5 px so với tâm vạch, điểm cuối giữa các bản lệch ≤ 20 px
- **Tác động:** Tăng phần trùng chiều dọc giữa các bản → tăng F1 lane và tỉ lệ ≤ 5 px ở v1

## CR-02 · R-SIGN-02 · trạng thái: chờ duyệt – đã gửi form lớp

- **Bằng chứng:** clip_086 f25, f40 (EC-08, EC-09): traffic_sign F1 lam↔tuananh 0,17 (13 TP / 79 FP / 50 FN), tuananh↔hung 0,34; lam gán bảng tên trường, tuananh gán 3 biển xanh nhỏ, hung chỉ 1 biển
- **Quy tắc hiện tại:** Là traffic_sign: biển QCVN 41 nhìn mặt trước; không gán biển quảng cáo, bảng hiệu cửa hàng, mặt sau biển, biển tên đường, biển số nhà
- **Vấn đề:** Không nói rõ bảng tên trường/cơ quan và biển nhỏ không đọc được ký hiệu
- **Câu chữ đề nghị:** Khi gặp bảng có chữ hoặc biển nhỏ, thì chỉ gán traffic_sign nếu nhận ra được ký hiệu biển QCVN 41 (hình dạng + màu của nhóm P/R/W/I/S); bảng tên trường, cơ quan, tổ dân phố không gán; biển không nhận ra ký hiệu thì không gán. Đạt: mọi hộp traffic_sign có group khác other
- **Tác động:** Giảm FP traffic_sign → tăng F1 traffic_sign giữa 3 bản

## CR-03 · R-TRK-03 · trạng thái: chờ duyệt – đã gửi form lớp

- **Bằng chứng:** clip_086 f18–26 (EC-10): lam tách biển cấm thành #3 f0–17 + #12 f27–49, hung giữ #1 f0–49 (8 frame occluded); ID switch lam↔tuananh 5, lam↔hung 3, tuananh↔hung 0
- **Quy tắc hiện tại:** Khi phần tử bị che > 5 frame thì đặt outside, kết thúc track; quay lại → track mới (R-TRK-04)
- **Vấn đề:** Vật đứng yên (biển, vạch, vỉa) bị xe che lâu rồi hiện lại đúng chỗ: người kết thúc, người giữ track → ID switch
- **Câu chữ đề nghị:** Khi phần tử đứng yên (traffic_sign, traffic_light, lane, road_curb, crosswalk) bị che rồi hiện lại đúng vị trí dự kiến trong cùng clip, thì giữ một track ID và bật occluded suốt đoạn bị che, không giới hạn số frame; chỉ kết thúc track khi phần tử ra khỏi khung hình. Đạt: 0 ID switch do che
- **Tác động:** Giảm ID switch ở v1; đồng thời bỏ ngưỡng 5 frame của R-TRK-02/03 cho vật đứng yên

## CR-04 · R-AMB-01 · trạng thái: chờ duyệt – đã gửi form lớp

- **Bằng chứng:** clip_086 (EC-12): hung không gán road_curb; road_curb F1 lam↔hung 0,00 (FN 73), tuananh↔hung 0,00 (FN 75), lam↔tuananh 0,88
- **Quy tắc hiện tại:** Mục 1 chỉ ghi road_curb cho clip_024, clip_126, clip_011, clip_157, clip_354; không ghi clip_086
- **Vấn đề:** Bảng "vì sao chọn" bị hiểu là danh sách clip được gán lớp đó
- **Câu chữ đề nghị:** Thêm R-AMB-01: Khi gán bất kỳ clip nào (overlap, riêng), thì phải gán đủ cả 5 lớp nếu phần tử xuất hiện và đạt ngưỡng; cột "vì sao chọn" chỉ là lý do chọn lớp, không giới hạn clip. Đạt: mỗi bản XML có đủ các lớp đang xuất hiện trong clip
- **Tác động:** Hết FN road_curb hàng loạt → F1 road_curb với hung từ 0,00 lên

## CR-05 · R-LANE-02 · trạng thái: đã duyệt

- **Bằng chứng:** clip_086 f6–17, f40–49 (EC-13, EC-06): chỉ lam gán L2/R2 (#5 L2 f6–11, #6 L2 f10–13, #8 R2 f12–17, mỗi track 4–6 frame), tuananh và hung chỉ gán L1, R1; lane FP lam↔tuananh 31, lam↔hung 25; f40–49 xe máy che gần hết vạch
- **Quy tắc hiện tại:** position: L1/R1 = vạch sát làn xe mình; L2/R2 = vạch kế tiếp; xa hơn = other
- **Vấn đề:** Không nói khi nào phải gán L2/R2; khi xe dày, vạch L2/R2 chỉ lộ vài frame nên người gán, người bỏ
- **Câu chữ đề nghị:** Khi gán lane, thì bắt buộc gán L1 và R1; chỉ gán L2/R2 khi vạch đó thấy liên tục ≥ 10 frame và dài ≥ 100 px trên ảnh; vạch bị xe che gần hết (không còn đoạn sơn nào thấy) thì giữ track L1/R1, bật occluded, không mở track mới. Đạt: 0 track L2/R2 < 10 frame
- **Tác động:** Giảm FP lane do track L2/R2 ngắn; xử lý EC-06

## CR-06 · R-LANE-02 · trạng thái: nháp – chưa gửi

- **Bằng chứng:** clip_157 f5–49 (EC-14): tuananh L1 #7, chân vạch x=277 → 688, qua giữa ảnh (x=640) ở f44; f44–49 vạch đã ở bên phải xe nhưng vẫn ghi L1
- **Quy tắc hiện tại:** position: L1/R1 = vạch trái/phải sát làn xe mình; position là thuộc tính không đổi trong track (Road v2.0)
- **Vấn đề:** Khi xe đổi làn, vạch đổi phía nhưng position không sửa được giữa track; v0 để ngỏ (mục Ca chưa rõ) nên người giữ track, người cắt track → ID switch hoặc sai position
- **Câu chữ đề nghị:** Khi xe đổi làn làm một vạch đi qua giữa ảnh, thì giữ một track ID cho vạch đó (theo R-TRK-01) và ghi position theo vị trí ở frame đầu tiên của track; không cắt track chỉ để đổi position. Đạt: 0 ID switch do đổi làn
- **Tác động:** Thống nhất cách xử lý đổi làn, tránh ID switch; position không nằm trong danh sách đo kappa nên không ảnh hưởng số đo thuộc tính
