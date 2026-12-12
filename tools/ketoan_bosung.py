# Bổ sung môn Kế toán đợt 2 (12/12/2026). Được chèn vào gen_dai_ly_thue.py, dùng N, C, Q, X của gói K.
R_VAS29 = "VAS 29 – Thay đổi chính sách kế toán, ước tính kế toán và sai sót"
R_LCTT = "VAS 24 – Báo cáo lưu chuyển tiền tệ; " + R_99

# --- Luật Kế toán ---
N("luatkt", "Nộp và công khai báo cáo tài chính năm",
  "• Doanh nghiệp tư nhân, công ty hợp danh: nộp BCTC năm chậm nhất 30 ngày kể từ ngày kết thúc kỳ kế toán năm.\n• Doanh nghiệp khác: chậm nhất 90 ngày.\n• Công khai BCTC năm trong 120 ngày kể từ ngày kết thúc kỳ kế toán năm.\n• BCTC của đơn vị thuộc diện phải kiểm toán phải kèm báo cáo kiểm toán khi nộp và công khai.",
  R_LKT + "; " + R_99)
N("luatkt", "Sửa chữa sổ kế toán",
  "• Phương pháp cải chính (gạch một đường thẳng chỗ sai, ghi số đúng phía trên, có chữ ký kế toán trưởng): sai sót trong diễn giải hoặc số liệu không liên quan quan hệ đối ứng tài khoản, phát hiện trước khi báo cáo.\n• Phương pháp ghi số âm (ghi đỏ): ghi sai quan hệ đối ứng, hoặc ghi số tiền lớn hơn số đúng, phát hiện sau khi đã cộng sổ hoặc báo cáo.\n• Phương pháp ghi bổ sung: ghi đúng quan hệ đối ứng nhưng số tiền ghi nhỏ hơn số đúng hoặc bỏ sót.\n• Sổ trên máy vi tính: sửa trực tiếp trước khi khóa sổ; sau khi in, khóa sổ thì dùng ghi số âm hoặc ghi bổ sung.",
  R_LKT)
N("luatkt", "Người không được làm kế toán",
  "• Người chưa thành niên; người bị hạn chế hoặc mất năng lực hành vi dân sự.\n• Người đang bị cấm hành nghề, cấm làm kế toán; người đang bị truy cứu trách nhiệm hình sự, chấp hành hình phạt tù.\n• Bố, mẹ, vợ, chồng, con, anh, chị, em ruột của người đại diện theo pháp luật, giám đốc, kế toán trưởng, người phụ trách mua sắm tài sản; thủ kho, thủ quỹ, người mua bán tài sản (trừ DN tư nhân, công ty TNHH do một cá nhân làm chủ sở hữu và một số trường hợp khác).",
  R_LKT)

C("luatkt", "Thời hạn nộp BCTC năm của công ty TNHH, cổ phần?", "Chậm nhất 90 ngày kể từ ngày kết thúc kỳ kế toán năm (DN tư nhân, công ty hợp danh: 30 ngày).", R_99)
C("luatkt", "Thời hạn công khai BCTC năm?", "Trong 120 ngày kể từ ngày kết thúc kỳ kế toán năm.", R_LKT)
C("luatkt", "Ba phương pháp sửa chữa sổ kế toán?", "Cải chính; ghi số âm; ghi bổ sung.", R_LKT)
C("luatkt", "Khi nào dùng phương pháp ghi số âm để sửa sổ?", "Ghi sai quan hệ đối ứng tài khoản, hoặc ghi số tiền lớn hơn số đúng, phát hiện sau khi đã cộng sổ, báo cáo.", R_LKT)
C("luatkt", "Thời điểm bắt đầu tính thời hạn lưu trữ tài liệu kế toán?", "Từ ngày kết thúc kỳ kế toán năm.", R_LKT)
C("luatkt", "Năm hình thức ghi sổ kế toán?", "Nhật ký chung; Nhật ký – Sổ Cái; Chứng từ ghi sổ; Nhật ký – Chứng từ; kế toán trên máy vi tính.", R_99)

