# Đối chiếu NotebookLM lần 3 (13/12/2026): giải thích + căn cứ toàn bộ ngân hàng câu hỏi, ghi chú, thẻ nhớ.
# Anh Chung giao "đối chiếu hết toàn bộ ... làm một thể rồi đẩy lên GitHub"; sửa theo NotebookLM.
# Bảng kê: https://claude.ai/artifact/QFtP5gFL7zvJWtkySVsVoU (sheet "Đối chiếu lần 3").
# Dùng S() của sua_doi_chieu_1.py.

def NT(pack, kind, id_, **kw):
    for x in pack[kind]:
        if x["id"] == id_:
            x.update(kw); x.pop("review", None); return
    raise KeyError((kind, id_))

# ================= CÂU TRẮC NGHIỆM – THUẾ =================
S("tncn-q54", ref="Khoản 1 Điều 10, khoản 2 Điều 29 Luật Thuế TNCN 109/2025/QH15 (VBHN 112/VBHN-VPQH)")
S("tncn-d2p-1",
  explain="Tiền lương làm việc ban đêm, làm thêm giờ được trả theo quy định của Bộ luật Lao động được miễn thuế TNCN (khoản 8 Điều 4 Luật Thuế TNCN 2025); không còn cách tính riêng phần chênh lệch như quy định cũ.",
  ref="Khoản 8 Điều 4 Luật Thuế TNCN (VBHN 112/VBHN-VPQH); khoản 1, 3 Điều 26 NĐ 253/2026/NĐ-CP")
S("qlt-q7",
  explain="Thời hạn khai bổ sung là 05 năm kể từ ngày hết hạn nộp hồ sơ khai thuế của kỳ có sai sót, nhưng trước khi cơ quan thuế, cơ quan có thẩm quyền công bố quyết định thanh tra, kiểm tra.",
  ref="Khoản 5 Điều 12 Luật Quản lý thuế 108/2025/QH15")
S("qlt-d1q-12",
  options=["03 ngày làm việc", "06 ngày làm việc kể từ ngày cơ quan thuế thông báo tiếp nhận hồ sơ hoàn thuế", "15 ngày", "40 ngày"],
  explain="Hoàn trước, kiểm tra sau: chậm nhất 06 ngày làm việc kể từ ngày cơ quan thuế có thông báo tiếp nhận hồ sơ hoàn thuế.",
  ref="Điểm a khoản 2 Điều 31 NĐ 252/2026/NĐ-CP")
S("hoadon-d1h-1",
  options=["Bắt buộc có chữ ký số của người bán", "Không bắt buộc có chữ ký số, vẫn được dùng làm chứng từ kế toán", "Chỉ dùng cho hộ kinh doanh", "Phải in ra giấy mới có giá trị"],
  explain="HĐĐT khởi tạo từ máy tính tiền (có thể có mã, không có mã của cơ quan thuế hoặc là dữ liệu điện tử theo quy định) không bắt buộc chữ ký số và được dùng làm chứng từ kế toán.",
  ref="Khoản 3 Điều 3, khoản 9 Điều 8 NĐ 254/2026/NĐ-CP")
S("hoadon-d1h-9", ref="Điểm a, b khoản 1 Điều 10 và Phụ lục III TT 91/2026/TT-BTC")
S("tndn-d2d-5",
  explain="Bán trả góp, trả chậm: doanh thu tính theo giá bán trả tiền một lần, không gồm lãi; tiền lãi trả góp, trả chậm được tính vào thu nhập khác.",
  ref="Điểm b khoản 3 Điều 8, điểm g1 khoản 3 Điều 3 NĐ 320/2025/NĐ-CP (VBHN 19/VBHN-BTC)")
S("tndn-d2d-16",
  explain="Chi phí lãi vay của DN có giao dịch liên kết được trừ không quá 30% EBITDA (NĐ 255/2026 thay NĐ 132/2020).")
S("tndn-d2d-26", ref="Khoản 1, 2 Điều 24 NĐ 252/2026/NĐ-CP")
S("ntnn-q61", ref="Khoản 2 Điều 2 NĐ 320/2025/NĐ-CP (VBHN 19/VBHN-BTC); điểm a khoản 1 Điều 7 TT 20/2026/TT-BTC")
S("hkd-d2k-4", ref="Điểm a2, c khoản 2 Điều 12 Luật Thuế GTGT (VBHN 114/VBHN-VPQH)")

# ================= CÂU TRẮC NGHIỆM – KẾ TOÁN =================
S("nguyentac-q8",
  explain="Theo chế độ kế toán TT 99/2025, phương pháp nhập sau, xuất trước (LIFO) không còn được áp dụng (VAS 02 vẫn liệt kê nhưng chế độ kế toán không cho phép).",
  ref="Khoản 9 nguyên tắc kế toán hàng tồn kho, Phụ lục II TT 99/2025/TT-BTC")
