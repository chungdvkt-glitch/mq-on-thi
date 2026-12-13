# Đối chiếu NotebookLM lần 2 (13/12/2026): phần GIẢI THÍCH và CĂN CỨ của 34 câu "Cần duyệt lại".
# Anh Chung chốt "đồng ý hết" theo bảng kê https://claude.ai/artifact/QFtP5gFL7zvJWtkySVsVoU
# Dùng hàm S() định nghĩa trong sua_doi_chieu_1.py (exec cùng namespace, chạy sau).

# ---------- Sửa đề / đáp án + giải thích ----------
S("tndn-d2d-32",
  q="Lỗ chênh lệch tỷ giá do đánh giá lại cuối năm số dư tiền mặt, tiền gửi, tiền đang chuyển và các khoản nợ phải thu có gốc ngoại tệ:",
  explain="Lỗ chênh lệch tỷ giá do đánh giá lại cuối năm số dư tiền mặt, tiền gửi, tiền đang chuyển và nợ phải thu có gốc ngoại tệ không được tính vào chi phí được trừ; lãi tương ứng không tính vào thu nhập chịu thuế. Riêng chênh lệch tỷ giá do đánh giá lại các khoản nợ phải trả có gốc ngoại tệ thì được tính vào thu nhập/chi phí.",
  ref="Điểm h3 khoản 3 Điều 3 và khoản 16 Điều 10 NĐ 320/2025/NĐ-CP")
S("bctc-d3b-3",
  q="Theo Thông tư 99/2025/TT-BTC, việc lập báo cáo tài chính giữa niên độ (quý, bán niên) của doanh nghiệp:",
  options=["Bắt buộc với mọi doanh nghiệp, dạng đầy đủ",
           "Thực hiện theo pháp luật có liên quan hoặc yêu cầu quản lý; nếu pháp luật đó không quy định cụ thể loại BCTC giữa niên độ thì DN được chọn dạng đầy đủ hoặc tóm lược",
           "Chỉ được lập dạng tóm lược",
           "Không được lập"],
  answer="B",
  explain="TT 99/2025 không tự quy định đối tượng bắt buộc lập BCTC giữa niên độ: DN lập BCTC giữa niên độ (quý, bán niên) theo pháp luật có liên quan (như DN nhà nước, DN niêm yết) hoặc theo yêu cầu quản lý. Nếu pháp luật đó không quy định cụ thể loại BCTC giữa niên độ thì DN được lựa chọn dạng đầy đủ hoặc tóm lược.",
  ref="Khoản 2 Điều 15, khoản 1 Điều 16 TT 99/2025/TT-BTC")

# ---------- Sửa giải thích + căn cứ ----------
S("gtgt-d1g-3",
  explain="Sản phẩm trồng trọt chưa chế biến ở khâu kinh doanh thương mại: bán cho DN, HTX thì không phải kê khai, tính nộp thuế; bán cho đối tượng khác thì DN, HTX nộp thuế theo phương pháp khấu trừ áp dụng thuế suất 5%, nộp theo phương pháp trực tiếp thì tính 1% trên doanh thu.",
  ref="Điểm d khoản 2 Điều 9 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); điểm b, c khoản 1b Điều 4 và khoản 3 Điều 19 NĐ hướng dẫn (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-26",
  explain="Chứng từ thanh toán không dùng tiền mặt phải từ tài khoản của người mua (doanh nghiệp). Trường hợp DN ủy quyền cho cá nhân là người lao động thanh toán thì phải thực hiện theo quy chế tài chính/quy chế nội bộ và DN thanh toán lại cho cá nhân bằng hình thức không dùng tiền mặt. Không có ủy quyền, không có quy chế thì không đủ điều kiện khấu trừ.",
  ref="Điểm b khoản 2 Điều 14 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); Điều 26 (điểm i khoản 2) NĐ hướng dẫn (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-27",
  explain="Thuế GTGT đầu vào của hàng hóa, dịch vụ chịu thuế bị tổn thất không được bồi thường được khấu trừ, với điều kiện có đầy đủ hồ sơ, tài liệu chứng minh tổn thất.",
  ref="Điểm a khoản 1 Điều 14 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); khoản 1 Điều 23 NĐ hướng dẫn (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-33",
  explain="NNT mới bắt đầu hoạt động được lựa chọn khai theo quý; sau đó căn cứ doanh thu năm trước liền kề để xác định khai tháng hay quý. Nếu doanh thu năm mới bắt đầu hoạt động trên 50 tỷ đồng (kể cả chưa đủ 12 tháng) thì khai theo tháng từ năm dương lịch liền kề tiếp theo.",
  ref="Điểm b.1.2 khoản 1 Điều 19 TT 89/2026/TT-BTC")
S("tncn-d2p-24",
  explain="Cá nhân chỉ có một nguồn thu nhập vãng lai, ước tính tổng thu nhập sau giảm trừ chưa đến mức phải nộp thuế thì làm cam kết theo mẫu ban hành kèm văn bản hướng dẫn quản lý thuế để tổ chức trả thu nhập tạm thời chưa khấu trừ; nếu đã bị khấu trừ thì trực tiếp quyết toán để được hoàn.",
  ref="Khoản 2 Điều 50 và điểm b khoản 2 Điều 68 NĐ 253/2026/NĐ-CP")
S("hkd-d2k-2",
  explain="Hộ, cá nhân kinh doanh có doanh thu năm từ 01 tỷ đồng trở xuống không phải nộp thuế GTGT, TNCN nhưng vẫn phải thực hiện khai, thông báo doanh thu theo quy định.",
  ref="Khoản 1 Điều 3, khoản 1 Điều 4, điểm a khoản 1 Điều 8 NĐ 68/2026/NĐ-CP (sđ khoản 1 Điều 1 NĐ 141/2026/NĐ-CP); điểm a khoản 1 Điều 4 TT 18/2026/TT-BTC")