Q("luatkt", "Công ty cổ phần (không phải doanh nghiệp tư nhân, công ty hợp danh) phải nộp báo cáo tài chính năm chậm nhất:",
  ["30 ngày kể từ ngày kết thúc kỳ kế toán năm", "45 ngày", "90 ngày", "120 ngày"], "C", "Doanh nghiệp khác nộp chậm nhất 90 ngày; DN tư nhân và công ty hợp danh 30 ngày.", R_99)
Q("luatkt", "Doanh nghiệp tư nhân phải nộp báo cáo tài chính năm chậm nhất:",
  ["30 ngày kể từ ngày kết thúc kỳ kế toán năm", "60 ngày", "90 ngày", "120 ngày"], "A", "DN tư nhân và công ty hợp danh: 30 ngày.", R_99)
Q("luatkt", "Thời hạn công khai báo cáo tài chính năm của đơn vị kế toán thuộc hoạt động kinh doanh là:",
  ["30 ngày", "60 ngày", "90 ngày", "120 ngày kể từ ngày kết thúc kỳ kế toán năm"], "D", "Công khai trong 120 ngày kể từ ngày kết thúc kỳ kế toán năm.", R_LKT)
Q("luatkt", "Kế toán ghi nhầm Nợ TK 641 thay vì Nợ TK 642, phát hiện sau khi đã lập báo cáo. Phương pháp sửa sổ phù hợp là:",
  ["Cải chính", "Ghi số âm", "Ghi bổ sung", "Xé bỏ trang sổ và ghi lại"], "B", "Sai quan hệ đối ứng tài khoản phát hiện sau khi đã báo cáo thì dùng phương pháp ghi số âm, sau đó ghi lại bút toán đúng.", R_LKT)
Q("luatkt", "Bút toán đúng tài khoản nhưng số tiền ghi nhỏ hơn số thực tế. Phương pháp sửa sổ phù hợp là:",
  ["Cải chính", "Ghi số âm", "Ghi bổ sung", "Không cần sửa"], "C", "Ghi thiếu số tiền với quan hệ đối ứng đúng thì ghi bổ sung phần chênh lệch.", R_LKT)
Q("luatkt", "Thời hạn lưu trữ tài liệu kế toán được tính từ:",
  ["Ngày lập chứng từ", "Ngày kết thúc kỳ kế toán năm", "Ngày nộp BCTC", "Ngày kiểm toán xong"], "B", "Thời hạn lưu trữ tính từ ngày kết thúc kỳ kế toán năm.", R_LKT)
Q("luatkt", "Trường hợp nào sau đây KHÔNG được bố trí làm kế toán tại công ty cổ phần?",
  ["Người có chứng chỉ kế toán viên", "Em ruột của giám đốc công ty", "Người đã nghỉ hưu", "Người làm việc bán thời gian"], "B", "Bố, mẹ, vợ, chồng, con, anh, chị, em ruột của giám đốc không được làm kế toán tại đơn vị (trừ các trường hợp ngoại lệ như DN tư nhân).", R_LKT)
Q("luatkt", "Hình thức ghi sổ nào sau đây KHÔNG thuộc các hình thức sổ kế toán được hướng dẫn?",
  ["Nhật ký chung", "Chứng từ ghi sổ", "Nhật ký – Sổ Cái", "Sổ nhật ký kép"], "D", "Năm hình thức: Nhật ký chung, Nhật ký – Sổ Cái, Chứng từ ghi sổ, Nhật ký – Chứng từ, kế toán trên máy vi tính.", R_99)
Q("luatkt", "Chứng từ điện tử đáp ứng quy định của pháp luật có giá trị:",
  ["Thấp hơn chứng từ giấy", "Như chứng từ kế toán bằng giấy", "Chỉ dùng để tham khảo", "Phải in ra và ký tay mới có giá trị"], "B", "Chứng từ điện tử có giá trị như chứng từ kế toán bằng giấy.", R_LKT)