S("luatkt-q27",
  q="Công ty cổ phần phải nộp báo cáo tài chính năm chậm nhất:",
  explain="Theo TT 99/2025/TT-BTC, doanh nghiệp nộp BCTC năm chậm nhất 90 ngày kể từ ngày kết thúc kỳ kế toán năm (bỏ mốc 30 ngày riêng cho DNTN, công ty hợp danh của chế độ cũ).",
  ref="Điều 25 TT 99/2025/TT-BTC; khoản 3 Điều 29 Luật Kế toán (VBHN 41/VBHN-VPQH)")
S("luatkt-d3l-2",
  options=["Tiếng Anh", "Tiếng Việt; trường hợp phải dùng tiếng nước ngoài trên báo cáo tài chính tại Việt Nam thì dùng đồng thời tiếng Việt và tiếng nước ngoài", "Tùy chọn", "Tiếng Việt không dấu"],
  explain="Chữ viết trong kế toán là tiếng Việt; khi phải dùng tiếng nước ngoài trên BCTC tại Việt Nam thì dùng đồng thời tiếng Việt và tiếng nước ngoài.",
  ref="Khoản 1 Điều 11 Luật Kế toán (VBHN 41/VBHN-VPQH)")
S("luatkt-d3l-3",
  explain="Chứng từ bằng tiếng nước ngoài phải dịch các nội dung chủ yếu (nội dung bắt buộc của chứng từ theo khoản 1 Điều 16 Luật Kế toán) sang tiếng Việt.",
  ref="Khoản 5 Điều 5 NĐ 174/2016/NĐ-CP; khoản 1 Điều 16 Luật Kế toán")
S("luatkt-d3l-6",
  options=["Không cần thủ tục gì", "Phải lập biên bản giao nhận ghi rõ lý do, loại, số lượng, kỳ kế toán của tài liệu, kèm bản sao chụp tài liệu có ký xác nhận", "Kế toán tự lập lại", "Báo cơ quan thuế"],
  explain="Khi tài liệu kế toán bị tạm giữ, tịch thu phải lập biên bản giao nhận ghi rõ lý do, loại, số lượng, kỳ kế toán, kèm bản sao chụp tài liệu có ký xác nhận.",
  ref="Khoản 2 Điều 41 Luật Kế toán (VBHN 41/VBHN-VPQH); khoản 2 Điều 7 NĐ 174/2016/NĐ-CP")
S("tt99-d3n-27",
  explain="Hàng bán bị trả lại: Nợ 521 (DN tự mở chi tiết nếu cần), Nợ 3331 / Có 131. TT 99/2025 không quy định tài khoản cấp 2 của TK 521.",
  ref="Danh mục hệ thống tài khoản và TK 521, Phụ lục II TT 99/2025/TT-BTC")
S("luatkt-d5-32",
  explain="Kỳ kế toán đầu tiên ngắn (không quá 03 kỳ kế toán tháng liên tiếp) được cộng vào kỳ kế toán năm tiếp theo, tổng không quá 15 tháng.",
  ref="Khoản 4 Điều 12 Luật Kế toán (sđ, bs bởi Luật 56/2024/QH15)")

