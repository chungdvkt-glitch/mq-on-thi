# Đối chiếu NotebookLM lần 4 (14/12/2026): ghi chú n13–n24, thẻ nhớ kế toán c1–c52; đối chiếu lại các mục
# "KHÔNG CÓ NGUỒN" sau khi nạp TT 48/2019, Luật Công đoàn 2024 (notebook kế toán), TT 109/2026, TT 90/2026
# (notebook QLT, HKD). Dùng S() của sua_doi_chieu_1.py và NT() của sua_doi_chieu_3.py.

# ---------- Kế toán: ghi chú, thẻ nhớ ----------
SN(K, "notes", "n13", "Lợi nhuận thuần từ HĐKD = LN gộp + DT tài chính", "Lợi nhuận thuần từ HĐKD = LN gộp + Lãi/lỗ bán, thanh lý BĐS đầu tư + DT tài chính")
NT(K, "notes", "n13", ref="Mẫu số B 02 - DN, Phụ lục IV và mục 3.12 Phần C TT 99/2025/TT-BTC")
NT(K, "cards", "c24", back="LN gộp + Lãi/lỗ bán, thanh lý BĐS đầu tư + DT tài chính − CP tài chính − CP bán hàng − CP quản lý DN.",
   ref="Mẫu số B 02 - DN, Phụ lục IV TT 99/2025/TT-BTC")
SN(K, "notes", "n15", "• Sổ trên máy vi tính: sửa trực tiếp trước khi khóa sổ; sau khi in, khóa sổ thì dùng ghi số âm hoặc ghi điều chỉnh.",
   "• Sổ kế toán ghi bằng phương tiện điện tử: sửa theo phương pháp ghi điều chỉnh (hoặc ghi số âm), không sửa trực tiếp làm mất dấu vết.")
NT(K, "notes", "n15", ref="Điểm c khoản 1, khoản 4 Điều 27 Luật Kế toán (VBHN 41/VBHN-VPQH); điểm b khoản 1 Điều 28 TT 99/2025/TT-BTC")
SN(K, "notes", "n16", "của người đại diện theo pháp luật, giám đốc, kế toán trưởng, người phụ trách mua sắm tài sản;",
   "của người đại diện theo pháp luật, người đứng đầu, giám đốc, tổng giám đốc, cấp phó phụ trách tài chính – kế toán, kế toán trưởng;")
NT(K, "notes", "n16", ref="Khoản 3, 4 Điều 52 Luật Kế toán (VBHN 41/VBHN-VPQH); khoản 2, 3 Điều 19 NĐ 174/2016/NĐ-CP")
SN(K, "notes", "n20", "• Đánh giá lại khoản mục tiền tệ gốc ngoại tệ cuối kỳ: qua TK 413 rồi kết chuyển sang 515 hoặc 635.",
   "• Đánh giá lại khoản mục tiền tệ gốc ngoại tệ cuối kỳ: ghi thẳng TK 515 (lãi) hoặc TK 635 (lỗ); TK 413 chỉ dùng cho trường hợp đặc thù (DN nhà nước).")
NT(K, "notes", "n20", ref="VAS 10; VAS 16; TK 413 Phụ lục II TT 99/2025/TT-BTC")
NT(K, "cards", "c25", back="Chậm nhất 90 ngày kể từ ngày kết thúc kỳ kế toán năm (TT 99/2025 bỏ mốc 30 ngày riêng cho DN tư nhân, công ty hợp danh).",
   ref="Điều 25 TT 99/2025/TT-BTC")

# ---------- Kế toán: mục "không có nguồn" đã xác minh sau khi nạp TT 48/2019, Luật Công đoàn 2024 ----------
_tt48 = "Điểm a khoản 2 Điều 6 TT 48/2019/TT-BTC (sđ TT 24/2022/TT-BTC)"
for _c in ("nghiepvu-q18", "nghiepvu-d5-6", "nghiepvu-d5-7"):
    if _c in _IDX: S(_c, ref=_tt48)
NT(K, "cards", "c19", ref=_tt48)
NT(K, "notes", "n11", ref=_tt48 + "; TK 229 Phụ lục II TT 99/2025/TT-BTC")
_bh = "Điều 32, 33, 34 Luật BHXH 41/2024/QH15; điểm b khoản 1 Điều 29 Luật Công đoàn 50/2024/QH15"
for _c in ("nghiepvu-q20", "nghiepvu-d5-11"):
    if _c in _IDX: S(_c, ref=_bh)
NT(K, "notes", "n10", ref=_bh + "; TK 338 Phụ lục II TT 99/2025/TT-BTC")

# ---------- Thuế: TT 109/2026 (đánh giá năng lực thay chứng chỉ), TT 90/2026 ----------
SN(T, "notes", "n5", "• Doanh nghiệp có tối thiểu 02 người có chứng chỉ hành nghề dịch vụ làm thủ tục về thuế, làm việc toàn thời gian.",
   "• Doanh nghiệp có tối thiểu 02 người làm việc toàn thời gian đáp ứng tiêu chuẩn chuyên môn về thuế (đạt đánh giá năng lực nghiệp vụ và cập nhật kiến thức theo TT 109/2026, hoặc có chứng chỉ hành nghề cấp trước đây được chuyển tiếp).")
NT(T, "notes", "n5", ref="Khoản 5 Điều 40, Điều 51 Luật Quản lý thuế 108/2025/QH15; Điều 64 NĐ 252/2026/NĐ-CP; Điều 8, 16, 17 TT 109/2026/TT-BTC")
S("qlt-q6",
  q="Đại lý thuế (doanh nghiệp kinh doanh dịch vụ làm thủ tục về thuế) phải có tối thiểu bao nhiêu người làm việc toàn thời gian đáp ứng tiêu chuẩn chuyên môn về thuế?",
  explain="Tối thiểu 02 người làm việc toàn thời gian đáp ứng tiêu chuẩn chuyên môn: đạt đánh giá năng lực nghiệp vụ chuyên môn về thuế và cập nhật kiến thức theo TT 109/2026 (chứng chỉ hành nghề cấp trước đây được chuyển tiếp).",
  ref="Khoản 5 Điều 40 Luật Quản lý thuế 108/2025/QH15; Điều 64 NĐ 252/2026/NĐ-CP; Điều 8, 16, 17 TT 109/2026/TT-BTC")
NT(T, "cards", "c49", ref="Khoản 1 Điều 11 Luật Quản lý thuế 108/2025/QH15; khoản 4 Điều 24, khoản 2 Điều 37 TT 90/2026/TT-BTC")