# --- Chuẩn mực, nguyên tắc ---
N("nguyentac", "Nguyên giá TSCĐ hữu hình mua sắm",
  "Nguyên giá = Giá mua (trừ chiết khấu thương mại, giảm giá) + Các khoản thuế không được hoàn lại (thuế NK, lệ phí trước bạ…) + Chi phí liên quan trực tiếp đến việc đưa tài sản vào trạng thái sẵn sàng sử dụng (vận chuyển, lắp đặt, chạy thử trừ thu hồi sản phẩm chạy thử).\n• Thuế GTGT được khấu trừ không tính vào nguyên giá.\n• Chiết khấu thanh toán được hưởng ghi doanh thu tài chính, không giảm nguyên giá.\n• Chi phí sau ghi nhận: nâng cấp làm tăng lợi ích kinh tế thì tăng nguyên giá; sửa chữa, bảo dưỡng thường xuyên ghi vào chi phí.",
  "VAS 03; " + R_99)
N("nguyentac", "Thay đổi chính sách, ước tính và sai sót (VAS 29)",
  "• Thay đổi chính sách kế toán: áp dụng hồi tố.\n• Thay đổi ước tính kế toán (thời gian khấu hao, tỷ lệ dự phòng…): áp dụng phi hồi tố, ghi nhận vào kỳ hiện tại và tương lai.\n• Sai sót trọng yếu của kỳ trước: điều chỉnh hồi tố.",
  R_VAS29)
N("nguyentac", "Sự kiện phát sinh sau ngày kết thúc kỳ kế toán (VAS 23)",
  "• Sự kiện cần điều chỉnh: cung cấp bằng chứng về tình trạng đã tồn tại tại ngày kết thúc kỳ (ví dụ kết luận vụ kiện, khách hàng phá sản phát hiện sau ngày khóa sổ cho khoản nợ đã có trước đó) → điều chỉnh số liệu BCTC.\n• Sự kiện không cần điều chỉnh: phát sinh mới sau ngày kết thúc kỳ (hỏa hoạn, mua bán doanh nghiệp, phát hành cổ phiếu) → chỉ thuyết minh nếu trọng yếu.",
  "VAS 23 – Các sự kiện phát sinh sau ngày kết thúc kỳ kế toán năm")
N("nguyentac", "Chênh lệch tỷ giá và chi phí đi vay",
  "• Chênh lệch tỷ giá đã thực hiện trong kỳ: lãi ghi TK 515, lỗ ghi TK 635.\n• Đánh giá lại khoản mục tiền tệ gốc ngoại tệ cuối kỳ: qua TK 413 rồi kết chuyển sang 515 hoặc 635.\n• Chi phí đi vay liên quan trực tiếp đến đầu tư xây dựng, sản xuất tài sản dở dang (thời gian trên 12 tháng) được vốn hóa vào giá trị tài sản; các trường hợp khác ghi chi phí tài chính.",
  "VAS 10; VAS 16; " + R_99)
C("nguyentac", "Chiết khấu thanh toán được hưởng khi mua TSCĐ hạch toán thế nào?", "Ghi doanh thu hoạt động tài chính (TK 515), không giảm nguyên giá.", "VAS 03; " + R_99)
C("nguyentac", "Thay đổi thời gian khấu hao TSCĐ được xử lý theo hồi tố hay phi hồi tố?", "Là thay đổi ước tính kế toán nên áp dụng phi hồi tố (kỳ hiện tại và tương lai).", R_VAS29)
C("nguyentac", "Thay đổi chính sách kế toán áp dụng thế nào?", "Áp dụng hồi tố.", R_VAS29)
C("nguyentac", "Lãi, lỗ chênh lệch tỷ giá đã thực hiện ghi vào tài khoản nào?", "Lãi: TK 515; lỗ: TK 635.", "VAS 10; " + R_99)
C("nguyentac", "Sự kiện cần điều chỉnh sau ngày kết thúc kỳ kế toán là gì?", "Sự kiện cung cấp bằng chứng về tình trạng đã tồn tại tại ngày kết thúc kỳ; phải điều chỉnh số liệu BCTC.", "VAS 23")
C("nguyentac", "Chi phí sửa chữa, bảo dưỡng TSCĐ thường xuyên ghi vào đâu?", "Chi phí sản xuất kinh doanh trong kỳ; chỉ chi nâng cấp làm tăng lợi ích kinh tế mới ghi tăng nguyên giá.", "VAS 03")