# ---------- Chỉ sửa căn cứ ----------
S("hkd-q59", ref="Khoản 3 Điều 13, khoản 4 và 5 Điều 17 NĐ 68/2026/NĐ-CP")
S("hkd-d2k-1", ref="Khoản 3 Điều 13, khoản 4 và 5 Điều 17 NĐ 68/2026/NĐ-CP")
S("gtgt-d1g-32", ref="Điểm a, điểm b.1.1 khoản 1 Điều 19 TT 89/2026/TT-BTC")
S("hoadon-d1h-6", ref="Điểm d khoản 1 Điều 10 và Phụ lục NĐ 254/2026/NĐ-CP")
S("hoadon-d1h-20", ref="Điểm c khoản 4 Điều 9 NĐ 254/2026/NĐ-CP")
S("nguyentac-d3v-34", ref="VAS 11 – Hợp nhất kinh doanh, đoạn 53")

# ---------- Đúng: ghi rõ điều khoản, gỡ cờ ----------
for _c, _r in (
    ("hoadon-d1h-11", "Điểm a, b khoản 1 Điều 6 NĐ 254/2026/NĐ-CP; khoản 2 Điều 11 TT 91/2026/TT-BTC"),
    ("hoadon-d1h-18", "Khoản 3 Điều 8 NĐ 254/2026/NĐ-CP; mục 1 Phụ lục I TT 91/2026/TT-BTC"),
    ("qlt-d1q-4", "Điểm o khoản 1 Điều 37 Luật QLT 108/2025/QH15; điểm c khoản 3 Điều 26 NĐ 252/2026/NĐ-CP"),
    ("qlt-d1q-7", "Khoản 2 Điều 20 Luật QLT 108/2025/QH15; khoản 5 Điều 34 NĐ 252/2026/NĐ-CP"),
    ("qlt-d1q-11", "Điểm e.1 khoản 3 Điều 6 NĐ 252/2026/NĐ-CP (hướng dẫn Điều 10 Luật QLT 108/2025/QH15)"),
    ("qlt-d1q-15", "Điểm c.1 khoản 1 Điều 7 và khoản 4 Điều 11 NĐ 252/2026/NĐ-CP"),
    ("tndn-d2d-13", "Khoản 1 Điều 10, điểm a khoản 3 Điều 18 Luật Thuế TNDN 67/2025/QH15; khoản 4, 5 Điều 16 NĐ 320/2025/NĐ-CP"),
    ("tndn-d2d-24", "Khoản 1, 4 Điều 14 Luật Thuế TNDN 67/2025/QH15; khoản 1, 4 Điều 20 NĐ 320/2025/NĐ-CP"),
    ("tndn-d2d-27", "Điểm a, b khoản 3 Điều 24 NĐ 252/2026/NĐ-CP"),
    ("tndn-d2d-29", "Điểm b9 khoản 1 Điều 9 Luật Thuế TNDN 67/2025/QH15; điểm i1, i2 khoản 2 Điều 9 NĐ 320/2025/NĐ-CP; điểm a, b khoản 9 Điều 3 TT 20/2026/TT-BTC"),
    ("tndn-d2d-31", "Điểm h khoản 2 Điều 9 Luật Thuế TNDN 67/2025/QH15; điểm d khoản 8 Điều 10 NĐ 320/2025/NĐ-CP"),
    ("tndn-d2d-33", "Khoản 3, 4 Điều 7 Luật Thuế TNDN 67/2025/QH15; khoản 3, 4 Điều 6 NĐ 320/2025/NĐ-CP"),
    ("tncn-d2p-12", "Điểm a khoản 4 Điều 10 Luật Thuế TNCN (VBHN 112/VBHN-VPQH); điểm a khoản 2 Điều 47, điểm a, b khoản 2 Điều 48 NĐ 253/2026/NĐ-CP; khoản 1 Điều 4 TT 87/2026/TT-BTC"),
    ("tncn-d2p-14", "Điều 6 Luật Thuế TNCN (VBHN 112/VBHN-VPQH); điểm b khoản 1, khoản 2, 3 Điều 51 NĐ 253/2026/NĐ-CP"),
    ("hkd-d2k-5", "Điểm a2, b2 khoản 2 Điều 12 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); Điều 5 và mục 2 Phụ lục I TT 69/2025/TT-BTC"),
    ("hkd-d2k-6", "Điểm a2, b1 khoản 2 Điều 12 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); Điều 5 và mục 1 Phụ lục I TT 69/2025/TT-BTC"),
    ("khac-d4k-11", "Khoản 7 Điều 10 NQ 198/2025/QH15; Điều 6 NĐ 362/2025/NĐ-CP"),
    ("khac-d4k-14", "Khoản 9 Điều 16 Luật Thuế xuất khẩu, thuế nhập khẩu 107/2016/QH13"),
    ("khac-d4k-15", "Khoản 1, điểm e khoản 1 Điều 6 Luật Thuế TTĐB 66/2025/QH15 (VBHN 111/VBHN-VPQH); khoản 5 Điều 5 NĐ 360/2025/NĐ-CP"),
    ("luatkt-d3l-17", "Khoản 1 Điều 16 Luật Kế toán 88/2015/QH13 (VBHN 41/VBHN-VPQH); khoản 1, 2 Điều 5 NĐ 174/2016/NĐ-CP"),
):
    S(_c, ref=_r)
