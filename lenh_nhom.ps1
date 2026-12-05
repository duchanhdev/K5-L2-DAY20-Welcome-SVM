# Lệnh Day 20 cho nhóm Welcome (PowerShell). Chạy từng khối, không chạy cả file một lần.
# Cần UTF-8 để tiếng Việt không lỗi trên Windows:
$env:PYTHONUTF8 = '1'

$team  = 'WELCOME'      # mã nhóm
$ov    = 'clip_086'     # overlap clip (suy ra từ mã phiên D20-AI20k)
$v0    = 'submission/cvat_export/v0'
$v1    = 'submission/cvat_export/v1'

# 1) Đầu buổi: phân clip (cần data/clips/ có đủ clip trong data/pool.txt)
py -m svmlab.session assign --team $team --code 'D20-AI20k' --pool data/pool.txt --clips-dir data/clips --out submission/session.md

# 2) Task 2: đo pre-label (sửa tên file, ID track đã review lấy từ XML gốc)
py -m svmlab.prelabel_acceptance --prelabel submission/prelabel/${team}_clip_354_model.xml --corrected submission/prelabel/${team}_clip_354_review.xml --model 'Nguồn Coach cấp' --reviewed-ids '0,1,2' --out submission/prelabel_report.md

# 3) Task 3: kiểm track từng bản v1 trước khi ghi lỗi vào phiếu QC
py -m svmlab.check_tracks "$v1/${team}_${ov}_lam.xml"

# 4) Task 4: IAA v0 (3 annotator)
py -m svmlab.iaa_video "$v0/${team}_${ov}_lam.xml" "$v0/${team}_${ov}_tuananh.xml" "$v0/${team}_${ov}_hung.xml" --out iaa_v0.md

# 5) Nộp: IAA hai vòng
py -m svmlab.iaa_video "$v0/${team}_${ov}_lam.xml" "$v0/${team}_${ov}_tuananh.xml" "$v0/${team}_${ov}_hung.xml" --v1 "$v1/${team}_${ov}_lam.xml" "$v1/${team}_${ov}_tuananh.xml" "$v1/${team}_${ov}_hung.xml" --out submission/iaa_report.md

# 6) Nộp: so team-gold + quyết định
py -m svmlab.gold_compare --gold "$v1/${team}_${ov}_team-gold.xml" "$v1/${team}_${ov}_lam.xml" "$v1/${team}_${ov}_tuananh.xml" "$v1/${team}_${ov}_hung.xml" --qc submission/qc2_sheet.csv --qc-exports $v1 --team $team --session-report submission/session.md --out submission/gold_report.md

# 7) Làm sạch metadata CVAT rồi kiểm hồ sơ
py -m svmlab.cvat_video scrub submission
py -m svmlab.session verify --team $team --code 'D20-AI20k' --pool data/pool.txt --submission submission