Q("nguyentac", "Khoản nào sau đây KHÔNG được tính vào nguyên giá TSCĐ hữu hình mua sắm?",
  ["Chi phí vận chuyển, lắp đặt", "Lệ phí trước bạ", "Thuế GTGT đầu vào được khấu trừ", "Thuế nhập khẩu"], "C", "Thuế GTGT được khấu trừ hạch toán vào TK 133, không tính vào nguyên giá.", "VAS 03")
Q("nguyentac", "Doanh nghiệp được hưởng chiết khấu thanh toán khi trả sớm tiền mua TSCĐ. Khoản chiết khấu này được ghi:",
  ["Giảm nguyên giá TSCĐ", "Doanh thu hoạt động tài chính", "Thu nhập khác", "Giảm chi phí quản lý"], "B", "Chiết khấu thanh toán được hưởng ghi TK 515.", R_99)
Q("nguyentac", "Doanh nghiệp thay đổi thời gian trích khấu hao của một TSCĐ từ 5 năm lên 7 năm. Đây là:",
  ["Thay đổi chính sách kế toán, áp dụng hồi tố", "Thay đổi ước tính kế toán, áp dụng phi hồi tố", "Sai sót kỳ trước, điều chỉnh hồi tố", "Không phải điều chỉnh gì"], "B", "Thời gian sử dụng hữu ích là ước tính kế toán; thay đổi áp dụng phi hồi tố.", R_VAS29)
Q("nguyentac", "Sai sót trọng yếu của các kỳ trước phát hiện trong kỳ này được xử lý:",
  ["Ghi vào kết quả kỳ hiện tại", "Điều chỉnh hồi tố", "Bỏ qua", "Chỉ thuyết minh"], "B", "Sai sót trọng yếu kỳ trước điều chỉnh hồi tố.", R_VAS29)
Q("nguyentac", "Sau ngày 31/12 nhưng trước ngày phát hành BCTC, kho hàng bị cháy (sự việc phát sinh mới). Đây là:",
  ["Sự kiện cần điều chỉnh số liệu BCTC năm", "Sự kiện không cần điều chỉnh, thuyết minh nếu trọng yếu", "Sai sót kỳ trước", "Thay đổi ước tính"], "B", "Hỏa hoạn phát sinh sau ngày kết thúc kỳ là sự kiện không cần điều chỉnh.", "VAS 23")
Q("nguyentac", "Sau ngày kết thúc kỳ kế toán, có kết luận của tòa án về vụ kiện đã phát sinh từ trước ngày 31/12, xác nhận doanh nghiệp phải bồi thường. Kế toán phải:",
  ["Chỉ thuyết minh", "Điều chỉnh số liệu BCTC năm", "Ghi vào kỳ sau", "Không xử lý"], "B", "Vụ kiện đã tồn tại tại ngày kết thúc kỳ nên đây là sự kiện cần điều chỉnh.", "VAS 23")
Q("nguyentac", "Lỗ chênh lệch tỷ giá đã thực hiện khi thanh toán nợ phải trả bằng ngoại tệ được ghi vào:",
  ["TK 515", "TK 635", "TK 811", "TK 413 và giữ nguyên số dư"], "B", "Lỗ tỷ giá đã thực hiện ghi chi phí tài chính TK 635.", "VAS 10; " + R_99)
Q("nguyentac", "Chi phí nâng cấp TSCĐ làm tăng công suất và kéo dài thời gian sử dụng được:",
  ["Ghi vào chi phí trong kỳ", "Ghi tăng nguyên giá TSCĐ", "Ghi vào chi phí trả trước", "Ghi giảm hao mòn"], "B", "Chi phí sau ghi nhận ban đầu làm tăng lợi ích kinh tế được ghi tăng nguyên giá.", "VAS 03")
Q("nguyentac", "Theo nguyên tắc thận trọng, kế toán phải:",
  ["Ghi nhận doanh thu khi có khả năng thu được", "Lập dự phòng nhưng không lập quá lớn", "Ghi nhận chi phí ngay khi có bằng chứng thu được lợi ích", "Đánh giá cao tài sản để phản ánh đúng giá thị trường"], "B", "Thận trọng: lập dự phòng nhưng không quá lớn, không đánh giá cao tài sản, thu nhập; không đánh giá thấp nợ, chi phí.", "VAS 01")