# ================= GHI CHÚ, THẺ NHỚ – THUẾ =================
SN(T, "notes", "n13", "xăng dầu NK rồi bán vào khu phi thuế quan", "xăng, dầu mua tại nội địa bán cho cơ sở kinh doanh trong khu phi thuế quan")
SN(T, "notes", "n13", "theo nghị quyết của Quốc hội trong thời hạn áp dụng.", "theo NQ 204/2025/QH15 trong thời hạn áp dụng.")
NT(T, "notes", "n13", ref="Điểm d khoản 1 Điều 9 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); điểm i khoản 4 Điều 17 NĐ hướng dẫn (VBHN 18/VBHN-BTC); khoản 1 Điều 1 NQ 204/2025/QH15")
SN(T, "notes", "n22", "Chính sách miễn thuế với doanh nghiệp, hộ có tổng doanh thu năm từ 1 tỷ đồng trở xuống theo quy định.", "Doanh nghiệp, tổ chức có tổng doanh thu năm từ 01 tỷ đồng trở xuống được miễn thuế TNDN (không áp dụng cho hộ kinh doanh).")
NT(T, "notes", "n22", ref="Khoản 1 Điều 2, khoản 14a Điều 4 Luật Thuế TNDN (VBHN 113/VBHN-VPQH); khoản 15 Điều 4 NĐ 320/2025/NĐ-CP (VBHN 19, sđ NĐ 141/2026)")
SN(T, "notes", "n23", "(ngày đến và ngày đi tính là 01 ngày)", "(ngày đến tính 01 ngày, ngày đi tính 01 ngày; nhập cảnh và xuất cảnh trong cùng một ngày thì tính chung 01 ngày)")
NT(T, "notes", "n23", ref="Khoản 1 Điều 4 NĐ 253/2026/NĐ-CP; Luật Thuế TNCN 109/2025/QH15")
NT(T, "cards", "c43", back="Ngày đến tính 01 ngày, ngày đi tính 01 ngày; nhập cảnh và xuất cảnh trong cùng một ngày thì tính chung 01 ngày.", ref="Khoản 1 Điều 4 NĐ 253/2026/NĐ-CP")
NT(T, "notes", "n24", ref="Điều 9, khoản 1 Điều 10, khoản 2 Điều 29 Luật Thuế TNCN 109/2025/QH15 (VBHN 112/VBHN-VPQH)")
NT(T, "cards", "c44", ref="Khoản 1 Điều 10, khoản 2 Điều 29 Luật Thuế TNCN 109/2025/QH15 (VBHN 112/VBHN-VPQH)")
SN(T, "notes", "n1", "Riêng quy định khai thuế TMĐT và hóa đơn điện tử của hộ, cá nhân kinh doanh hiệu lực sớm từ 01/01/2026.", "Riêng Điều 13 (khai, tính, khấu trừ thuế của hộ, cá nhân kinh doanh) và Điều 26 (hóa đơn điện tử) có hiệu lực sớm từ 01/01/2026.")
NT(T, "notes", "n1", ref="Khoản 1, 2 Điều 52 Luật Quản lý thuế 108/2025/QH15; NĐ 252/2026/NĐ-CP")
NT(T, "cards", "c1", back="01/07/2026. Riêng Điều 13 (khai, tính, khấu trừ thuế của hộ, cá nhân kinh doanh) và Điều 26 (hóa đơn điện tử) áp dụng từ 01/01/2026.", ref="Khoản 1, 2 Điều 52 Luật Quản lý thuế 108/2025/QH15")
SN(T, "notes", "n8", "trước khi cơ quan thuế công bố quyết định thanh tra, kiểm tra tại trụ sở NNT.", "trước khi cơ quan thuế, cơ quan có thẩm quyền công bố quyết định thanh tra, kiểm tra.")
NT(T, "notes", "n8", ref="Khoản 5 Điều 12 Luật Quản lý thuế 108/2025/QH15")
NT(T, "cards", "c6", back="05 năm kể từ ngày hết hạn nộp hồ sơ khai thuế của kỳ có sai sót, trước khi cơ quan thuế, cơ quan có thẩm quyền công bố quyết định thanh tra, kiểm tra.", ref="Khoản 5 Điều 12 Luật Quản lý thuế 108/2025/QH15")
NT(T, "notes", "n9", ref="Điều 9 NĐ 254/2026/NĐ-CP")
NT(T, "notes", "n11", ref="Khoản 1, 5, 6 Điều 10 TT 91/2026/TT-BTC")
SN(T, "notes", "n12", "Máy móc cho mượn không thu tiền.", "Máy móc, thiết bị là TSCĐ cho mượn để phục vụ gia công hàng hóa, không thu tiền, không chuyển quyền sở hữu.")
NT(T, "notes", "n12", ref="Khoản 7 Điều 7 NĐ 254/2026/NĐ-CP")
NT(T, "cards", "c17", ref="Khoản 2 Điều 9 NĐ 254/2026/NĐ-CP")
NT(T, "cards", "c18", ref="Điểm c khoản 4 Điều 9 NĐ 254/2026/NĐ-CP")
NT(T, "cards", "c19", ref="Khoản 1 Điều 9 NĐ 254/2026/NĐ-CP")

# ================= GHI CHÚ – KẾ TOÁN (n1–n12 đã đối chiếu) =================
SN(K, "notes", "n3", "(trừ DN tư nhân, hộ kinh doanh…)", "(trừ DN tư nhân, công ty TNHH do một cá nhân làm chủ sở hữu và DN siêu nhỏ theo NĐ 174/2016)")
NT(K, "notes", "n3", ref="Khoản 7 Điều 13 Luật Kế toán (VBHN 41/VBHN-VPQH); khoản 3 Điều 19 NĐ 174/2016/NĐ-CP")
SN(K, "notes", "n5", "Không còn phương pháp nhập sau xuất trước (LIFO).", "Chế độ kế toán TT 99/2025 không cho phép phương pháp nhập sau xuất trước (LIFO).")
NT(K, "notes", "n5", ref="VAS 02 – Hàng tồn kho; khoản 9 nguyên tắc kế toán hàng tồn kho, Phụ lục II TT 99/2025/TT-BTC")
SN(K, "notes", "n6", "phân bổ qua TK 242 tối đa 3 năm.", "phân bổ dần vào chi phí qua TK 242 theo thời gian sử dụng ước tính.")
NT(K, "notes", "n6", ref="VAS 03; Điều 3 TT 45/2013/TT-BTC (sđ, bs); TK 242 Phụ lục II TT 99/2025/TT-BTC")