# --- Tài khoản, nghiệp vụ ---
N("tt99", "Tài khoản hay dùng trong nghiệp vụ",
  "• 141 Tạm ứng; 151 Hàng mua đang đi đường; 157 Hàng gửi đi bán; 242 Chi phí chờ phân bổ; 244 Ký quỹ, ký cược.\n• 3335 Thuế TNCN; 3387 Doanh thu chờ phân bổ; 3381 Tài sản thừa chờ giải quyết; 1381 Tài sản thiếu chờ xử lý.\n• 352 Dự phòng phải trả; 353 Quỹ khen thưởng, phúc lợi; 414 Quỹ đầu tư phát triển; 421 Lợi nhuận sau thuế chưa phân phối.\n• 521 Các khoản giảm trừ doanh thu; 711 Thu nhập khác; 811 Chi phí khác.",
  R_99)
C("tt99", "Hàng đã mua, đã có hóa đơn nhưng cuối tháng chưa về kho hạch toán vào tài khoản nào?", "TK 151 – Hàng mua đang đi đường.", R_99)
C("tt99", "Tiền khách hàng trả trước cho nhiều kỳ cho thuê tài sản hạch toán vào tài khoản nào?", "TK 3387 – Doanh thu chờ phân bổ.", R_99)
C("tt99", "Tài sản phát hiện thừa khi kiểm kê chưa rõ nguyên nhân hạch toán vào đâu?", "Có TK 3381 – Tài sản thừa chờ giải quyết.", R_99)
C("tt99", "Chia cổ tức cho cổ đông (chưa trả) theo TT99 hạch toán thế nào?", "Nợ TK 421 / Có TK 332.", R_99)
C("tt99", "Thanh lý TSCĐ: tiền thu và giá trị còn lại ghi vào đâu?", "Thu thanh lý ghi Có TK 711; giá trị còn lại ghi Nợ TK 811 (đồng thời ghi giảm 211, 214).", R_99)
C("tt99", "Chiết khấu thương mại dành cho khách mua hàng ghi vào tài khoản nào?", "TK 521 – Các khoản giảm trừ doanh thu.", R_99)

Q("tt99", "Hàng mua đã có hóa đơn nhưng cuối tháng hàng chưa về nhập kho, kế toán ghi:",
  ["Nợ TK 156", "Nợ TK 151", "Nợ TK 157", "Không ghi sổ"], "B", "Hàng mua đang đi đường ghi Nợ TK 151.", R_99)
Q("tt99", "Doanh nghiệp xuất hàng gửi cho đại lý bán hộ, kế toán ghi:",
  ["Nợ TK 632 / Có TK 156", "Nợ TK 157 / Có TK 156", "Nợ TK 131 / Có TK 511", "Nợ TK 151 / Có TK 156"], "B", "Hàng gửi đi bán chưa xác định tiêu thụ ghi Nợ 157.", R_99)
Q("tt99", "Khách hàng trả trước tiền thuê văn phòng 12 tháng. Doanh nghiệp (không chọn ghi nhận một lần) ghi phần chưa thực hiện vào:",
  ["TK 511", "TK 3387", "TK 131", "TK 711"], "B", "Doanh thu nhận trước ghi TK 3387 rồi phân bổ dần vào 511.", R_99)
Q("tt99", "Kiểm kê phát hiện thiếu hàng hóa chưa rõ nguyên nhân, kế toán ghi:",
  ["Nợ TK 1381 / Có TK 156", "Nợ TK 632 / Có TK 156", "Nợ TK 156 / Có TK 3381", "Nợ TK 811 / Có TK 156"], "A", "Tài sản thiếu chờ xử lý ghi Nợ 1381.", R_99)
Q("tt99", "Doanh nghiệp nhận vốn góp của chủ sở hữu bằng tiền gửi ngân hàng, kế toán ghi:",
  ["Nợ TK 112 / Có TK 411", "Nợ TK 112 / Có TK 341", "Nợ TK 411 / Có TK 112", "Nợ TK 112 / Có TK 711"], "A", "Nhận vốn góp: Nợ 112 / Có 411.", R_99)
Q("tt99", "Thuế TNCN khấu trừ của người lao động được hạch toán:",
  ["Nợ TK 334 / Có TK 3335", "Nợ TK 642 / Có TK 3335", "Nợ TK 3335 / Có TK 334", "Nợ TK 334 / Có TK 338"], "A", "Khấu trừ thuế TNCN từ lương: Nợ 334 / Có 3335.", R_99)
Q("tt99", "Khấu hao TSCĐ dùng ở bộ phận bán hàng được ghi vào:",
  ["TK 627", "TK 641", "TK 642", "TK 811"], "B", "Bộ phận bán hàng ghi chi phí bán hàng TK 641.", R_99)
Q("tt99", "Chiết khấu thương mại doanh nghiệp dành cho khách hàng khi bán hàng (ghi giảm sau khi đã xuất hóa đơn) hạch toán vào:",
  ["TK 635", "TK 641", "TK 521", "TK 811"], "C", "Chiết khấu thương mại cho khách ghi TK 521. Chiết khấu thanh toán cho khách mới ghi TK 635.", R_99)
Q("tt99", "Chiết khấu thanh toán doanh nghiệp dành cho khách hàng trả tiền sớm được ghi vào:",
  ["TK 521", "TK 635", "TK 641", "TK 515"], "B", "Chiết khấu thanh toán cho khách là chi phí tài chính TK 635.", R_99)
Q("tt99", "Mua công cụ dụng cụ dùng cho nhiều kỳ, giá trị lớn, kế toán phân bổ dần thông qua tài khoản:",
  ["TK 153 rồi ghi thẳng vào chi phí", "TK 242", "TK 211", "TK 335"], "B", "Công cụ dụng cụ dùng nhiều kỳ ghi Nợ 242 rồi phân bổ dần.", R_99)
Q("tt99", "Trích lập dự phòng bảo hành sản phẩm đã bán, kế toán ghi Có tài khoản:",
  ["TK 2293", "TK 335", "TK 352", "TK 353"], "C", "Dự phòng phải trả (bảo hành) ghi Có 352, Nợ 641.", R_99)
Q("tt99", "Trích quỹ đầu tư phát triển từ lợi nhuận sau thuế, kế toán ghi:",
  ["Nợ TK 421 / Có TK 414", "Nợ TK 414 / Có TK 421", "Nợ TK 911 / Có TK 414", "Nợ TK 642 / Có TK 414"], "A", "Phân phối lợi nhuận lập quỹ: Nợ 421 / Có 414.", R_99)
Q("tt99", "Tiền thu từ thanh lý TSCĐ được ghi vào:",
  ["TK 511", "TK 515", "TK 711", "TK 214"], "C", "Thu thanh lý TSCĐ là thu nhập khác TK 711.", R_99)

# --- BCTC ---
N("bctc", "Phân loại luồng tiền (VAS 24)",
  "• Hoạt động kinh doanh: thu bán hàng, chi trả người bán, trả lương, nộp thuế, trả lãi vay.\n• Hoạt động đầu tư: mua, thanh lý TSCĐ; cho vay, thu hồi cho vay; góp vốn, thu hồi đầu tư; thu lãi cho vay, cổ tức nhận được.\n• Hoạt động tài chính: nhận vốn góp, mua lại cổ phiếu; đi vay, trả nợ gốc vay; trả cổ tức cho chủ sở hữu.\n• Phương pháp gián tiếp: đi từ lợi nhuận trước thuế, điều chỉnh khấu hao, dự phòng, lãi lỗ chênh lệch tỷ giá chưa thực hiện, lãi lỗ từ hoạt động đầu tư, thay đổi vốn lưu động.",
  R_LCTT)
N("bctc", "Nguyên tắc trình bày Báo cáo tình hình tài chính",
  "• Tài sản, nợ phải trả phân loại ngắn hạn (trong 12 tháng hoặc một chu kỳ kinh doanh thông thường) và dài hạn.\n• Không bù trừ tài sản với nợ phải trả: số dư Có TK 131 (người mua trả tiền trước) trình bày bên nợ phải trả; số dư Nợ TK 331 (trả trước người bán) trình bày bên tài sản.\n• Các khoản dự phòng, hao mòn lũy kế ghi số âm, trừ vào khoản mục tài sản liên quan.",
  R_99)
C("bctc", "Tiền trả lãi vay thuộc luồng tiền nào?", "Hoạt động kinh doanh.", R_LCTT)
C("bctc", "Tiền trả cổ tức cho chủ sở hữu thuộc luồng tiền nào?", "Hoạt động tài chính.", R_LCTT)
C("bctc", "Cổ tức, lãi cho vay nhận được thuộc luồng tiền nào?", "Hoạt động đầu tư.", R_LCTT)
C("bctc", "Số dư Có TK 131 trình bày ở đâu trên Báo cáo tình hình tài chính?", "Bên nợ phải trả, chỉ tiêu Người mua trả tiền trước; không bù trừ với phải thu khách hàng.", R_99)
C("bctc", "Tiêu chí phân loại ngắn hạn trên Báo cáo tình hình tài chính?", "Thu hồi hoặc thanh toán trong 12 tháng hoặc trong một chu kỳ sản xuất kinh doanh thông thường.", R_99)

Q("bctc", "Trên báo cáo lưu chuyển tiền tệ, tiền trả lãi vay được trình bày trong luồng tiền từ:",
  ["Hoạt động kinh doanh", "Hoạt động đầu tư", "Hoạt động tài chính", "Không trình bày"], "A", "Tiền lãi vay đã trả thuộc hoạt động kinh doanh.", R_LCTT)
Q("bctc", "Tiền chi trả cổ tức cho chủ sở hữu được trình bày trong luồng tiền từ:",
  ["Hoạt động kinh doanh", "Hoạt động đầu tư", "Hoạt động tài chính", "Thu nhập khác"], "C", "Trả cổ tức, lợi nhuận cho chủ sở hữu thuộc hoạt động tài chính.", R_LCTT)
Q("bctc", "Tiền thu lãi cho vay, cổ tức được chia được trình bày trong luồng tiền từ:",
  ["Hoạt động kinh doanh", "Hoạt động đầu tư", "Hoạt động tài chính", "Không trình bày"], "B", "Thu lãi cho vay, cổ tức nhận được thuộc hoạt động đầu tư.", R_LCTT)
Q("bctc", "Khi lập báo cáo lưu chuyển tiền tệ theo phương pháp gián tiếp, chỉ tiêu khởi đầu là:",
  ["Doanh thu thuần", "Lợi nhuận trước thuế", "Lợi nhuận sau thuế", "Tiền đầu kỳ"], "B", "Phương pháp gián tiếp đi từ lợi nhuận trước thuế rồi điều chỉnh các khoản không bằng tiền.", R_LCTT)
Q("bctc", "Khoản người mua trả tiền trước (số dư Có TK 131) được trình bày trên Báo cáo tình hình tài chính:",
  ["Bù trừ với phải thu khách hàng", "Bên tài sản, ghi số âm", "Bên nợ phải trả, chỉ tiêu Người mua trả tiền trước", "Không trình bày"], "C", "Không bù trừ; trình bày bên nợ phải trả.", R_99)
Q("bctc", "Khoản dự phòng phải thu khó đòi được trình bày trên Báo cáo tình hình tài chính như thế nào?",
  ["Bên nợ phải trả", "Ghi số âm trong phần tài sản, trừ vào phải thu", "Trong vốn chủ sở hữu", "Chỉ thuyết minh"], "B", "Dự phòng ghi số âm, trừ vào khoản phải thu tương ứng.", R_99)
Q("bctc", "Khoản vay ngân hàng phải trả trong 10 tháng tới được phân loại là:",
  ["Nợ dài hạn", "Nợ ngắn hạn", "Vốn chủ sở hữu", "Tài sản ngắn hạn"], "B", "Thanh toán trong vòng 12 tháng là nợ ngắn hạn.", R_99)
Q("bctc", "Chi phí thuế TNDN hiện hành được trình bày trên báo cáo nào?",
  ["Báo cáo tình hình tài chính", "Báo cáo kết quả hoạt động kinh doanh", "Báo cáo lưu chuyển tiền tệ", "Không trình bày"], "B", "Chi phí thuế TNDN hiện hành là một chỉ tiêu của Báo cáo KQHĐKD (B02).", R_99)

# --- Bài tập bổ sung ---
X("nguyentac", "Xác định nguyên giá TSCĐ",
  "Doanh nghiệp (thuế GTGT khấu trừ) mua một máy móc: giá mua chưa thuế 500 triệu, được chiết khấu thương mại 2% ngay trên hóa đơn, thuế GTGT 10%. Chi phí vận chuyển, lắp đặt chưa thuế 15 triệu. Trả sớm nên được chiết khấu thanh toán 3 triệu.\nYêu cầu (nhập theo đồng): chiết khấu thương mại, nguyên giá TSCĐ, khoản ghi doanh thu tài chính.",
  [("Chiết khấu thương mại", 10_000_000, None), ("Nguyên giá TSCĐ", 505_000_000, None), ("Doanh thu hoạt động tài chính", 3_000_000, None)],
  "• Chiết khấu thương mại = 500 × 2% = 10 triệu, ghi giảm giá mua.\n• Nguyên giá = 500 − 10 + 15 = 505 triệu (thuế GTGT được khấu trừ không tính vào).\n• Chiết khấu thanh toán 3 triệu ghi TK 515, không giảm nguyên giá.", "VAS 03; " + R_99)
X("tt99", "Thanh lý TSCĐ",
  "Doanh nghiệp thanh lý một xe tải: nguyên giá 300 triệu, hao mòn lũy kế 240 triệu. Bán thu 80 triệu chưa thuế GTGT. Chi phí tháo dỡ, môi giới 5 triệu.\nYêu cầu (nhập theo đồng): giá trị còn lại, thu nhập khác, chi phí khác, lãi (lỗ) thanh lý.",
  [("Giá trị còn lại", 60_000_000, None), ("Thu nhập khác (TK 711)", 80_000_000, None), ("Chi phí khác (TK 811)", 65_000_000, None), ("Lãi thanh lý", 15_000_000, None)],
  "• Giá trị còn lại = 300 − 240 = 60 triệu (Nợ 811, Nợ 214 / Có 211).\n• Thu nhập khác = 80 triệu (Có 711).\n• Chi phí khác = 60 + 5 = 65 triệu.\n• Lãi thanh lý = 80 − 65 = 15 triệu.", R_99)
X("nguyentac", "Chênh lệch tỷ giá khi thanh toán",
  "Doanh nghiệp nợ nhà cung cấp nước ngoài 10.000 USD, đã ghi sổ theo tỷ giá 25.000 đ/USD. Khi thanh toán, doanh nghiệp chuyển khoản theo tỷ giá bán của ngân hàng 25.300 đ/USD.\nYêu cầu: số tiền VND phải chi và chênh lệch tỷ giá (ghi số dương).",
  [("Số tiền VND chi ra", 253_000_000, None), ("Lỗ chênh lệch tỷ giá (TK 635)", 3_000_000, None)],
  "• Chi ra: 10.000 × 25.300 = 253 triệu.\n• Ghi giảm nợ theo tỷ giá ghi sổ: 10.000 × 25.000 = 250 triệu.\n• Lỗ tỷ giá = 3 triệu, ghi Nợ 635.", "VAS 10; " + R_99)
X("bctc", "Lưu chuyển tiền thuần theo hoạt động",
  "Trong năm, công ty G có các luồng tiền (triệu đồng): thu bán hàng 2.000; trả người bán 1.200; trả lương 300; trả lãi vay 40; mua TSCĐ 500; thu thanh lý TSCĐ 60; đi vay ngân hàng 400; trả cổ tức 100.\nYêu cầu (nhập theo đồng): lưu chuyển tiền thuần từ hoạt động kinh doanh, đầu tư, tài chính.",
  [("LCTT thuần từ hoạt động kinh doanh", 460_000_000, None), ("Tiền chi ra thuần cho hoạt động đầu tư (số dương)", 440_000_000, None), ("LCTT thuần từ hoạt động tài chính", 300_000_000, None)],
  "• Kinh doanh: 2.000 − 1.200 − 300 − 40 = 460.\n• Đầu tư: −500 + 60 = −440 (chi ra thuần 440, trên báo cáo ghi số âm).\n• Tài chính: 400 − 100 = 300.\nĐơn vị: triệu đồng.", R_LCTT)
