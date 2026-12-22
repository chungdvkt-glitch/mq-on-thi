# Bài tự luận viết lời giải (bản 13). Mỗi ý barem: (câu, nội dung, điểm, dấu hiệu nhận ra)
# dấu hiệu: số -> tìm số đó trong bài; chuỗi "a|b" -> có một trong các cụm; danh sách -> phải đủ các phần tử.
ES = []
def E(id, topic, title, minutes, prompt, asks, rub, model, ref, unit="triệu đồng"):
    ES.append(dict(id=id, topic=topic, title=title, minutes=minutes, unit=unit, prompt=prompt.strip(),
        asks=asks, rubric=[dict(a=a, t=t, pts=p, key=(k if isinstance(k, list) else [k])) for a, t, p, k in rub],
        points=round(sum(r[2] for r in rub), 2), solution=model.strip(), ref=ref))

# ===================== QUẢN LÝ THUẾ =====================
E("tv-qlt-01","qlt","Nộp tờ khai chậm, nộp thuế chậm và khai bổ sung",40,"""
Công ty A (tổ chức, khai thuế GTGT theo tháng) có số thuế GTGT phải nộp tháng 7/2026 là 500 triệu đồng. Hạn nộp hồ sơ và nộp thuế là 20/8/2026.
1. Công ty nộp 200 triệu đồng đúng ngày 20/8/2026, còn 300 triệu đồng nộp ngày 15/10/2026.
2. Tờ khai tháng 7/2026 nộp ngày 15/9/2026, không có tình tiết tăng nặng, giảm nhẹ.
3. Ngày 10/11/2026 Công ty tự phát hiện kê khai sót hóa đơn đầu ra của tháng 7, thiếu 80 triệu đồng tiền thuế; Công ty nộp hồ sơ khai bổ sung và nộp đủ tiền thuế ngay trong ngày. Cơ quan thuế chưa công bố quyết định kiểm tra.
""",["a) Xác định số ngày chậm và tiền chậm nộp của khoản 300 triệu đồng.","b) Xác định mức phạt chậm nộp tờ khai tháng 7/2026.","c) Tính tiền chậm nộp của phần khai bổ sung. Công ty có bị phạt khai sai không, vì sao?","d) Nếu sai sót ở mục 3 do cơ quan thuế kiểm tra phát hiện thì Công ty bị xử lý thế nào?"],[
(0,"Nêu mức 0,03%/ngày và cách đếm ngày: từ ngày sau hạn nộp đến ngày liền trước ngày nộp",.4,["0,03","liền kề|liền trước|ngày tiếp theo|21/8"]),
(0,"Số ngày chậm: 21/8 đến 14/10/2026 = 55 ngày",.4,55),
(0,"Tiền chậm nộp: 300 × 0,03% × 55 = 4,95 triệu",.4,4.95),
(1,"Tờ khai chậm 26 ngày, thuộc khung 1–30 ngày: 2–5 triệu",.4,["26","2 đến 5|2-5|2–5|2 - 5|2 triệu"]),
(1,"Không có tình tiết nên lấy mức trung bình khung: 3,5 triệu",.3,3.5),
(2,"Số ngày: 21/8 đến 09/11/2026 = 81 ngày; tiền chậm nộp 80 × 0,03% × 81 = 1,944 triệu",.4,1.944),
(2,"Không bị phạt khai sai vì tự khai bổ sung và nộp đủ trước khi cơ quan thuế công bố quyết định kiểm tra",.4,"trước khi"),
(3,"Bị phạt 20% số thuế khai thiếu: 80 × 20% = 16 triệu",.4,["20%",16]),
(3,"Vẫn phải nộp đủ 80 triệu thuế thiếu và tiền chậm nộp",.3,"chậm nộp")],"""
a) Theo Điều 16 Luật Quản lý thuế 108/2025/QH15, tiền chậm nộp tính 0,03%/ngày trên số thuế chậm nộp, liên tục từ ngày tiếp theo ngày hết hạn đến ngày liền kề trước ngày nộp tiền vào ngân sách.
Khoản 200 triệu nộp đúng hạn nên không tính. Khoản 300 triệu: từ 21/8 đến 14/10/2026 = 11 + 30 + 14 = 55 ngày.
Tiền chậm nộp = 300 × 0,03% × 55 = 4,95 triệu đồng.
b) Tờ khai nộp ngày 15/9, chậm 26 ngày (21/8 đến 15/9). Chậm từ 1 đến 30 ngày bị phạt 2–5 triệu đồng đối với tổ chức. Không có tình tiết tăng nặng, giảm nhẹ nên áp dụng mức trung bình: (2 + 5)/2 = 3,5 triệu đồng.
c) Từ 21/8 đến 09/11/2026 = 11 + 30 + 31 + 9 = 81 ngày. Tiền chậm nộp = 80 × 0,03% × 81 = 1,944 triệu đồng.
Công ty không bị phạt khai sai vì đã tự khai bổ sung và nộp đủ tiền thuế trước khi cơ quan thuế công bố quyết định kiểm tra.
d) Nếu cơ quan thuế kiểm tra phát hiện: truy thu 80 triệu; phạt khai sai 20% × 80 = 16 triệu; tính tiền chậm nộp 0,03%/ngày đến ngày nộp đủ.
""","Điều 12, 16 Luật QLT 108/2025/QH15; Điều 13, 16 NĐ 125/2020/NĐ-CP (VBHN 27/2026)")

E("tv-qlt-02","qlt","Nợ thuế: cưỡng chế, tạm hoãn xuất cảnh, nộp dần",35,"""
Công ty B nợ 700 triệu đồng tiền thuế GTGT, đến nay đã quá hạn nộp 130 ngày. Cơ quan thuế đã ban hành quyết định cưỡng chế ngừng sử dụng hóa đơn. Ông Hùng là người đại diện theo pháp luật, dự định đi công tác nước ngoài. Công ty cần xuất một hóa đơn bán hàng có giá trị thanh toán 200 triệu đồng để có tiền trả lương và nộp thuế.
""",["a) Tính tiền chậm nộp đến nay. Vì sao Công ty bị cưỡng chế? Nêu ít nhất 4 biện pháp cưỡng chế nợ thuế.","b) Ông Hùng có thuộc diện bị tạm hoãn xuất cảnh không? Giải thích.","c) Muốn được cấp hóa đơn từng lần, Công ty phải nộp ngay bao nhiêu tiền?","d) Công ty muốn nộp dần tiền thuế nợ thì cần điều kiện gì, tối đa bao lâu, mỗi tháng khoảng bao nhiêu tiền thuế gốc?"],[
(0,"Tiền chậm nộp: 700 × 0,03% × 130 = 27,3 triệu",.5,27.3),
(0,"Bị cưỡng chế vì nợ quá 90 ngày kể từ ngày hết hạn nộp",.4,"90 ngày"),
(0,"Nêu đủ 4 biện pháp (trích tài khoản, khấu trừ lương, ngừng thủ tục hải quan, ngừng hóa đơn, kê biên tài sản, thu qua bên thứ ba, thu hồi giấy phép)",.6,["tài khoản","kê biên|hải quan|bên thứ ba|giấy phép|lương"]),
(1,"Có: doanh nghiệp nợ từ 500 triệu trở lên và quá hạn từ 120 ngày, đang bị cưỡng chế",.6,["500","120"]),
(2,"Nộp ngay ít nhất 18% giá trị thanh toán: 200 × 18% = 36 triệu",.5,["18%",36]),
(3,"Phải có bảo lãnh thanh toán của tổ chức tín dụng, nộp dần tối đa 12 tháng",.5,["bảo lãnh","12 tháng"]),
(3,"Mỗi tháng khoảng 700/12 = 58,33 triệu, chưa gồm tiền chậm nộp",.4,"58,3")],"""
a) Tiền chậm nộp = 700 × 0,03% × 130 = 27,3 triệu đồng.
Khoản nợ đã quá 90 ngày kể từ ngày hết hạn nộp nên thuộc diện cưỡng chế. Các biện pháp: trích tiền từ tài khoản, phong tỏa tài khoản; khấu trừ một phần tiền lương, thu nhập; dừng làm thủ tục hải quan; ngừng sử dụng hóa đơn; kê biên, bán đấu giá tài sản; thu tiền, tài sản do bên thứ ba nắm giữ; thu hồi giấy chứng nhận đăng ký doanh nghiệp, giấy phép.
b) Có. Người đại diện theo pháp luật của doanh nghiệp đang bị cưỡng chế có khoản nợ từ 500 triệu đồng trở lên và quá hạn từ 120 ngày thì thuộc diện tạm hoãn xuất cảnh. Công ty nợ 700 triệu, quá hạn 130 ngày, đáp ứng cả hai điều kiện. Cơ quan thuế thông báo trước 30 ngày; nếu trong thời gian đó nộp đủ thì không bị tạm hoãn.
c) Phải nộp ngay ít nhất 18% số tiền thanh toán trên hóa đơn: 200 × 18% = 36 triệu đồng.
d) Phải có bảo lãnh thanh toán của tổ chức tín dụng; thời gian nộp dần tối đa 12 tháng. Mỗi tháng khoảng 700 / 12 = 58,33 triệu đồng tiền thuế gốc, ngoài ra nộp tiền chậm nộp phát sinh.
""","Điều 16, 48 Luật QLT 108/2025/QH15; NĐ 252/2026/NĐ-CP")

E("tv-qlt-03","qlt","Lập lịch nộp hồ sơ khai thuế của doanh nghiệp",30,"""
Công ty C có năm tài chính trùng năm dương lịch, khai thuế GTGT theo quý, nghỉ thứ Bảy và Chủ nhật. Biết: 31/10/2026 là thứ Bảy; 15/11/2026 là Chủ nhật; 31/01/2027 là Chủ nhật; 31/3/2027 là thứ Tư.
Yêu cầu: xác định hạn nộp cuối cùng của từng hồ sơ, nêu quy tắc áp dụng.
""",["a) Tờ khai thuế GTGT quý 3/2026 và tờ khai thuế TNCN từ tiền lương quý 4/2026.","b) Tờ khai thuế nhà thầu cho khoản thanh toán ngày 05/11/2026 (khai theo từng lần phát sinh).","c) Hồ sơ quyết toán thuế TNDN và quyết toán TNCN (tổ chức trả thu nhập) năm 2026.","d) Công ty con của C có quyết định giải thể ngày 10/11/2026: hạn nộp hồ sơ quyết toán.","e) Gặp hỏa hoạn, Công ty được gia hạn nộp tờ khai quý và hồ sơ quyết toán tối đa bao lâu?"],[
(0,"Quy tắc khai quý: ngày cuối cùng của tháng đầu quý sau",.4,"tháng đầu"),
(0,"GTGT quý 3/2026: 31/10 là thứ Bảy nên lùi sang thứ Hai 02/11/2026",.4,"02/11|2/11"),
(0,"TNCN quý 4/2026: 31/01/2027 là Chủ nhật nên lùi sang 01/02/2027",.4,"01/02|1/2"),
(1,"Khai lần phát sinh: ngày thứ 10, tức 15/11 là Chủ nhật nên lùi sang 16/11/2026",.4,"16/11"),
(2,"Quyết toán năm: ngày cuối tháng thứ 3, tức 31/3/2027",.4,"31/3|31/03"),
(3,"Giải thể: ngày thứ 45 kể từ ngày có quyết định, tức 25/12/2026",.4,["45","25/12"]),
(4,"Gia hạn không quá 30 ngày với tờ khai quý, 60 ngày với hồ sơ quyết toán",.4,["30 ngày","60 ngày"])],"""
Quy tắc chung: ngày cuối cùng của thời hạn trùng ngày nghỉ thì hạn là ngày làm việc tiếp theo.
a) Khai theo quý: chậm nhất ngày cuối cùng của tháng đầu quý tiếp theo.
– GTGT quý 3/2026: 31/10/2026 là thứ Bảy, hạn lùi sang thứ Hai 02/11/2026.
– TNCN quý 4/2026: 31/01/2027 là Chủ nhật, hạn lùi sang thứ Hai 01/02/2027.
b) Khai theo từng lần phát sinh: ngày thứ 10 kể từ ngày phát sinh nghĩa vụ. Thanh toán 05/11, ngày thứ 10 là 15/11/2026 (Chủ nhật), hạn lùi sang 16/11/2026.
c) Quyết toán năm: ngày cuối cùng của tháng thứ 3 kể từ ngày kết thúc năm: 31/3/2027 (thứ Tư) cho cả TNDN và TNCN của tổ chức trả thu nhập.
d) Giải thể: chậm nhất ngày thứ 45 kể từ ngày có quyết định: 10/11 + 45 ngày = 25/12/2026.
e) Gia hạn không quá 30 ngày với hồ sơ khai tháng, quý, năm, từng lần; không quá 60 ngày với hồ sơ quyết toán, tính từ ngày hết hạn.
""","Điều 10, khoản 7 Điều 3 NĐ 252/2026/NĐ-CP; Luật QLT 108/2025/QH15",unit="ngày")

E("tv-qlt-04","qlt","Đại lý thuế: điều kiện, phạm vi dịch vụ, trách nhiệm",30,"""
Công ty TNHH Dịch vụ thuế D vừa thành lập, có 1 người đủ tiêu chuẩn chuyên môn về thuế làm toàn thời gian và 1 người đủ tiêu chuẩn làm bán thời gian. Công ty dự định: (1) làm thủ tục khai, nộp, quyết toán thuế cho khách; (2) nhận làm sổ sách kế toán cho hộ kinh doanh và doanh nghiệp siêu nhỏ; (3) đăng tình hình nợ thuế của một khách hàng cũ lên mạng để đòi phí dịch vụ.
""",["a) Công ty đã đủ điều kiện làm đại lý thuế chưa? Vì sao?","b) Kể các dịch vụ đại lý thuế được cung cấp. Muốn làm mục (2) cần thêm điều kiện gì?","c) Việc làm ở mục (3) đúng hay sai? Nêu trách nhiệm của đại lý thuế với thông tin khách hàng.","d) Nêu yêu cầu cập nhật kiến thức hằng năm của người hành nghề."],[
(0,"Chưa đủ: phải có ít nhất 02 người đủ tiêu chuẩn làm việc toàn thời gian, hiện chỉ có 1",.6,["02 người|2 người|hai người","toàn thời gian"]),
(1,"Dịch vụ: đăng ký, khai, nộp, quyết toán thuế; lập hồ sơ miễn, giảm, hoàn; tư vấn thuế",.5,["đăng ký","quyết toán","hoàn|miễn|tư vấn"]),
(1,"Làm kế toán cho hộ kinh doanh, DN siêu nhỏ: có ít nhất 01 người có chứng chỉ kế toán viên",.5,"chứng chỉ kế toán viên|kế toán viên"),
(2,"Sai: đại lý thuế phải giữ bí mật thông tin người nộp thuế",.5,"bí mật|bảo mật"),
(3,"Cập nhật tối thiểu 24 giờ/năm",.4,"24 giờ")],"""
a) Chưa đủ. Đại lý thuế phải là doanh nghiệp có ít nhất 02 người đáp ứng tiêu chuẩn chuyên môn về thuế làm việc toàn thời gian tại doanh nghiệp. Công ty D mới có 1 người toàn thời gian; người bán thời gian không được tính.
b) Dịch vụ: thủ tục đăng ký thuế, khai thuế, nộp thuế, quyết toán thuế, lập hồ sơ đề nghị miễn, giảm, hoàn thuế và các thủ tục thuế khác thay người nộp thuế; tư vấn thuế. Đại lý thuế được làm kế toán cho doanh nghiệp siêu nhỏ, hộ và cá nhân kinh doanh khi có ít nhất 01 người có chứng chỉ kế toán viên.
c) Sai. Đại lý thuế có nghĩa vụ giữ bí mật thông tin của người nộp thuế, chỉ cung cấp cho cơ quan có thẩm quyền theo quy định. Tranh chấp phí dịch vụ giải quyết theo hợp đồng, thương lượng hoặc tòa án. Việc công khai thông tin nợ thuế thuộc thẩm quyền của cơ quan thuế.
d) Người hành nghề phải cập nhật kiến thức tối thiểu 24 giờ mỗi năm, không quá 4 giờ/buổi và 8 giờ/ngày.
""","Khoản 5 Điều 40, Điều 51 Luật QLT 108/2025/QH15; Điều 64 NĐ 252/2026/NĐ-CP; TT 109/2026/TT-BTC",unit="")

E("tv-qlt-05","qlt","Nộp thừa thuế và thủ tục hoàn thuế",30,"""
Khi quyết toán năm 2026, Công ty E xác định số thuế TNDN phải nộp là 480 triệu đồng, đã tạm nộp trong năm 600 triệu đồng. Tại thời điểm đó Công ty còn nợ 45 triệu đồng thuế GTGT đã quá hạn nộp. Công ty đề nghị xử lý số nộp thừa.
""",["a) Xác định số thuế TNDN nộp thừa và cách xử lý theo thứ tự. Số còn lại được hoàn là bao nhiêu?","b) Phân biệt hồ sơ hoàn trước, kiểm tra sau với hồ sơ kiểm tra trước, hoàn sau. Nêu thời hạn giải quyết.","c) Nếu Công ty để quên khoản nộp thừa này quá 10 năm thì sao?","d) Công ty có bị tính tiền chậm nộp do tạm nộp TNDN thiếu không?"],[
(0,"Nộp thừa: 600 − 480 = 120 triệu",.5,120),
(0,"Bù trừ với khoản còn nợ 45 triệu trước, còn 75 triệu bù kỳ sau hoặc hoàn trả",.6,[75,"bù trừ"]),
(1,"Hoàn trước: người nộp thuế tuân thủ tốt, rủi ro thấp; giải quyết trong 06 ngày làm việc",.5,"06 ngày|6 ngày"),
(1,"Kiểm tra trước: hồ sơ rủi ro cao; hoàn trong 10 ngày làm việc từ khi có kết luận hoặc quyết định xử lý sau kiểm tra",.5,["10 ngày","rủi ro"]),
(2,"Quá 10 năm không đề nghị xử lý thì không được hoàn trả",.4,"không được hoàn|không hoàn"),
(3,"Không: đã tạm nộp 600, lớn hơn 80% × 480 = 384",.5,["80%",384])],"""
a) Số nộp thừa = 600 − 480 = 120 triệu đồng. Số nộp thừa được bù trừ với tiền thuế, tiền chậm nộp, tiền phạt còn nợ: trừ 45 triệu nợ GTGT (và tiền chậm nộp của khoản này nếu có). Còn 120 − 45 = 75 triệu đồng, Công ty được chọn bù trừ vào số phải nộp kỳ sau hoặc đề nghị hoàn trả.
b) Hoàn trước, kiểm tra sau: áp dụng cho hồ sơ không thuộc diện rủi ro cao, người nộp thuế tuân thủ tốt; quyết định hoàn trong 06 ngày làm việc kể từ ngày thông báo tiếp nhận hồ sơ. Cơ quan thuế kiểm tra sau hoàn trong 05 năm.
Kiểm tra trước, hoàn sau: áp dụng cho hồ sơ thuộc diện rủi ro theo quy định; hoàn chậm nhất 10 ngày làm việc kể từ ngày có kết luận hoặc quyết định xử lý sau kiểm tra.
c) Khoản nộp thừa quá 10 năm mà không đề nghị bù trừ, hoàn trả thì không được hoàn trả.
d) Không. Tổng số tạm nộp 4 quý phải đạt ít nhất 80% số quyết toán: 80% × 480 = 384 triệu. Công ty đã tạm nộp 600 triệu.
""","Luật QLT 108/2025/QH15; Điều 24, 31 NĐ 252/2026/NĐ-CP")

# ===================== HÓA ĐƠN =====================
E("tv-hd-01","hoadon","Xác định thời điểm lập hóa đơn",35,"""
Công ty F (nộp thuế GTGT theo phương pháp khấu trừ) có các giao dịch:
1. Ngày 10/9/2026 giao lô hàng cho khách, khách trả tiền ngày 25/10/2026.
2. Ngày 12/9/2026 thu trước 100 triệu đồng tiền dịch vụ tư vấn, hoàn thành dịch vụ ngày 20/11/2026.
3. Ngày 15/9/2026 nhận 50 triệu đồng tiền đặt cọc để bảo đảm thực hiện hợp đồng dịch vụ.
4. Nhận tạm ứng 1 tỷ đồng hợp đồng xây dựng ngày 05/9/2026; nghiệm thu giai đoạn 1 ngày 28/9/2026.
5. Xuất khẩu lô hàng, tờ khai thông quan ngày thứ Sáu 18/9/2026.
6. Ngày 20/9/2026 xuất 10 sản phẩm tặng khách hàng.
""",["a) Xác định thời điểm lập hóa đơn cho từng giao dịch, nêu căn cứ.","b) Nếu giao dịch 1 đến ngày 25/10 mới lập hóa đơn thì Công ty vi phạm gì, khung phạt bao nhiêu?","c) Lập hóa đơn chậm ở giao dịch 1 ảnh hưởng gì đến kê khai thuế GTGT?"],[
(0,"GD1: ngày 10/9, khi chuyển giao quyền sở hữu, không phụ thuộc đã thu tiền",.4,["10/9","chuyển giao|không phân biệt"]),
(0,"GD2: ngày 12/9, thu tiền trước khi cung cấp dịch vụ thì lập khi thu tiền",.4,["12/9","thu tiền"]),
(0,"GD3: chưa lập hóa đơn, tiền đặt cọc được loại trừ",.4,"đặt cọc|không phải lập|chưa lập|chưa phải lập"),
(0,"GD4: tạm ứng chưa lập; lập ngày 28/9 khi nghiệm thu",.4,["28/9","nghiệm thu"]),
(0,"GD5: chậm nhất ngày làm việc tiếp theo ngày thông quan (thứ Hai 21/9)",.4,"ngày làm việc tiếp theo|21/9"),
(0,"GD6: lập khi xuất hàng, hàng cho, biếu, tặng vẫn phải lập hóa đơn",.3,"20/9|tặng|biếu"),
(1,"Lập hóa đơn sai thời điểm; 1 số hóa đơn phạt 0,5–1,5 triệu đối với tổ chức",.4,["sai thời điểm|không đúng thời điểm","0,5|500.000"]),
(2,"Thuế đầu ra phải kê khai kỳ tháng 9; để sang tháng 10 là khai thiếu, phải khai bổ sung và nộp tiền chậm nộp",.4,["bổ sung|chậm nộp|khai thiếu","tháng 9"])],"""
a) Căn cứ Điều 9 NĐ 254/2026/NĐ-CP:
1. Lập ngày 10/9/2026. Bán hàng hóa lập hóa đơn khi chuyển giao quyền sở hữu, quyền sử dụng, không phân biệt đã thu tiền hay chưa.
2. Lập ngày 12/9/2026 cho 100 triệu. Dịch vụ thu tiền trước hoặc trong khi cung cấp thì lập khi thu tiền.
3. Chưa lập hóa đơn. Tiền đặt cọc, tạm ứng để bảo đảm thực hiện hợp đồng dịch vụ được loại trừ.
4. Tiền tạm ứng 1 tỷ chưa lập hóa đơn. Ngày 28/9/2026 nghiệm thu giai đoạn 1 thì lập hóa đơn cho khối lượng hoàn thành, dù chưa thanh toán đủ.
5. Chậm nhất ngày làm việc tiếp theo kể từ ngày thông quan: thứ Hai 21/9/2026.
6. Lập ngày 20/9/2026. Hàng cho, biếu, tặng phải lập hóa đơn như bán hàng.
b) Công ty lập hóa đơn không đúng thời điểm. Với 1 số hóa đơn, phạt tiền 0,5–1,5 triệu đồng đối với tổ chức; vẫn phải lập hóa đơn theo quy định.
c) Thời điểm xác định thuế GTGT là ngày 10/9 nên thuế đầu ra thuộc kỳ tháng 9 (hoặc quý 3). Nếu kê khai vào tháng 10 là khai thiếu kỳ tháng 9: phải khai bổ sung và nộp tiền chậm nộp 0,03%/ngày nếu làm tăng số thuế phải nộp.
""","Điều 9 NĐ 254/2026/NĐ-CP; NĐ 125/2020/NĐ-CP (sđ NĐ 310/2025); Luật Thuế GTGT",unit="")

E("tv-hd-02","hoadon","Xử lý hóa đơn đã lập có sai sót",30,"""
Công ty G phát hiện các hóa đơn điện tử đã gửi cho người mua có sai sót:
1. Hóa đơn số 101 ghi sai địa chỉ người mua; mã số thuế và các nội dung khác đúng.
2. Hóa đơn số 105 ghi sai mã số thuế người mua.
3. Hóa đơn số 110: đơn giá đúng 100.000 đồng/cái, ghi nhầm 120.000 đồng/cái, số lượng 500 cái, thuế suất 10%.
4. Khách trả lại 50 cái hàng của hóa đơn số 112 (đơn giá 200.000 đồng, thuế suất 10%) do kém chất lượng, hai bên không thỏa thuận người mua lập hóa đơn.
""",["a) Nêu cách xử lý từng trường hợp.","b) Trường hợp 3 chọn lập hóa đơn điều chỉnh: ghi số tiền hàng và tiền thuế điều chỉnh bao nhiêu (đồng)?","c) Trường hợp 4: ai lập hóa đơn, ghi số tiền hàng và tiền thuế bao nhiêu (đồng)?","d) Hai bên kê khai thuế GTGT các hóa đơn điều chỉnh thế nào?"],[
(0,"HĐ 101: thông báo cho người mua, gửi Mẫu 04/SS-HĐĐT, không lập lại hóa đơn",.5,"04/SS|04"),
(0,"HĐ 105: lập hóa đơn điều chỉnh hoặc thay thế vì sai mã số thuế",.4,"thay thế|điều chỉnh"),
(1,"Tiền hàng điều chỉnh giảm: −20.000 × 500 = −10.000.000 đồng",.4,10000000),
(1,"Tiền thuế điều chỉnh giảm: −1.000.000 đồng, ghi dấu âm",.4,[1000000,"âm|-|−|giảm"]),
(2,"Người bán lập hóa đơn điều chỉnh giảm: tiền hàng −10.000.000, thuế −1.000.000 đồng",.5,["người bán|công ty g","điều chỉnh"]),
(3,"Người bán giảm thuế đầu ra, người mua giảm thuế đầu vào tương ứng",.4,["đầu ra","đầu vào"])],"""
a) 1. Sai tên, địa chỉ nhưng đúng mã số thuế và số tiền: thông báo cho người mua, gửi cơ quan thuế Mẫu 04/SS-HĐĐT, không phải lập lại hóa đơn.
2. Sai mã số thuế: lập hóa đơn điều chỉnh hoặc hóa đơn thay thế, ghi rõ "Điều chỉnh/Thay thế cho hóa đơn mẫu số… ký hiệu… số… ngày…".
3. Sai đơn giá: lập hóa đơn điều chỉnh hoặc thay thế.
4. Trả lại hàng: người bán lập hóa đơn điều chỉnh giảm; chỉ khi hai bên thỏa thuận thì người mua mới lập hóa đơn trả hàng.
b) Chênh lệch đơn giá 20.000 đồng × 500 = 10.000.000 đồng. Hóa đơn điều chỉnh ghi tiền hàng −10.000.000 đồng, thuế GTGT −1.000.000 đồng (điều chỉnh giảm ghi dấu âm).
c) Công ty G (người bán) lập hóa đơn điều chỉnh giảm: tiền hàng −50 × 200.000 = −10.000.000 đồng, thuế GTGT −1.000.000 đồng.
d) Người bán kê khai giảm doanh thu và thuế GTGT đầu ra; người mua kê khai giảm giá trị hàng mua và thuế GTGT đầu vào tương ứng.
""","Khoản 1, 5, 6 Điều 10 TT 91/2026/TT-BTC; NĐ 254/2026/NĐ-CP",unit="đồng")

E("tv-hd-03","hoadon","Xử phạt vi phạm về hóa đơn",35,"""
Cơ quan thuế kiểm tra phát hiện (các hành vi độc lập, không có tình tiết tăng nặng, giảm nhẹ):
1. Công ty H không lập hóa đơn cho 8 lần bán hàng (8 số hóa đơn).
2. Công ty H lập sai thời điểm 12 số hóa đơn.
3. Hộ kinh doanh K không lập hóa đơn cho 1 lần bán hàng.
4. Công ty H mua 1 hóa đơn khống ghi giá chưa thuế 300 triệu đồng, thuế GTGT 30 triệu đồng; đã kê khai khấu trừ và tính vào chi phí. Công ty áp dụng thuế suất TNDN 20%, trong năm có lãi.
""",["a) Xác định khung phạt và mức phạt cụ thể cho hành vi 1, 2, 3.","b) Hành vi 4: tính số thuế GTGT, TNDN bị truy thu. Hành vi này bị xử lý về lỗi gì, mức phạt tối thiểu, tối đa?","c) Nêu thời hiệu xử phạt về hóa đơn và về trốn thuế."],[
(0,"Hành vi 1: khung 2–10 triệu, mức trung bình 6 triệu",.5,6),
(0,"Hành vi 2: khung 5–15 triệu, mức trung bình 10 triệu",.5,["5|15",10]),
(0,"Hành vi 3: khung tổ chức 1–2 triệu, hộ bằng một nửa, mức 0,75 triệu",.5,["0,75|750.000","một nửa|1/2|50%|nửa"]),
(1,"Truy thu GTGT 30 triệu",.3,30),
(1,"Truy thu TNDN: 300 × 20% = 60 triệu",.4,60),
(1,"Xử lý về hành vi trốn thuế: phạt 1–3 lần, tức 90 đến 270 triệu, kèm tiền chậm nộp",.6,["trốn thuế",90]),
(2,"Hóa đơn 02 năm, trốn thuế 05 năm",.4,["02 năm|2 năm","05 năm|5 năm"])],"""
a) Mức phạt cụ thể là mức trung bình của khung khi không có tình tiết tăng nặng, giảm nhẹ.
1. Không lập hóa đơn từ 2 đến dưới 10 số: 2–10 triệu đồng, trung bình 6 triệu đồng.
2. Lập sai thời điểm từ 10 đến dưới 20 số: 5–15 triệu đồng, trung bình 10 triệu đồng.
3. Không lập 1 số: khung của tổ chức 1–2 triệu; hộ kinh doanh bằng một nửa: 0,5–1 triệu, trung bình 0,75 triệu đồng.
b) Hóa đơn khống không được khấu trừ thuế và không được tính chi phí.
Truy thu GTGT: 30 triệu. Truy thu TNDN: 300 × 20% = 60 triệu. Tổng 90 triệu.
Sử dụng hóa đơn không hợp pháp để khấu trừ thuế và tăng chi phí là hành vi trốn thuế: phạt từ 1 đến 3 lần số thuế trốn, tức 90 đến 270 triệu đồng; phải nộp đủ 90 triệu thuế và tiền chậm nộp. Nếu hóa đơn chưa được dùng để khai thuế thì mới xử lý theo khung sử dụng hóa đơn không hợp pháp 20–50 triệu đồng. Trường hợp số thuế trốn đạt mức của Bộ luật Hình sự, cơ quan thuế chuyển hồ sơ sang cơ quan điều tra.
c) Vi phạm hành chính về hóa đơn: 02 năm. Trốn thuế, khai sai thiếu thuế: 05 năm.
""","Điều 5, 7, 8, 17, 24, 28 NĐ 125/2020/NĐ-CP (VBHN 27/2026; sđ NĐ 310/2025)")

E("tv-hd-04","hoadon","Đọc ký hiệu và chọn loại hóa đơn",25,"""
Cho các ký hiệu: (1) 1C26TAA; (2) 2C26MBB; (3) 6K26NXK; (4) 1K26TVT.
Cho các người bán: (i) công ty nộp thuế khấu trừ, rủi ro cao về thuế; (ii) hộ kinh doanh cửa hàng ăn doanh thu 2,5 tỷ đồng/năm; (iii) công ty điện lực đủ điều kiện hạ tầng; (iv) tổ chức không kinh doanh bán thanh lý tài sản; (v) công ty điều chuyển hàng từ kho chính đến chi nhánh tỉnh khác để bán, chi nhánh hạch toán phụ thuộc.
""",["a) Giải thích từng thành phần của 4 ký hiệu hóa đơn.","b) Chọn loại hóa đơn, chứng từ phù hợp cho từng người bán, nêu lý do."],[
(0,"(1): 1 hóa đơn GTGT; C có mã; 26 năm 2026; T doanh nghiệp đăng ký sử dụng; AA người bán tự đặt",.4,["gtgt|giá trị gia tăng","có mã","2026"]),
(0,"(2): 2 hóa đơn bán hàng, có mã, khởi tạo từ máy tính tiền (M)",.4,["bán hàng","máy tính tiền"]),
(0,"(3): 6 phiếu xuất kho, không mã (K), N là xuất kho kiêm vận chuyển nội bộ",.4,["xuất kho","không có mã|không mã"]),
(0,"(4): hóa đơn GTGT không có mã, doanh nghiệp đăng ký sử dụng",.3,"không có mã|không mã"),
(1,"(i) Hóa đơn GTGT có mã vì thuộc diện rủi ro cao",.4,"rủi ro"),
(1,"(ii) Hóa đơn bán hàng từ máy tính tiền hoặc có mã, vì doanh thu trên 1 tỷ và bán lẻ",.4,["máy tính tiền","1 tỷ|01 tỷ"]),
(1,"(iii) Hóa đơn GTGT không có mã",.2,"điện lực"),
(1,"(iv) Cơ quan thuế cấp hóa đơn có mã theo từng lần phát sinh",.4,"từng lần"),
(1,"(v) Phiếu xuất kho kiêm vận chuyển nội bộ (hoặc hóa đơn)",.4,"nội bộ")],"""
a) Ký tự đầu là mẫu số; tiếp theo là 6 ký tự: C/K (có mã, không mã), 2 số năm, chữ cái loại sử dụng, 2 ký tự người bán tự đặt.
(1) 1C26TAA: hóa đơn GTGT, có mã, lập năm 2026, doanh nghiệp đăng ký sử dụng, AA do người bán đặt.
(2) 2C26MBB: hóa đơn bán hàng, có mã, năm 2026, khởi tạo từ máy tính tiền.
(3) 6K26NXK: phiếu xuất kho, không có mã, năm 2026, loại xuất kho kiêm vận chuyển nội bộ.
(4) 1K26TVT: hóa đơn GTGT, không có mã, năm 2026, doanh nghiệp đăng ký sử dụng.
b) (i) Hóa đơn GTGT có mã của cơ quan thuế, vì doanh nghiệp rủi ro cao không được dùng hóa đơn không mã.
(ii) Doanh thu trên 01 tỷ đồng/năm nên bắt buộc hóa đơn điện tử; bán lẻ ăn uống dùng hóa đơn bán hàng khởi tạo từ máy tính tiền kết nối cơ quan thuế.
(iii) Hóa đơn GTGT không có mã: ngành điện lực, đủ điều kiện hạ tầng và đã đăng ký.
(iv) Đề nghị cơ quan thuế cấp hóa đơn điện tử có mã theo từng lần phát sinh.
(v) Phiếu xuất kho kiêm vận chuyển nội bộ (mẫu số 6, ký tự N) làm chứng từ vận chuyển, hoặc lập hóa đơn GTGT.
""","NĐ 254/2026/NĐ-CP; TT 91/2026/TT-BTC",unit="")

E("tv-hd-05","hoadon","Hóa đơn và thuế GTGT đầu ra của công ty xây dựng",30,"""
Công ty xây dựng L khai thuế GTGT theo tháng, thuế suất 10%. Giá dưới đây chưa có thuế GTGT. Tháng 9/2026:
1. Ngày 05/9 nhận tạm ứng 1.000 của hợp đồng xây nhà xưởng.
2. Ngày 28/9 nghiệm thu giai đoạn 1 giá trị 2.000; chủ đầu tư trả tiền ngày 20/10.
3. Ngày 15/9 thu trước 100 tiền dịch vụ thiết kế, tháng 11 mới hoàn thành.
4. Ngày 30/9 giao một lô vật tư giá bán 150, khách chưa trả tiền.
5. Ngày 25/9 nhận 60 tiền phạt vi phạm hợp đồng từ nhà cung cấp giao hàng chậm.
""",["a) Xác định giao dịch nào phải lập hóa đơn trong tháng 9, nêu lý do từng giao dịch.","b) Tính doanh thu và thuế GTGT đầu ra phải kê khai tháng 9/2026.","c) Nếu đến 20/10 Công ty mới lập hóa đơn giai đoạn 1 thì số thuế khai thiếu của tháng 9 là bao nhiêu?"],[
(0,"GD1: tạm ứng xây dựng chưa lập hóa đơn",.4,"tạm ứng"),
(0,"GD2: lập ngày 28/9 khi nghiệm thu, không chờ thu tiền",.4,"nghiệm thu"),
(0,"GD3: lập khi thu tiền trước của dịch vụ",.4,"thu tiền|thu trước"),
(0,"GD4: lập khi giao hàng, chuyển quyền sở hữu",.3,"giao hàng|chuyển giao|quyền sở hữu"),
(0,"GD5: không lập hóa đơn, chỉ lập chứng từ thu",.3,"chứng từ thu|phiếu thu|không lập hóa đơn|không phải lập"),
(1,"Doanh thu tính thuế: 2.000 + 100 + 150 = 2.250",.4,2250),
(1,"Thuế GTGT đầu ra: 225",.4,225),
(2,"Khai thiếu 2.000 × 10% = 200",.4,200)],"""
a) 1. Chưa lập hóa đơn: xây dựng lập hóa đơn khi nghiệm thu, tiền tạm ứng chưa phải doanh thu.
2. Lập ngày 28/9: thời điểm nghiệm thu, bàn giao khối lượng hoàn thành, không phân biệt đã thu tiền.
3. Lập ngày 15/9: dịch vụ thu tiền trước thì lập khi thu tiền.
4. Lập ngày 30/9: bán hàng hóa lập khi chuyển giao quyền sở hữu.
5. Không lập hóa đơn: tiền phạt vi phạm hợp đồng nhận được không gắn với bán hàng, lập chứng từ thu và không tính thuế GTGT.
b) Doanh thu tính thuế = 2.000 + 100 + 150 = 2.250. Thuế GTGT đầu ra = 2.250 × 10% = 225 triệu đồng.
c) Khai thiếu 2.000 × 10% = 200 triệu đồng của tháng 9; Công ty còn vi phạm lập hóa đơn sai thời điểm, phải khai bổ sung và nộp tiền chậm nộp.
""","Điều 7, 9 NĐ 254/2026/NĐ-CP; Luật Thuế GTGT")

# ===================== GTGT =====================
E("tv-gtgt-04","gtgt","Kê khai GTGT tháng: xét từng nghiệp vụ",45,"""
Công ty M sản xuất đồ gỗ, nộp thuế GTGT theo phương pháp khấu trừ, khai tháng. Hàng hóa chịu thuế suất 10% (đề giả định không thuộc diện giảm 8%). Tháng 9/2026:
1. Mua gỗ nguyên liệu giá chưa thuế 2.000, thuế GTGT 200, hóa đơn hợp pháp, mua trả chậm chưa đến hạn thanh toán.
2. Mua vật tư giá chưa thuế 40, thuế GTGT 4, trả một lần bằng tiền mặt.
3. Bán hàng trong nước giá chưa thuế 3.200.
4. Xuất khẩu lô hàng 1.500, đủ hợp đồng, tờ khai hải quan, thanh toán qua ngân hàng.
5. Bán trả góp: giá bán trả một lần chưa thuế 300, lãi trả góp 30.
6. Nhận 50 tiền bồi thường do nhà cung cấp giao hàng chậm.
7. Tặng khách hàng sản phẩm có giá bán cùng loại chưa thuế 20 (không theo chương trình khuyến mại).
8. Phát hiện một hóa đơn đầu vào tháng 5/2026 kê khai sót, thuế GTGT 12, đủ điều kiện khấu trừ.
9. Thuế GTGT còn được khấu trừ tháng 8 chuyển sang: 35.
""",["a) Giải thích cách xử lý thuế GTGT của từng nghiệp vụ, nêu lý do.","b) Tính thuế đầu ra, thuế đầu vào được khấu trừ, thuế phải nộp tháng 9/2026.","c) Nêu hạn nộp tờ khai và nộp thuế. Đến hạn trả tiền gỗ mà Công ty trả bằng tiền mặt thì xử lý thế nào?"],[
(0,"NV1: được khấu trừ 200 vì có hóa đơn, trả chậm chưa đến hạn",.35,["chưa đến hạn",200]),
(0,"NV2: không được khấu trừ vì từ 5 triệu mà trả tiền mặt",.35,["5 triệu|05 triệu","tiền mặt"]),
(0,"NV3: đầu ra 320",.2,320),
(0,"NV4: thuế suất 0% do đủ điều kiện xuất khẩu",.25,"0%"),
(0,"NV5: tính trên giá trả một lần 300, không gồm lãi: 30",.3,"trả một lần|không bao gồm lãi|không gồm lãi|trả ngay"),
(0,"NV6: không phải kê khai, tính nộp thuế",.25,"bồi thường"),
(0,"NV7: tính thuế theo giá cùng loại: 2",.25,"cùng loại"),
(0,"NV8: được khai, khấu trừ bổ sung 12 trước khi có quyết định kiểm tra",.3,["12","bổ sung"]),
(1,"Tổng đầu ra: 320 + 0 + 30 + 2 = 352",.35,352),
(1,"Tổng đầu vào được khấu trừ: 200 + 12 = 212",.3,212),
(1,"Phải nộp: 352 − 212 − 35 = 105",.4,105),
(2,"Hạn 20/10/2026",.2,"20/10"),
(2,"Trả tiền mặt khi đến hạn: khai điều chỉnh giảm thuế đầu vào đã khấu trừ",.3,"điều chỉnh giảm|điều chỉnh")],"""
a) 1. Có hóa đơn hợp pháp, mua trả chậm chưa đến hạn thanh toán thì vẫn được khấu trừ: 200.
2. Giá thanh toán 44 triệu, từ 5 triệu đồng trở lên mà trả tiền mặt: không được khấu trừ 4.
3. Đầu ra = 3.200 × 10% = 320.
4. Xuất khẩu đủ điều kiện (hợp đồng, tờ khai hải quan, thanh toán không dùng tiền mặt): thuế suất 0%, đầu ra bằng 0, đầu vào vẫn được khấu trừ.
5. Trả góp: giá tính thuế là giá bán trả một lần chưa thuế, không gồm lãi: 300 × 10% = 30.
6. Tiền bồi thường không phải kê khai, tính nộp thuế; lập chứng từ thu.
7. Hàng biếu, tặng: giá tính thuế theo hàng cùng loại: 20 × 10% = 2.
8. Hóa đơn đầu vào kê khai sót được khai, khấu trừ bổ sung vào kỳ phát hiện, trước khi cơ quan thuế công bố quyết định kiểm tra, trong 05 năm: 12.
b) Đầu ra = 320 + 0 + 30 + 2 = 352. Đầu vào được khấu trừ = 200 + 12 = 212.
Thuế phải nộp = 352 − 212 − 35 = 105 triệu đồng.
c) Hạn nộp tờ khai và nộp thuế: 20/10/2026. Nếu đến hạn hợp đồng mà trả bằng tiền mặt thì phải kê khai điều chỉnh giảm 200 thuế đầu vào đã khấu trừ vào kỳ phát sinh thanh toán bằng tiền mặt.
""","Luật Thuế GTGT (VBHN 114); NĐ 181/2025/NĐ-CP (VBHN 67/2026); Điều 10 NĐ 252/2026/NĐ-CP")

E("tv-gtgt-05","gtgt","Hoàn thuế GTGT hàng xuất khẩu",40,"""
Công ty thủy sản N nộp thuế theo phương pháp khấu trừ, khai quý. Quý 3/2026:
– Doanh thu xuất khẩu 6.000 (thuế suất 0%, đủ hồ sơ); doanh thu bán trong nước chưa thuế 2.000 (thuế suất 10%).
– Thuế GTGT đầu vào đủ điều kiện khấu trừ: dùng riêng cho hàng xuất khẩu 480; dùng riêng cho hàng trong nước 90; dùng chung không tách được 160.
– Không có số thuế kỳ trước chuyển sang. Hàng xuất khẩu do Công ty tự sản xuất.
""",["a) Phân bổ thuế đầu vào dùng chung cho hàng xuất khẩu và hàng trong nước.","b) Tính số thuế đầu vào của hàng xuất khẩu chưa khấu trừ hết và số thuế được hoàn quý 3/2026. Giải thích các điều kiện.","c) Nếu số thuế đầu vào hàng xuất khẩu chưa khấu trừ hết là 650 thì được hoàn bao nhiêu, phần còn lại xử lý thế nào?","d) Nêu 2 trường hợp hàng xuất khẩu không được hoàn thuế và thời hạn giải quyết hồ sơ hoàn trước, kiểm tra sau."],[
(0,"Tỷ lệ doanh thu xuất khẩu: 6.000 / 8.000 = 75%",.4,"75"),
(0,"Phân bổ: xuất khẩu 120, trong nước 40",.4,[120,40]),
(1,"Đầu vào hàng xuất khẩu: 480 + 120 = 600",.3,600),
(1,"Hàng trong nước: đầu ra 200 − đầu vào 130 = 70, bù trừ vào đầu vào xuất khẩu",.5,[70,"bù trừ|trừ"]),
(1,"Còn chưa khấu trừ hết: 600 − 70 = 530",.4,530),
(1,"Điều kiện: từ 300 triệu trở lên và không vượt 10% doanh thu xuất khẩu (600); được hoàn 530",.6,["300","10%"]),
(2,"Hoàn tối đa 600; 50 chuyển kỳ sau",.5,[600,50]),
(3,"Không hoàn: hàng nhập khẩu rồi xuất khẩu; không đủ hồ sơ, không thanh toán qua ngân hàng",.4,"nhập khẩu"),
(3,"Hoàn trước, kiểm tra sau: 06 ngày làm việc",.2,"06 ngày|6 ngày")],"""
a) Tỷ lệ doanh thu xuất khẩu = 6.000 / (6.000 + 2.000) = 75%.
Đầu vào dùng chung phân bổ cho hàng xuất khẩu: 160 × 75% = 120; cho hàng trong nước: 40.
b) Đầu vào của hàng xuất khẩu = 480 + 120 = 600.
Hàng trong nước: đầu ra 2.000 × 10% = 200; đầu vào 90 + 40 = 130; còn phải nộp 70, được bù trừ bằng đầu vào của hàng xuất khẩu.
Đầu vào hàng xuất khẩu chưa khấu trừ hết = 600 − 70 = 530.
Điều kiện: (1) số chưa khấu trừ hết từ 300 triệu trở lên: 530 đạt; (2) số hoàn không quá 10% doanh thu xuất khẩu của kỳ: 6.000 × 10% = 600. Được hoàn 530 triệu đồng.
c) Mức tối đa vẫn là 600. Được hoàn 600, còn 50 chuyển khấu trừ kỳ sau.
d) Không hoàn: hàng nhập khẩu sau đó xuất khẩu; hàng xuất khẩu không đủ hợp đồng, tờ khai hải quan, chứng từ thanh toán không dùng tiền mặt. Hồ sơ hoàn trước, kiểm tra sau được giải quyết trong 06 ngày làm việc kể từ ngày thông báo tiếp nhận.
""","Điều 15 Luật Thuế GTGT (VBHN 114); Điều 29 NĐ 181/2025/NĐ-CP (VBHN 67/2026); Luật QLT 108/2025/QH15")

E("tv-gtgt-06","gtgt","Phân biệt không chịu thuế, thuế suất 0% và không phải kê khai",30,"""
Công ty P nộp thuế theo phương pháp khấu trừ, có các khoản:
1. Xuất khẩu phần mềm cho khách tại Singapore (đề giả định đủ điều kiện dịch vụ xuất khẩu).
2. Trường mầm non thuộc Công ty thu học phí.
3. Góp vốn bằng máy móc vào công ty khác.
4. Nông dân bán lúa tự trồng cho Công ty.
5. Bán ô tô cho doanh nghiệp trong khu phi thuế quan.
""",["a) Phân biệt ba nhóm: không chịu thuế, thuế suất 0%, không phải kê khai tính nộp thuế (nhất là quyền khấu trừ đầu vào).","b) Xác định nhóm của từng khoản 1 đến 5, nêu lý do ngắn.","c) Công ty có thuế đầu vào dùng chung 80, doanh thu chịu thuế 6.000 (gồm cả doanh thu 0%), doanh thu học phí 2.000. Tính số được khấu trừ."],[
(0,"Không chịu thuế: không tính đầu ra và KHÔNG được khấu trừ đầu vào, đầu vào tính vào chi phí",.5,["không chịu thuế","không được khấu trừ|không khấu trừ"]),
(0,"0%: vẫn là đối tượng chịu thuế, ĐƯỢC khấu trừ, hoàn đầu vào",.5,["0%","được khấu trừ|được hoàn|hoàn"]),
(0,"Không phải kê khai: không tính đầu ra nhưng vẫn được khấu trừ đầu vào",.4,"không phải kê khai"),
(1,"1: thuế suất 0% (dịch vụ xuất khẩu)",.3,"xuất khẩu"),
(1,"2: dạy học, không chịu thuế",.3,"dạy học|học phí|giáo dục"),
(1,"3: góp vốn bằng tài sản, không phải kê khai",.3,"góp vốn"),
(1,"4: sản phẩm trồng trọt chưa chế biến do người sản xuất bán, không chịu thuế",.3,"trồng trọt|chưa chế biến|chưa qua chế biến|tự trồng"),
(1,"5: ô tô bán vào khu phi thuế quan không được áp 0%, thuế suất 10%",.3,"10%"),
(2,"Được khấu trừ: 80 × 6.000/8.000 = 60",.5,60)],"""
a) Không chịu thuế: không tính thuế đầu ra và không được khấu trừ, hoàn thuế đầu vào; thuế đầu vào tính vào nguyên giá hoặc chi phí.
Thuế suất 0%: vẫn là đối tượng chịu thuế, có kê khai doanh thu, thuế đầu ra bằng 0 và được khấu trừ, hoàn thuế đầu vào nếu đủ hồ sơ.
Không phải kê khai, tính nộp thuế: khoản thu hoặc giao dịch không phải bán hàng chịu thuế (bồi thường, góp vốn bằng tài sản…); không tính đầu ra nhưng đầu vào của hoạt động kinh doanh chịu thuế vẫn được khấu trừ.
b) 1. Dịch vụ phần mềm xuất khẩu đủ điều kiện theo đề: 0%. 2. Dạy học: không chịu thuế. 3. Góp vốn bằng tài sản: không phải kê khai, tính nộp. 4. Sản phẩm trồng trọt chưa chế biến do người sản xuất trực tiếp bán ra: không chịu thuế. 5. Ô tô bán vào khu phi thuế quan không được áp dụng 0%: thuế suất 10%.
c) Tỷ lệ doanh thu chịu thuế = 6.000 / 8.000 = 75%. Được khấu trừ = 80 × 75% = 60 triệu đồng; 20 triệu tính vào chi phí.
""","Điều 5, 9, 14 Luật Thuế GTGT (VBHN 114); NĐ 181/2025/NĐ-CP (VBHN 67/2026)")

# ===================== TNDN =====================
E("tv-tndn-03","tndn","Quyết toán TNDN: sản xuất và chuyển nhượng bất động sản",60,"""
Công ty Q (không có quan hệ liên kết) có tổng doanh thu năm 2025 là 40 tỷ đồng. Năm 2026:
– Hoạt động sản xuất: doanh thu 36.000; chi phí đã hạch toán 31.500, trong đó có:
  1. Tiền phạt vi phạm hành chính về thuế và tiền chậm nộp: 45.
  2. Chi trang phục bằng tiền cho 100 người lao động, mỗi người 7/năm.
  3. Lãi vay của một cá nhân: vay 2.000 trong cả năm, lãi suất 24%/năm, có hợp đồng, chuyển khoản.
  4. Trích dự phòng sai quy định: 120.
– Thu nhập khác: lãi tiền gửi 150; cổ tức 250 nhận từ công ty trong nước đã nộp thuế TNDN.
– Chuyển nhượng bất động sản: doanh thu 8.000, giá vốn và chi phí hợp lệ 6.500.
– Lỗ của hoạt động sản xuất chưa chuyển: năm 2020 còn 200; năm 2022 còn 300.
– Đã tạm nộp thuế TNDN 4 quý: 800. Công ty nộp hồ sơ quyết toán và nộp đủ thuế ngày 31/3/2027. Hạn tạm nộp quý 4/2026 là 01/02/2027.
""",["a) Xác định các khoản chi không được trừ, giải thích từng khoản.","b) Tính thu nhập tính thuế và thuế TNDN phải nộp năm 2026. Vì sao Công ty không được giảm 30%?","c) Tính số thuế còn phải nộp và tiền chậm nộp do tạm nộp thiếu (nếu có).","d) Nêu hồ sơ quyết toán thuế TNDN và hạn nộp."],[
(0,"Tiền phạt, chậm nộp thuế 45: không được trừ",.3,45),
(0,"Trang phục bằng tiền tối đa 5 triệu/người/năm: vượt 100 × 2 = 200",.4,200),
(0,"Lãi vay cá nhân tối đa 20%/năm: 480 − 400 = 80 không được trừ",.4,80),
(0,"Dự phòng sai quy định 120; tổng loại 445",.3,445),
(1,"Thu nhập chịu thuế sản xuất: 36.000 − 31.055 + 150 + 250 = 5.345",.4,5345),
(1,"Cổ tức 250 miễn thuế; lỗ 2020 hết hạn 5 năm, chỉ chuyển lỗ 2022 là 300",.4,["miễn","2020"]),
(1,"Thu nhập tính thuế 4.795 × 17% = 815,15",.5,815.15),
(1,"Bất động sản tính riêng: 1.500 × 20% = 300",.4,300),
(1,"Tổng thuế 1.115,15",.3,1115.15),
(1,"Không giảm 30% vì doanh thu năm 2026 vượt 10 tỷ đồng",.2,"10 tỷ"),
(2,"Còn phải nộp: 1.115,15 − 800 = 315,15",.3,315.15),
(2,"Tạm nộp tối thiểu 80%: 892,12; thiếu 92,12",.4,92.12),
(2,"Chậm 57 ngày (02/02 đến 30/3/2027): 92,12 × 0,03% × 57 ≈ 1,575",.4,["57","1,57|1,58"]),
(3,"Hồ sơ: tờ khai quyết toán, phụ lục kết quả kinh doanh, phụ lục chuyển lỗ, báo cáo tài chính; hạn 31/3/2027",.4,["tờ khai","báo cáo tài chính","31/3"])],"""
a) 1. Tiền phạt vi phạm hành chính, tiền chậm nộp thuế: không được trừ 45.
2. Trang phục bằng tiền được trừ tối đa 5 triệu đồng/người/năm: vượt (7 − 5) × 100 = 200.
3. Lãi vay của cá nhân được trừ theo mức trần của Bộ luật Dân sự 20%/năm: được trừ 2.000 × 20% = 400; không được trừ 480 − 400 = 80.
4. Trích dự phòng sai quy định: không được trừ 120.
Tổng không được trừ = 45 + 200 + 80 + 120 = 445. Chi phí được trừ = 31.500 − 445 = 31.055.
b) Hoạt động sản xuất: thu nhập chịu thuế = 36.000 − 31.055 + 150 + 250 = 5.345.
Trừ thu nhập miễn thuế (cổ tức) 250. Lỗ chuyển tối đa 05 năm: lỗ 2020 chỉ chuyển đến 2025 nên hết hạn; lỗ 2022 chuyển được 300.
Thu nhập tính thuế = 5.345 − 250 − 300 = 4.795. Doanh thu năm trước 40 tỷ (trên 3 đến 50 tỷ): thuế suất 17%. Thuế = 815,15.
Chuyển nhượng bất động sản hạch toán riêng, thuế suất 20%, không áp dụng 17%: (8.000 − 6.500) × 20% = 300.
Tổng thuế = 815,15 + 300 = 1.115,15.
Công ty không được giảm 30% theo NĐ 398/2026 vì tổng doanh thu năm 2026 vượt 10 tỷ đồng.
c) Còn phải nộp = 1.115,15 − 800 = 315,15.
80% số quyết toán = 892,12; đã tạm nộp 800, thiếu 92,12. Tiền chậm nộp tính từ ngày sau hạn tạm nộp quý 4 (02/02/2027) đến ngày liền kề trước ngày nộp (30/3/2027): 27 + 30 = 57 ngày.
Tiền chậm nộp = 92,12 × 0,03% × 57 ≈ 1,575 triệu đồng.
d) Hồ sơ: tờ khai quyết toán thuế TNDN; phụ lục kết quả hoạt động sản xuất kinh doanh; phụ lục chuyển lỗ; phụ lục khác theo thực tế phát sinh (ưu đãi, giao dịch liên kết…); báo cáo tài chính năm. Hạn nộp: ngày cuối tháng thứ 3, tức 31/3/2027.
""","Luật Thuế TNDN 67/2025/QH15; NĐ 320/2025/NĐ-CP (VBHN 74/2026); NĐ 398/2026/NĐ-CP; Điều 10, 24 NĐ 252/2026/NĐ-CP")

E("tv-tndn-04","tndn","Ưu đãi thuế TNDN của dự án đầu tư mới",40,"""
Công ty R có tổng doanh thu mỗi năm trên 50 tỷ đồng. Công ty thực hiện dự án đầu tư mới thuộc diện ưu đãi thuế suất 10% trong 15 năm, miễn thuế 4 năm, giảm 50% số thuế phải nộp trong 9 năm tiếp theo. Dự án có doanh thu lần đầu năm 2026; các năm 2026, 2027, 2028 dự án chưa có thu nhập chịu thuế.
Thu nhập tính thuế của dự án: năm 2030: 3.000; năm 2033: 4.000; năm 2041: 6.000; năm 2042: 6.000. Mỗi năm Công ty còn có thu nhập tính thuế 1.000 từ hoạt động không ưu đãi, hạch toán riêng.
""",["a) Xác định thời gian áp dụng thuế suất 10%, thời gian miễn, giảm. Giải thích cách tính mốc.","b) Tính tổng thuế TNDN Công ty phải nộp các năm 2030, 2033, 2041, 2042.","c) Nếu Công ty không hạch toán riêng được thu nhập ưu đãi thì xử lý thế nào?"],[
(0,"Thuế suất 10% tính liên tục từ năm đầu có doanh thu: 2026–2040",.5,["2026","2040"]),
(0,"3 năm đầu có doanh thu mà chưa có thu nhập chịu thuế nên miễn, giảm tính từ năm thứ 4: 2029",.5,"2029"),
(0,"Miễn 2029–2032; giảm 50% 2033–2041",.5,["2032","2041"]),
(1,"Năm 2030: dự án miễn; phải nộp 1.000 × 20% = 200",.4,200),
(1,"Năm 2033: 4.000 × 10% × 50% = 200, cộng 200 = 400",.4,400),
(1,"Năm 2041: hết 10%, còn giảm 50%: 6.000 × 20% × 50% = 600, cộng 200 = 800",.4,800),
(1,"Năm 2042: 6.000 × 20% = 1.200, cộng 200 = 1.400",.4,1400),
(2,"Phân bổ thu nhập ưu đãi theo tỷ lệ doanh thu hoặc chi phí được trừ",.4,"tỷ lệ")],"""
a) Thuế suất 10% trong 15 năm tính liên tục từ năm đầu tiên dự án có doanh thu: 2026 đến 2040.
Thời gian miễn, giảm tính từ năm đầu tiên có thu nhập chịu thuế; nếu trong 3 năm đầu kể từ năm đầu tiên có doanh thu mà chưa có thu nhập chịu thuế thì tính từ năm thứ 4. Ba năm 2026–2028 chưa có thu nhập nên tính từ 2029.
Miễn thuế 4 năm: 2029–2032. Giảm 50% trong 9 năm: 2033–2041.
b) Hoạt động không ưu đãi mỗi năm: 1.000 × 20% = 200.
Năm 2030: dự án được miễn. Tổng = 200.
Năm 2033: 4.000 × 10% × 50% = 200. Tổng = 400.
Năm 2041: đã hết 15 năm thuế suất 10% nên áp dụng 20%, vẫn trong thời gian giảm 50%: 6.000 × 20% × 50% = 600. Tổng = 800.
Năm 2042: hết ưu đãi: 6.000 × 20% = 1.200. Tổng = 1.400.
c) Nếu không hạch toán riêng được thì phần thu nhập hưởng ưu đãi xác định theo tỷ lệ doanh thu hoặc chi phí được trừ của hoạt động ưu đãi trên tổng doanh thu hoặc tổng chi phí được trừ của doanh nghiệp.
""","Điều 13, 14 Luật Thuế TNDN 67/2025/QH15; Điều 18–20 NĐ 320/2025/NĐ-CP (VBHN 74/2026)")

E("tv-tndn-05","tndn","Xét chi phí được trừ và giải thích",40,"""
Công ty TNHH một thành viên S do ông T (cá nhân) làm chủ sở hữu kiêm giám đốc. Năm 2026 Công ty hạch toán vào chi phí:
1. Lương ông T: 300.
2. Mua rau của nông dân tự trồng 8 triệu đồng trong một ngày, trả tiền mặt, có Bảng kê thu mua; nông dân ở phường không thuộc địa bàn khó khăn.
3. Khấu hao xe ô tô 5 chỗ nguyên giá 2.000, khấu hao 10 năm: 200.
4. Tiền phạt do giao hàng chậm theo hợp đồng cho khách hàng: 25, có chứng từ.
5. Chi nghỉ mát cho nhân viên 180; quỹ lương thực hiện năm 1.800.
6. Lãi vay ngân hàng 120, trong đó 40 ứng với phần vốn điều lệ ông T chưa góp đủ theo tiến độ.
7. Bảo hiểm nhân thọ cho 5 quản lý, mỗi người 6 triệu đồng/tháng, có ghi trong quy chế.
""",["a) Nêu 3 điều kiện chung để một khoản chi được trừ.","b) Xét từng khoản 1 đến 7: được trừ bao nhiêu, không được trừ bao nhiêu, vì sao.","c) Tổng cộng số chi phí không được trừ. Nếu lợi nhuận kế toán là 900 và không có điều chỉnh khác, thuế suất 15%, tính thuế TNDN trước khi xét giảm."],[
(0,"3 điều kiện: thực tế phát sinh liên quan kinh doanh; đủ hóa đơn, chứng từ; từ 5 triệu thanh toán không dùng tiền mặt",.6,["thực tế|liên quan","hóa đơn","không dùng tiền mặt"]),
(1,"1: loại 300, lương chủ công ty TNHH một thành viên là cá nhân",.4,["300","chủ sở hữu|một thành viên|chủ công ty|làm chủ"]),
(1,"2: loại 8, mua theo Bảng kê từ 5 triệu/ngày/người bán phải chuyển khoản, không thuộc ngoại lệ địa bàn",.4,"bảng kê"),
(1,"3: được trừ 160, loại 40 (nguyên giá vượt 1,6 tỷ)",.4,["1,6 tỷ|1.600",160]),
(1,"4: được trừ 25, phạt vi phạm hợp đồng khác phạt hành chính",.3,"phạt vi phạm hợp đồng|vi phạm hợp đồng|hợp đồng"),
(1,"5: tối đa 1 tháng lương bình quân 150, loại 30",.4,[150,"tháng lương"]),
(1,"6: loại 40 lãi vay ứng với vốn điều lệ còn thiếu",.4,"vốn điều lệ|góp đủ|chưa góp"),
(1,"7: tối đa 5 triệu/người/tháng, loại 1 × 5 × 12 = 60",.4,60),
(2,"Tổng loại: 300 + 8 + 40 + 30 + 40 + 60 = 478",.4,478),
(2,"Thuế: (900 + 478) × 15% = 206,7",.3,206.7)],"""
a) Khoản chi được trừ khi: (1) thực tế phát sinh, liên quan đến hoạt động sản xuất kinh doanh; (2) có đủ hóa đơn, chứng từ hợp pháp; (3) khoản chi từ 5 triệu đồng từng lần trở lên có chứng từ thanh toán không dùng tiền mặt. Đồng thời không thuộc danh mục khoản chi không được trừ.
b) 1. Không được trừ 300: tiền lương của chủ công ty TNHH một thành viên do cá nhân làm chủ.
2. Không được trừ 8: mua của nông dân được lập Bảng kê thay hóa đơn, nhưng giá trị mua trong ngày của một người từ 5 triệu đồng phải thanh toán không dùng tiền mặt; người bán không ở địa bàn khó khăn nên không thuộc ngoại lệ của NĐ 441/2026.
3. Được trừ 1.600/10 = 160; không được trừ 40 (phần nguyên giá vượt 1,6 tỷ đồng của xe đến 9 chỗ).
4. Được trừ 25: phạt vi phạm hợp đồng kinh tế không phải phạt vi phạm hành chính.
5. Phúc lợi tối đa 1 tháng lương bình quân: 1.800/12 = 150; không được trừ 30.
6. Không được trừ 40: lãi vay ứng với phần vốn điều lệ còn thiếu theo tiến độ góp; được trừ 80.
7. Tối đa 5 triệu đồng/tháng/người: không được trừ 1 × 5 × 12 = 60; được trừ 300.
c) Tổng không được trừ = 300 + 8 + 40 + 0 + 30 + 40 + 60 = 478.
Thu nhập tính thuế = 900 + 478 = 1.378. Thuế = 1.378 × 15% = 206,7 triệu đồng (trước khi xét giảm 30% theo NĐ 398/2026).
""","Điều 9, 10 NĐ 320/2025/NĐ-CP (VBHN 74/2026, sđ NĐ 441/2026); Luật Thuế TNDN 67/2025/QH15")

# ===================== TNCN =====================
E("tv-tncn-03","tncn","Khấu trừ hằng tháng và quyết toán TNCN cả năm",45,"""
Ông Minh là cá nhân cư trú, có hợp đồng lao động dài hạn tại Công ty U, đăng ký 2 người phụ thuộc cả năm 2026. Mỗi tháng Công ty trả 45, trong đó: tiền ăn trưa bằng tiền 1,5; tiền làm thêm giờ trả đúng quy định 3. Bảo hiểm bắt buộc trích từ lương 3,15/tháng. Tháng 12 được thưởng thêm 60.
Ngoài ra ông Minh có thu nhập vãng lai cả năm 24, đã bị khấu trừ 10%. Trong năm ông chi khám chữa bệnh 10 và học phí cho con 30, đủ chứng từ hợp lệ. Công ty U đã khấu trừ 14 tiền thuế TNCN. Ông Minh tự quyết toán thuế.
""",["a) Tính thu nhập chịu thuế, thu nhập tính thuế và thuế TNCN của một tháng bình thường (không có thưởng).","b) Tính thu nhập tính thuế và thuế TNCN cả năm 2026.","c) Ông Minh phải nộp thêm hay được hoàn bao nhiêu? Hạn nộp hồ sơ tự quyết toán?","d) Ông có thể ủy quyền cho Công ty quyết toán không, nếu vẫn muốn trừ chi y tế và học phí?"],[
(0,"Ăn trưa không tính thuế 1,2, phần vượt 0,3 tính thuế; làm thêm giờ đúng luật miễn toàn bộ 3",.4,["1,2","miễn"]),
(0,"Thu nhập chịu thuế tháng: 45 − 1,2 − 3 = 40,8",.3,40.8),
(0,"Giảm trừ: 15,5 + 2 × 6,2 = 27,9; bảo hiểm 3,15; thu nhập tính thuế 9,75",.4,9.75),
(0,"Thuế tháng: 9,75 × 5% = 0,4875",.3,.4875),
(1,"Tổng thu nhập chịu thuế năm: 40,8 × 12 + 60 + 24 = 573,6",.4,573.6),
(1,"Giảm trừ gia cảnh năm 334,8; bảo hiểm 37,8",.3,334.8),
(1,"Y tế trừ 10 (mức 23); giáo dục chỉ trừ 24",.4,["24","10"]),
(1,"Thu nhập tính thuế năm: 167",.3,167),
(1,"Thuế năm: 120 × 5% + 47 × 10% = 10,7",.4,10.7),
(2,"Đã khấu trừ 14 + 2,4 = 16,4; được hoàn 5,7",.4,5.7),
(2,"Hạn cuối tháng thứ 4 (30/4/2027)",.2,"30/4|tháng thứ 4|tháng thứ tư"),
(3,"Không: muốn trừ y tế, giáo dục, từ thiện phải tự quyết toán",.3,"không")],"""
a) Tiền ăn trưa bằng tiền không tính vào thu nhập chịu thuế đến 1,2; phần vượt 0,3 tính thuế. Tiền làm thêm giờ trả đúng quy định được miễn toàn bộ.
Thu nhập chịu thuế = 45 − 1,2 − 3 = 40,8.
Giảm trừ gia cảnh = 15,5 + 2 × 6,2 = 27,9. Thu nhập tính thuế = 40,8 − 3,15 − 27,9 = 9,75.
Thuế = 9,75 × 5% = 0,4875 triệu đồng.
b) Thu nhập chịu thuế năm = 40,8 × 12 + 60 + 24 = 573,6.
Các khoản giảm trừ: bảo hiểm 3,15 × 12 = 37,8; gia cảnh 186 + 2 × 74,4 = 334,8; y tế 10 (tối đa 23); giáo dục 24 (chi 30 nhưng tối đa 24).
Thu nhập tính thuế = 573,6 − 37,8 − 334,8 − 10 − 24 = 167.
Biểu năm: đến 120 triệu 5%; trên 120 đến 360 triệu 10%. Thuế = 120 × 5% + 47 × 10% = 6 + 4,7 = 10,7 triệu đồng.
c) Đã khấu trừ = 14 + 24 × 10% = 16,4. Được hoàn = 16,4 − 10,7 = 5,7 triệu đồng. Hạn nộp hồ sơ: ngày cuối tháng thứ 4 sau khi kết thúc năm, tức 30/4/2027; trùng ngày nghỉ thì lùi sang ngày làm việc tiếp theo.
d) Không. Ông Minh đủ điều kiện ủy quyền phần thu nhập (vãng lai bình quân 2/tháng, đã khấu trừ 10%), nhưng muốn giảm trừ chi y tế, giáo dục thì phải trực tiếp quyết toán.
""","Luật Thuế TNCN 109/2025/QH15 (VBHN 112); Điều 8, 26, 46–51 NĐ 253/2026/NĐ-CP")

E("tv-tncn-04","tncn","Thu nhập ngoài tiền lương của cá nhân",35,"""
Từ tháng 7/2026 đến tháng 12/2026, bà Lan (cá nhân cư trú) có các khoản:
1. Bán căn nhà duy nhất, đã có Giấy chứng nhận 200 ngày, bán toàn bộ, giá 4.000.
2. Nhận thừa kế của mẹ đẻ một thửa đất trị giá 3.000.
3. Trúng thưởng khuyến mại 70 trong một lần.
4. Bán cổ phiếu niêm yết thu 800, giá mua trước đó 850.
5. Nhận cổ tức bằng tiền 30.
6. Chuyển nhượng phần vốn góp giá 500, giá mua 380, chi phí chuyển nhượng hợp lệ 5.
7. Nhận tiền bản quyền theo một hợp đồng 60, trả làm 2 lần.
""",["a) Xác định khoản nào miễn thuế, giải thích điều kiện.","b) Tính thuế TNCN từng khoản còn lại, nêu thuế suất và cách tính.","c) Tổng số thuế phải nộp. Vì sao bà Lan bán cổ phiếu lỗ vẫn phải nộp thuế?"],[
(0,"Nhà duy nhất: miễn vì chỉ có 01 nhà, sở hữu từ 183 ngày, bán toàn bộ",.5,["183","duy nhất|một nhà|01 nhà"]),
(0,"Thừa kế bất động sản giữa mẹ đẻ và con: miễn, không giới hạn giá trị",.4,["thừa kế","miễn"]),
(1,"Trúng thưởng: (70 − 20) × 10% = 5",.4,[5,"20"]),
(1,"Cổ phiếu: 800 × 0,1% = 0,8",.4,.8),
(1,"Cổ tức: 30 × 5% = 1,5, không có mức trừ 20 triệu",.4,1.5),
(1,"Vốn góp: (500 − 380 − 5) × 20% = 23",.4,23),
(1,"Bản quyền: tính theo hợp đồng (60 − 20) × 5% = 2",.4,["hợp đồng",2]),
(2,"Tổng 32,3",.3,32.3),
(2,"Chứng khoán tính trên giá bán từng lần, không phân biệt lãi lỗ",.3,"giá bán|giá chuyển nhượng")],"""
a) 1. Miễn thuế: bà Lan chỉ có một nhà ở tại Việt Nam, đã có quyền sở hữu tối thiểu 183 ngày (200 ngày) và chuyển nhượng toàn bộ.
2. Miễn thuế: thừa kế bất động sản giữa cha mẹ đẻ và con đẻ, không giới hạn giá trị.
b) 3. Trúng thưởng: 10% trên phần vượt 20 triệu: (70 − 20) × 10% = 5.
4. Chứng khoán: 0,1% trên giá bán từng lần: 800 × 0,1% = 0,8.
5. Cổ tức: 5% trên toàn bộ, không có mức trừ 20 triệu: 30 × 5% = 1,5.
6. Chuyển nhượng phần vốn góp: 20% trên thu nhập: (500 − 380 − 5) × 20% = 23.
7. Bản quyền: 5% trên phần vượt 20 triệu tính theo hợp đồng, không theo số lần trả: (60 − 20) × 5% = 2.
c) Tổng = 5 + 0,8 + 1,5 + 23 + 2 = 32,3 triệu đồng.
Bán cổ phiếu lỗ vẫn nộp thuế vì thuế chuyển nhượng chứng khoán tính bằng 0,1% giá chuyển nhượng từng lần, không phụ thuộc lãi hay lỗ.
""","Điều 4, 12–19 Luật Thuế TNCN 109/2025/QH15 (VBHN 112); NĐ 253/2026/NĐ-CP")

E("tv-tncn-05","tncn","Xác định cư trú và thuế TNCN của chuyên gia nước ngoài",35,"""
Ông Sato (quốc tịch Nhật) lần đầu đến Việt Nam ngày 10/3/2026 làm việc cho Công ty V, rời Việt Nam ngày 31/8/2026 và không quay lại. Ông thuê nhà ở với hợp đồng 150 ngày. Thu nhập cho thời gian làm việc tại Việt Nam: Công ty V trả 440; công ty mẹ tại Nhật trả thẳng vào tài khoản của ông 200.
""",["a) Tính số ngày có mặt và xác định ông Sato là cá nhân cư trú hay không cư trú năm 2026.","b) Tính thuế TNCN phải nộp. Khoản do công ty mẹ tại Nhật trả có chịu thuế tại Việt Nam không?","c) Giả sử ông ở đến hết ngày 30/9/2026 và tổng thu nhập chịu thuế năm là 800, không có người phụ thuộc, không đóng bảo hiểm, đề cho giảm trừ bản thân đủ 12 tháng. Xác định lại tình trạng cư trú và tính thuế.","d) Nêu khác nhau cơ bản về nghĩa vụ thuế giữa cá nhân cư trú và không cư trú."],[
(0,"Số ngày: 22 + 30 + 31 + 30 + 31 + 31 = 175 ngày, ngày đến và ngày đi mỗi ngày tính 1",.5,175),
(0,"Dưới 183 ngày, hợp đồng thuê nhà dưới 183 ngày: không cư trú",.5,["183","không cư trú"]),
(1,"Khoản công ty mẹ trả vẫn chịu thuế vì phát sinh từ công việc tại Việt Nam, không phân biệt nơi trả",.5,"không phân biệt|phát sinh tại việt nam"),
(1,"Thuế: (440 + 200) × 20% = 128, không giảm trừ gia cảnh",.5,128),
(2,"175 + 30 = 205 ngày, là cá nhân cư trú",.4,205),
(2,"Thu nhập tính thuế: 800 − 186 = 614",.3,614),
(2,"Thuế theo biểu năm: 6 + 24 + 254 × 20% = 80,8",.5,80.8),
(3,"Cư trú: thu nhập toàn cầu, giảm trừ, biểu lũy tiến; không cư trú: chỉ thu nhập tại Việt Nam, 20%, không giảm trừ",.5,["toàn cầu|trong và ngoài","lũy tiến"])],"""
a) Ngày đến và ngày đi mỗi ngày tính 01 ngày. Tháng 3: 22 ngày (10–31/3); tháng 4: 30; tháng 5: 31; tháng 6: 30; tháng 7: 31; tháng 8: 31. Tổng 175 ngày.
Ông Sato có mặt dưới 183 ngày, hợp đồng thuê nhà 150 ngày (dưới 183 ngày) nên không có nơi ở thường xuyên. Ông là cá nhân không cư trú.
b) Cá nhân không cư trú chịu thuế với thu nhập phát sinh tại Việt Nam, không phân biệt nơi trả và nơi nhận. Khoản 200 do công ty mẹ trả cho công việc tại Việt Nam cũng chịu thuế.
Thuế = (440 + 200) × 20% = 128 triệu đồng, không được giảm trừ gia cảnh.
c) Ở đến 30/9/2026: 175 + 30 = 205 ngày, từ 183 ngày trở lên nên là cá nhân cư trú.
Thu nhập tính thuế = 800 − 186 = 614. Biểu năm: 120 × 5% = 6; 240 × 10% = 24; phần trên 360 đến 720: 254 × 20% = 50,8. Thuế = 80,8 triệu đồng.
d) Cá nhân cư trú chịu thuế trên thu nhập toàn cầu, được giảm trừ gia cảnh và các khoản giảm trừ, tiền lương tính theo biểu lũy tiến 5 bậc, quyết toán năm. Cá nhân không cư trú chỉ chịu thuế với thu nhập phát sinh tại Việt Nam, tiền lương tính 20% toàn phần, không giảm trừ.
""","Điều 4, 50 NĐ 253/2026/NĐ-CP; Luật Thuế TNCN 109/2025/QH15 (VBHN 112)")

# ===================== HỘ KINH DOANH =====================
E("tv-hkd-02","hkd","Hộ kinh doanh hai ngành: chọn cách tính có lợi",40,"""
Hộ kinh doanh bà Hoa năm 2026 có doanh thu bán tạp hóa 1.200 và doanh thu quán ăn 1.000. Chi phí hợp lệ của cả hai hoạt động là 1.950. Hộ có đủ hóa đơn, chứng từ, sổ sách.
Tỷ lệ trên doanh thu: bán hàng hóa GTGT 1%, TNCN 0,5%; ăn uống GTGT 3%, TNCN 1,5%.
""",["a) Hộ có phải nộp thuế không? Tính thuế GTGT năm 2026.","b) Tính thuế TNCN theo tỷ lệ % doanh thu, chọn cách trừ 1 tỷ đồng có lợi nhất.","c) Tính thuế TNCN theo phương pháp doanh thu trừ chi phí. Hộ nên chọn phương pháp nào?","d) Tính tổng số thuế phải nộp theo phương án có lợi, có xét giảm thuế năm 2026. Nêu nghĩa vụ hóa đơn và kỳ khai."],[
(0,"Tổng doanh thu 2.200, trên 1 tỷ nên phải nộp thuế",.4,2200),
(0,"GTGT trên toàn bộ doanh thu: 12 + 30 = 42",.5,42),
(1,"Trừ 1 tỷ vào ngành ăn uống (tỷ lệ cao): TNCN = 1.200 × 0,5% = 6",.6,6),
(1,"So sánh: trừ vào tạp hóa thì TNCN = 1 + 15 = 16, cao hơn",.4,16),
(2,"(2.200 − 1.950) × 15% = 37,5",.5,37.5),
(2,"Chọn phương pháp tỷ lệ % vì thuế thấp hơn",.3,"tỷ lệ"),
(3,"Giảm 30% TNCN vì doanh thu không quá 10 tỷ: còn 4,2; GTGT không giảm",.5,4.2),
(3,"Tổng: 42 + 4,2 = 46,2",.3,46.2),
(3,"Hóa đơn điện tử có mã hoặc từ máy tính tiền; khai theo quý",.4,["hóa đơn điện tử|máy tính tiền","quý"])],"""
a) Tổng doanh thu = 1.200 + 1.000 = 2.200, trên 1 tỷ đồng nên phải nộp GTGT và TNCN.
GTGT tính trên toàn bộ doanh thu từng ngành: 1.200 × 1% + 1.000 × 3% = 12 + 30 = 42.
b) TNCN tính trên phần vượt 1 tỷ; mức 1 tỷ trừ một lần và hộ được chọn ngành để trừ.
Trừ vào ăn uống: tạp hóa 1.200 × 0,5% = 6; ăn uống (1.000 − 1.000) × 1,5% = 0. Tổng 6.
Trừ vào tạp hóa: (1.200 − 1.000) × 0,5% = 1; ăn uống 1.000 × 1,5% = 15. Tổng 16.
Chọn trừ vào ngành ăn uống vì tỷ lệ cao hơn: TNCN = 6.
c) Doanh thu trên 1 đến 3 tỷ được chọn 15% × (doanh thu − chi phí) = (2.200 − 1.950) × 15% = 37,5. Hộ nên chọn phương pháp tỷ lệ % doanh thu vì chỉ phải nộp 6.
d) Doanh thu năm không quá 10 tỷ nên được giảm 30% thuế TNCN: 6 × 70% = 4,2. GTGT không được giảm.
Tổng phải nộp = 42 + 4,2 = 46,2 triệu đồng.
Hộ phải dùng hóa đơn điện tử có mã hoặc khởi tạo từ máy tính tiền; khai thuế theo quý.
""","Điều 7 Luật Thuế TNCN 109/2025/QH15; NĐ 68/2026/NĐ-CP (VBHN 25/2026); NĐ 398/2026/NĐ-CP; Luật Thuế GTGT")

E("tv-hkd-03","hkd","Hộ kinh doanh doanh thu trên 3 tỷ tính thuế theo thu nhập",40,"""
Hộ kinh doanh ông Nam bán vật liệu xây dựng, doanh thu năm 2026 là 8.000. Chi phí ghi sổ 7.400, trong đó: 100 mua hàng một lần có hóa đơn nhưng trả tiền mặt; 60 không có hóa đơn, chứng từ. Tỷ lệ GTGT của hoạt động bán hàng hóa 1%, tỷ lệ TNCN 0,5%.
""",["a) Hộ phải tính thuế TNCN theo phương pháp nào trong năm 2026? Vì sao?","b) Xác định chi phí được trừ, giải thích.","c) Tính thuế GTGT, thuế TNCN phải nộp sau khi giảm (nếu có) và tổng thuế năm 2026.","d) Năm 2027 doanh thu và chi phí như năm 2026. Theo Luật 33/2026/QH16 hộ có lựa chọn nào, chọn cách nào có lợi hơn (vẫn xét giảm 30%)?","e) Nêu kỳ khai và hạn quyết toán TNCN năm 2026."],[
(0,"Doanh thu trên 3 đến 50 tỷ: bắt buộc tính 17% × (doanh thu − chi phí)",.5,"17%"),
(1,"Loại 100 (từ 5 triệu trả tiền mặt) và 60 (không hóa đơn); được trừ 7.240",.6,7240),
(2,"GTGT: 8.000 × 1% = 80",.3,80),
(2,"TNCN: (8.000 − 7.240) × 17% = 129,2",.4,129.2),
(2,"Giảm 30% do doanh thu không quá 10 tỷ: còn 90,44",.4,90.44),
(2,"Tổng: 170,44",.2,170.44),
(3,"Năm 2027 doanh thu không quá 10 tỷ được chọn tỷ lệ %: (8.000 − 1.000) × 0,5% = 35",.5,35),
(3,"Sau giảm 24,5, thấp hơn 90,44 nên chọn tỷ lệ %",.3,24.5),
(4,"Khai theo quý; quyết toán chậm nhất 31/3/2027",.3,["quý","31/3"])],"""
a) Năm 2026, hộ có doanh thu trên 3 đến 50 tỷ đồng phải tính TNCN theo thu nhập: 17% × (doanh thu − chi phí). Chỉ hộ đến 3 tỷ mới được chọn tỷ lệ % doanh thu.
b) Không được trừ: 100 vì khoản chi từ 5 triệu đồng/lần trả tiền mặt; 60 vì không có hóa đơn, chứng từ. Chi phí được trừ = 7.400 − 160 = 7.240.
c) GTGT = 8.000 × 1% = 80.
TNCN = (8.000 − 7.240) × 17% = 760 × 17% = 129,2. Doanh thu không quá 10 tỷ nên giảm 30%: còn 129,2 × 70% = 90,44.
Tổng = 80 + 90,44 = 170,44 triệu đồng.
d) Từ kỳ tính thuế 2027, hộ có doanh thu không quá 10 tỷ được chọn tính theo thu nhập hoặc theo tỷ lệ % trên phần doanh thu vượt 1 tỷ.
Theo tỷ lệ: (8.000 − 1.000) × 0,5% = 35; giảm 30% còn 24,5. Theo thu nhập: 90,44. Chọn tỷ lệ % có lợi hơn 65,94 triệu đồng. GTGT không đổi.
e) Khai theo quý (doanh thu không quá 50 tỷ). Quyết toán TNCN năm 2026 chậm nhất 31/3/2027.
""","Điều 7 Luật Thuế TNCN 109/2025/QH15; NĐ 68/2026/NĐ-CP (VBHN 25/2026); NĐ 398/2026/NĐ-CP; Luật 33/2026/QH16")

E("tv-hkd-04","hkd","Cá nhân cho thuê nhà",30,"""
Ông Phúc năm 2026 cho thuê 2 căn nhà cho hộ gia đình và công ty: căn 1 thu 900, căn 2 thu 480 (tiền thuê cả năm). Ông trực tiếp khai thuế. Tỷ lệ GTGT 5%, TNCN 5%.
""",["a) Tính thuế GTGT và TNCN năm 2026, có xét giảm thuế.","b) Ông Phúc có được chọn tính theo doanh thu trừ chi phí sửa nhà, lãi vay không?","c) Nêu nghĩa vụ hóa đơn và thời hạn khai thuế.","d) Nếu ông chỉ cho thuê căn 1 thì nghĩa vụ thế nào?"],[
(0,"Tổng doanh thu 1.380 trên 1 tỷ, cộng tất cả hợp đồng thuê",.4,1380),
(0,"GTGT: 1.380 × 5% = 69 trên toàn bộ doanh thu",.4,69),
(0,"TNCN: (1.380 − 1.000) × 5% = 19",.4,19),
(0,"Giảm 30%: còn 13,3; tổng 82,3",.4,82.3),
(1,"Không: cho thuê bất động sản chỉ tính theo tỷ lệ trên doanh thu vượt 1 tỷ",.4,"không"),
(2,"Dùng hóa đơn điện tử vì doanh thu trên 1 tỷ",.3,"hóa đơn"),
(2,"Khai 2 lần/năm (31/7 và 31/01) hoặc 1 lần (31/01 năm sau)",.4,"31/01|31/1"),
(3,"Doanh thu 900, không quá 1 tỷ: không nộp GTGT, TNCN; vẫn thông báo doanh thu chậm nhất 31/01/2027",.5,"thông báo")],"""
a) Doanh thu cho thuê của mọi hợp đồng = 900 + 480 = 1.380, trên 1 tỷ đồng.
GTGT = 1.380 × 5% = 69 (trên toàn bộ doanh thu).
TNCN = (1.380 − 1.000) × 5% = 19; doanh thu không quá 10 tỷ nên giảm 30%: còn 13,3.
Tổng = 69 + 13,3 = 82,3 triệu đồng.
b) Không. Cho thuê bất động sản tính TNCN 5% trên phần doanh thu vượt 1 tỷ, không áp dụng cách tính doanh thu trừ chi phí.
c) Doanh thu trên 1 tỷ đồng nên phải sử dụng hóa đơn điện tử. Tự khai 2 lần trong năm (chậm nhất 31/7 và 31/01 năm sau) hoặc 1 lần (chậm nhất 31/01 năm sau).
d) Doanh thu 900 không vượt 1 tỷ: không chịu GTGT, không phải nộp TNCN, nhưng vẫn phải thông báo doanh thu chậm nhất 31/01/2027.
""","Điều 7 Luật Thuế TNCN 109/2025/QH15; NĐ 68/2026/NĐ-CP (VBHN 25/2026); NĐ 398/2026/NĐ-CP")

E("tv-hkd-05","hkd","Chính sách thuế hộ kinh doanh từ 2026: trình bày và tư vấn",35,"""
Chị Mai mở cửa hàng quần áo từ tháng 3/2026, bán tại cửa hàng và trên một sàn thương mại điện tử có chức năng thanh toán. Doanh thu lũy kế đến hết tháng 6 là 600; đến hết tháng 9 là 1.150; cả năm dự kiến 1.700, trong đó qua sàn 500.
""",["a) Trình bày nghĩa vụ GTGT, TNCN của hộ kinh doanh theo 4 mức doanh thu: đến 1 tỷ; trên 1 đến 3 tỷ; trên 3 đến 50 tỷ; trên 50 tỷ.","b) Chị Mai phải thông báo doanh thu, bắt đầu khai nộp thuế và dùng hóa đơn điện tử từ khi nào?","c) Phần doanh thu qua sàn do ai khai, nộp thuế?","d) Nếu chị Mai chuyển lên doanh nghiệp nhỏ thì có ưu đãi TNDN gì, điều kiện ra sao?"],[
(0,"Đến 1 tỷ: không chịu GTGT, không nộp TNCN, chỉ thông báo doanh thu",.4,["1 tỷ|01 tỷ","thông báo"]),
(0,"Trên 1 đến 3 tỷ: GTGT trên toàn bộ doanh thu; TNCN chọn tỷ lệ % phần vượt hoặc 15% thu nhập",.5,["15%","toàn bộ"]),
(0,"Trên 3 đến 50 tỷ: 17% thu nhập; trên 50 tỷ: 20% thu nhập",.4,["17%","20%"]),
(1,"Mới kinh doanh 6 tháng đầu năm: thông báo lần 1 chậm nhất 31/7/2026",.3,"31/7"),
(1,"Vượt 1 tỷ trong quý 3 nên khai, nộp thuế từ quý 3/2026",.4,"quý 3|quý iii"),
(1,"Đăng ký hóa đơn điện tử trong 30 ngày từ ngày cuối kỳ tính thuế có doanh thu vượt",.3,"30 ngày"),
(2,"Sàn có chức năng thanh toán khấu trừ, nộp thay; phần bán tại cửa hàng chị Mai tự khai",.5,["sàn","nộp thay|khấu trừ"]),
(3,"Miễn TNDN 02 năm liên tục từ khi có thu nhập chịu thuế; hộ phải hoạt động liên tục ít nhất 12 tháng",.5,["02 năm|2 năm|hai năm","12 tháng"])],"""
a) Từ 01/01/2026 bỏ thuế khoán, hộ kinh doanh tự khai, tự nộp:
– Đến 1 tỷ đồng/năm: không chịu GTGT, không nộp TNCN; thông báo doanh thu chậm nhất 31/01 năm sau.
– Trên 1 đến 3 tỷ: GTGT theo tỷ lệ % trên toàn bộ doanh thu; TNCN chọn tỷ lệ % trên phần vượt 1 tỷ hoặc 15% × (doanh thu − chi phí).
– Trên 3 đến 50 tỷ: GTGT như trên; TNCN 17% × (doanh thu − chi phí); khai quý.
– Trên 50 tỷ: TNCN 20% × (doanh thu − chi phí); khai tháng.
Từ kỳ 2027, mức được chọn cách tính theo tỷ lệ % nâng lên 10 tỷ đồng. Lệ phí môn bài đã bỏ.
b) Mới kinh doanh trong 6 tháng đầu năm, doanh thu chưa quá 1 tỷ: thông báo doanh thu lần 1 chậm nhất 31/7/2026. Doanh thu lũy kế vượt 1 tỷ trong quý 3 nên khai, nộp thuế từ quý 3/2026. Đăng ký dùng hóa đơn điện tử trong 30 ngày từ ngày cuối kỳ tính thuế có doanh thu lũy kế vượt 1 tỷ.
c) Sàn có chức năng thanh toán nên tổ chức quản lý sàn khấu trừ, nộp thay thuế cho giao dịch trên sàn. Doanh thu tại cửa hàng chị Mai tự khai, tự nộp.
d) Doanh nghiệp nhỏ thành lập từ hộ kinh doanh được miễn thuế TNDN 02 năm liên tục kể từ khi có thu nhập chịu thuế, với điều kiện hộ đã hoạt động liên tục ít nhất 12 tháng trước khi chuyển. Chị Mai mở từ tháng 3/2026 nên sớm nhất từ tháng 3/2027 mới đủ điều kiện về thời gian.
""","Luật QLT 108/2025/QH15 (Điều 13); NĐ 68/2026/NĐ-CP (VBHN 25/2026); Điều 7 Luật Thuế TNCN 109/2025; NĐ 320/2025/NĐ-CP; Luật 33/2026/QH16")

# ===================== NHÀ THẦU =====================
E("tv-ntnn-01","ntnn","Hợp đồng net: dịch vụ tư vấn và bản quyền phần mềm",35,"""
Công ty X (nộp GTGT theo phương pháp khấu trừ) ký 2 hợp đồng với công ty nước ngoài không có cơ sở thường trú, nộp thuế theo phương pháp trực tiếp, giá net (nhà thầu nhận đủ, Công ty X chịu thuế):
1. Dịch vụ tư vấn thực hiện tại Việt Nam: 1.900. Tỷ lệ GTGT 5%, TNDN 5%.
2. Bản quyền phần mềm: 900. Không chịu GTGT, tỷ lệ TNDN 10%.
Thanh toán cả hai ngày 06/10/2026.
""",["a) Vì sao phải quy đổi doanh thu? Viết công thức quy đổi.","b) Tính thuế TNDN và GTGT nộp thay của từng hợp đồng, tổng cộng.","c) Hạn khai, nộp thuế.","d) Công ty X xử lý số GTGT và TNDN đã nộp thay thế nào?"],[
(0,"Giá net chưa gồm thuế nên quy về doanh thu có thuế: DT tính TNDN = giá net/(1 − tỷ lệ TNDN)",.5,"1 -|1 −|1-|(1"),
(0,"DT tính GTGT = DT tính TNDN/(1 − tỷ lệ GTGT)",.3,"gtgt"),
(1,"Tư vấn: DT tính TNDN 2.000; TNDN 100",.5,[2000,100]),
(1,"Tư vấn: DT tính GTGT 2.105,263; GTGT 105,263",.5,"105,26"),
(1,"Bản quyền: DT 1.000; TNDN 100; GTGT 0",.4,1000),
(1,"Tổng nộp thay: 305,263",.3,"305,26"),
(2,"Khai theo lần phát sinh: trong 10 ngày, chậm nhất 16/10/2026",.4,"16/10"),
(3,"GTGT nộp thay được khấu trừ đầu vào theo chứng từ nộp thuế",.3,"khấu trừ"),
(3,"TNDN nộp thay tính vào chi phí được trừ do hợp đồng quy định giá net",.4,"chi phí")],"""
a) Giá net là số tiền nhà thầu thực nhận, chưa gồm thuế. Thuế phải tính trên doanh thu đã gồm thuế nên phải quy đổi:
Doanh thu tính TNDN = giá net / (1 − tỷ lệ TNDN).
Doanh thu tính GTGT = doanh thu đã gồm TNDN / (1 − tỷ lệ GTGT).
b) Hợp đồng 1: doanh thu tính TNDN = 1.900 / 0,95 = 2.000; TNDN = 100. Doanh thu tính GTGT = 2.000 / 0,95 = 2.105,263; GTGT = 105,263.
Hợp đồng 2: doanh thu tính TNDN = 900 / 0,9 = 1.000; TNDN = 100; GTGT = 0.
Tổng nộp thay = 100 + 105,263 + 100 = 305,263 triệu đồng.
c) Khai theo từng lần thanh toán: chậm nhất ngày thứ 10 kể từ ngày phát sinh nghĩa vụ, tức 16/10/2026.
d) GTGT 105,263 được khấu trừ đầu vào theo chứng từ nộp thuế nếu dịch vụ phục vụ hoạt động chịu thuế. TNDN 200 tính vào chi phí được trừ vì hợp đồng thỏa thuận giá không gồm thuế TNDN.
""","Điều 7 TT 20/2026/TT-BTC; Điều 9 TT 69/2025/TT-BTC; NĐ 320/2025/NĐ-CP; NĐ 252/2026/NĐ-CP")

E("tv-ntnn-02","ntnn","Hợp đồng cung cấp máy móc kèm lắp đặt, hướng dẫn vận hành",40,"""
Công ty Y nhập dây chuyền của nhà thầu nước ngoài (nộp thuế theo phương pháp trực tiếp). Giá hợp đồng đã gồm TNDN, chưa gồm GTGT, tách riêng: máy móc 5.000 (đã nộp GTGT khâu nhập khẩu, đề không yêu cầu tính GTGT nhà thầu với phần máy); lắp đặt tại Việt Nam, không bao thầu nguyên vật liệu 1.000; hướng dẫn vận hành tại Việt Nam 400.
Tỷ lệ TNDN: hàng hóa 1%, lắp đặt 2%, dịch vụ 5%. Tỷ lệ GTGT: lắp đặt không bao thầu và dịch vụ 5%.
""",["a) Tính thuế TNDN nhà thầu của từng phần và tổng cộng.","b) Tính thuế GTGT nhà thầu của phần lắp đặt và hướng dẫn vận hành.","c) Nếu hợp đồng không tách riêng giá trị, tỷ lệ TNDN chung 2% trên 6.400 thì thuế TNDN là bao nhiêu? Nhận xét.","d) Nếu nhà thầu chỉ giao máy tại cửa khẩu, không kèm dịch vụ nào thì có phải nộp thuế nhà thầu không?"],[
(0,"Máy móc: 5.000 × 1% = 50",.4,50),
(0,"Lắp đặt 1.000 × 2% = 20; hướng dẫn 400 × 5% = 20",.5,20),
(0,"Tổng TNDN: 90",.3,90),
(1,"Lắp đặt: 1.000/0,95 × 5% = 52,632",.5,"52,63"),
(1,"Hướng dẫn: 400/0,95 × 5% = 21,053; tổng 73,684",.5,"73,68"),
(2,"6.400 × 2% = 128, cao hơn 90: nên tách riêng giá trị trong hợp đồng",.5,[128,"tách"]),
(3,"Không thuộc đối tượng áp dụng vì giao tại cửa khẩu, không kèm dịch vụ tại Việt Nam",.4,"không")],"""
a) Giá đã gồm TNDN, chưa gồm GTGT nên là doanh thu tính TNDN.
Máy móc: 5.000 × 1% = 50. Lắp đặt: 1.000 × 2% = 20. Hướng dẫn vận hành: 400 × 5% = 20. Tổng TNDN = 90 triệu đồng.
b) Giá chưa gồm GTGT nên quy đổi: doanh thu tính GTGT = giá / (1 − 5%).
Lắp đặt: 1.000 / 0,95 = 1.052,632; GTGT = 52,632. Hướng dẫn: 400 / 0,95 = 421,053; GTGT = 21,053. Tổng GTGT = 73,684 triệu đồng.
c) Không tách riêng: 6.400 × 2% = 128 triệu đồng, cao hơn 38 triệu so với tách riêng. Nên ghi rõ giá trị từng phần trong hợp đồng để áp dụng đúng tỷ lệ từng hoạt động.
d) Không. Hàng hóa giao tại cửa khẩu, không kèm dịch vụ thực hiện tại Việt Nam thì không thuộc đối tượng áp dụng thuế nhà thầu; Công ty Y chỉ nộp thuế nhập khẩu, GTGT khâu nhập khẩu.
""","Khoản 3 Điều 12 NĐ 320/2025/NĐ-CP; TT 20/2026/TT-BTC; Điều 9 TT 69/2025/TT-BTC")

E("tv-ntnn-03","ntnn","Lãi vay, thuê thiết bị và chi phí trả thay",35,"""
Năm 2026 Công ty Z có các hợp đồng với tổ chức nước ngoài nộp thuế theo phương pháp trực tiếp:
1. Vay 10.000, lãi suất 6%/năm, vay cả năm. Hợp đồng ghi lãi đã gồm thuế, bên vay khấu trừ thuế trước khi trả.
2. Thuê máy thi công, giá net cả kỳ 475. Tỷ lệ GTGT 5%, TNDN 5%.
3. Thuê chuyên gia tư vấn, giá net 380; ngoài ra theo hợp đồng Công ty Z trả thay nhà thầu vé máy bay, khách sạn 95. Tỷ lệ GTGT 5%, TNDN 5%.
""",["a) Tính thuế nhà thầu của khoản lãi vay và số tiền thực trả. Nếu hợp đồng ghi lãi net thì thuế là bao nhiêu?","b) Tính thuế nhà thầu của hợp đồng thuê máy.","c) Tính thuế nhà thầu của hợp đồng tư vấn. Vì sao phải cộng khoản trả thay?"],[
(0,"Lãi 600; không chịu GTGT (cấp tín dụng); TNDN 5% = 30",.5,[600,30]),
(0,"Thực trả bên cho vay: 570",.3,570),
(0,"Lãi net: 600/0,95 × 5% = 31,579",.4,"31,57|31,58"),
(1,"DT tính TNDN 500; TNDN 25",.4,25),
(1,"DT tính GTGT 526,316; GTGT 26,316",.4,"26,31|26,32"),
(2,"Doanh thu gồm cả chi phí bên Việt Nam trả thay: 380 + 95 = 475",.5,[475,"trả thay|trả hộ"]),
(2,"TNDN 25; GTGT 26,316; tổng 51,316",.4,"51,31|51,32")],"""
a) Tiền lãi = 10.000 × 6% = 600. Cấp tín dụng không chịu GTGT. TNDN = 600 × 5% = 30. Thực trả = 600 − 30 = 570.
Nếu lãi net: doanh thu tính thuế = 600 / 0,95 = 631,579; TNDN = 31,579 triệu đồng, Công ty Z chịu và tính vào chi phí được trừ.
b) Doanh thu tính TNDN = 475 / 0,95 = 500; TNDN = 25. Doanh thu tính GTGT = 500 / 0,95 = 526,316; GTGT = 26,316.
c) Doanh thu tính thuế là toàn bộ doanh thu nhà thầu nhận được, kể cả chi phí bên Việt Nam trả thay nhà thầu. Doanh thu net = 380 + 95 = 475.
TNDN = 475 / 0,95 × 5% = 25. GTGT = 500 / 0,95 × 5% = 26,316. Tổng = 51,316 triệu đồng.
""","Điều 7 TT 20/2026/TT-BTC; Điều 9 TT 69/2025/TT-BTC; NĐ 320/2025/NĐ-CP")

E("tv-ntnn-04","ntnn","Đối tượng áp dụng thuế nhà thầu: xét tình huống",30,"""
Công ty A1 tại Hải Phòng trả tiền cho các tổ chức nước ngoài không có cơ sở thường trú:
1. Mua nguyên liệu giao tại cảng Hải Phòng, không kèm dịch vụ.
2. Thuê công ty Trung Quốc sửa chữa một thiết bị gửi sang Trung Quốc, sửa xong gửi về.
3. Thuê công ty Singapore đào tạo trực tuyến cho nhân viên.
4. Trả phí bản quyền nhãn hiệu.
5. Thuê luật sư Mỹ đại diện tại tòa án Mỹ, dịch vụ tiêu dùng ngoài Việt Nam.
""",["a) Thuế nhà thầu là gì, gồm những sắc thuế nào, ai có trách nhiệm khai nộp?","b) Xét từng khoản: có chịu thuế nhà thầu không, vì sao?","c) Nêu các văn bản đang điều chỉnh thuế nhà thầu từ 01/7/2026."],[
(0,"Nghĩa vụ thuế của tổ chức, cá nhân nước ngoài có thu nhập phát sinh tại Việt Nam; gồm GTGT và TNDN (cá nhân: TNCN)",.5,["gtgt","tndn"]),
(0,"Bên Việt Nam khấu trừ, nộp thay khi nhà thầu nộp theo phương pháp trực tiếp",.4,"nộp thay|khấu trừ"),
(1,"1: không áp dụng, giao tại cửa khẩu, không kèm dịch vụ",.4,"cửa khẩu"),
(1,"2: không áp dụng, sửa chữa thực hiện ở nước ngoài",.4,"ở nước ngoài|tại nước ngoài|ngoài việt nam"),
(1,"3: có, đào tạo trực tuyến là ngoại lệ vẫn chịu thuế",.4,"trực tuyến"),
(1,"4: có, tiền bản quyền, TNDN 10%",.4,"10%"),
(1,"5: không, dịch vụ cung cấp và tiêu dùng ngoài Việt Nam",.3,"tiêu dùng"),
(2,"TT 20/2026 (TNDN), TT 69/2025 (GTGT), TT 89/2026 (khai nộp); TT 103/2014 hết hiệu lực",.5,["20/2026","69/2025","89/2026"])],"""
a) Thuế nhà thầu là cách gọi nghĩa vụ thuế của tổ chức, cá nhân nước ngoài kinh doanh hoặc có thu nhập phát sinh tại Việt Nam trên cơ sở hợp đồng với bên Việt Nam. Tổ chức nộp GTGT và TNDN; cá nhân nộp GTGT và TNCN. Khi nhà thầu nộp theo phương pháp trực tiếp, bên Việt Nam khấu trừ, khai và nộp thay trước khi thanh toán.
b) 1. Không áp dụng: hàng hóa giao tại cửa khẩu, không kèm dịch vụ tại Việt Nam.
2. Không áp dụng: dịch vụ sửa chữa thiết bị thực hiện ở nước ngoài.
3. Có áp dụng: đào tạo trực tuyến là ngoại lệ, vẫn chịu thuế (TNDN dịch vụ 5%).
4. Có áp dụng: tiền bản quyền, TNDN 10%.
5. Không áp dụng: dịch vụ được cung cấp và tiêu dùng ngoài Việt Nam.
c) TNDN: khoản 3 Điều 12 NĐ 320/2025 và TT 20/2026/TT-BTC. GTGT: Luật Thuế GTGT và TT 69/2025/TT-BTC. Khai, nộp: NĐ 252/2026 và TT 89/2026/TT-BTC. TT 103/2014/TT-BTC đã hết hiệu lực từ 01/7/2026.
""","TT 20/2026/TT-BTC; TT 69/2025/TT-BTC; TT 89/2026/TT-BTC; NĐ 320/2025/NĐ-CP",unit="")

E("tv-ntnn-05","ntnn","Phí quản lý khách sạn và chuyển nhượng vốn của tổ chức nước ngoài",35,"""
1. Công ty B1 thuê tập đoàn nước ngoài quản lý khách sạn, phí net 1.710. Tỷ lệ GTGT 5%, TNDN 10%. Công ty trả phí 3 lần trong tháng 11/2026 và đăng ký khai thuế theo tháng.
2. Công ty nước ngoài C1 (không có cơ sở thường trú) chuyển nhượng phần vốn tại Công ty B1: giá chuyển nhượng 20.000, giá vốn 18.500.
""",["a) Tính thuế nhà thầu của phí quản lý khách sạn, hạn khai nộp.","b) Tính thuế TNDN của C1 theo quy định mới. So sánh với cách tính cũ 20% trên lãi.","c) Tổng chi phí Công ty B1 ghi nhận cho dịch vụ quản lý (không gồm GTGT được khấu trừ) là bao nhiêu?"],[
(0,"DT tính TNDN: 1.710/0,9 = 1.900; TNDN 190",.5,190),
(0,"DT tính GTGT: 1.900/0,95 = 2.000; GTGT 100",.5,[2000,100]),
(0,"Khai theo tháng: chậm nhất 20/12/2026 (Chủ nhật, lùi sang 21/12)",.4,"20/12|21/12"),
(1,"TNDN: 20.000 × 2% = 400 trên doanh thu",.5,400),
(1,"Cách cũ: (20.000 − 18.500) × 20% = 300; cách mới không phụ thuộc lãi lỗ",.5,300),
(2,"Chi phí: 1.710 + 190 = 1.900",.4,1900)],"""
a) Dịch vụ quản lý khách sạn áp dụng TNDN 10%.
Doanh thu tính TNDN = 1.710 / (1 − 10%) = 1.900; TNDN = 190.
Doanh thu tính GTGT = 1.900 / (1 − 5%) = 2.000; GTGT = 100. Tổng nộp thay 290 triệu đồng.
Trả nhiều lần trong tháng, đăng ký khai theo tháng: chậm nhất ngày 20 tháng sau. Ngày 20/12/2026 là Chủ nhật nên hạn lùi sang thứ Hai 21/12/2026.
b) Doanh nghiệp nước ngoài không có cơ sở thường trú chuyển nhượng vốn nộp TNDN 2% trên doanh thu: 20.000 × 2% = 400 triệu đồng.
Cách tính cũ: (20.000 − 18.500) × 20% = 300 triệu đồng. Quy định mới không phụ thuộc lãi hay lỗ; chuyển nhượng lỗ vẫn phải nộp.
c) Chi phí = 1.710 + 190 TNDN nộp thay = 1.900 triệu đồng; GTGT 100 được khấu trừ đầu vào.
""","Khoản 3 Điều 12 NĐ 320/2025/NĐ-CP; TT 20/2026/TT-BTC; TT 69/2025/TT-BTC; NĐ 252/2026/NĐ-CP")

# ===================== TTĐB, BVMT, TÀI NGUYÊN =====================
E("tv-khac-03","khac","Nhập khẩu rượu: thuế khâu nhập khẩu và khâu bán ra",45,"""
Tháng 10/2026, Công ty D1 nhập khẩu 1.000 chai rượu 40 độ, giá CIF 0,5/chai. Thuế suất nhập khẩu 50%, TTĐB 65%, GTGT 10%. Trong tháng bán trong nước 800 chai, giá bán chưa có GTGT (đã gồm TTĐB) 2,31/chai. Công ty đã nộp đủ thuế khâu nhập khẩu.
""",["a) Tính thuế nhập khẩu, TTĐB, GTGT khâu nhập khẩu. Giải thích thứ tự tính.","b) Tính thuế TTĐB phải nộp khâu bán ra sau khi trừ TTĐB đã nộp khâu nhập khẩu tương ứng.","c) Tính thuế GTGT phải nộp trong tháng.","d) Vì sao chỉ được khấu trừ TTĐB của 800 chai nhưng được khấu trừ toàn bộ GTGT khâu nhập khẩu?"],[
(0,"Thuế NK: 500 × 50% = 250",.3,250),
(0,"TTĐB: (500 + 250) × 65% = 487,5",.4,487.5),
(0,"GTGT: (750 + 487,5) × 10% = 123,75",.4,123.75),
(0,"Thứ tự NK, TTĐB, GTGT; thuế trước nằm trong giá tính thuế sau",.3,"giá tính thuế|thứ tự|cộng"),
(1,"Giá tính TTĐB: 1.848/1,65 = 1.120; TTĐB bán ra 728",.5,728),
(1,"Khấu trừ 487,5 × 800/1.000 = 390; phải nộp 338",.5,[390,338]),
(2,"GTGT đầu ra 184,8; phải nộp 184,8 − 123,75 = 61,05",.5,61.05),
(3,"TTĐB khấu trừ theo số hàng đã tiêu thụ; GTGT khấu trừ theo kỳ phát sinh, không phụ thuộc hàng đã bán hay tồn kho",.4,["đã bán|tiêu thụ|bán ra","tồn kho|kỳ|phát sinh"])],"""
a) Giá CIF = 1.000 × 0,5 = 500.
Thuế nhập khẩu = 500 × 50% = 250.
TTĐB = (500 + 250) × 65% = 487,5.
GTGT = (500 + 250 + 487,5) × 10% = 123,75.
Tính theo thứ tự nhập khẩu, TTĐB, GTGT vì giá tính thuế của thuế sau gồm cả thuế trước.
b) Doanh thu chưa GTGT = 800 × 2,31 = 1.848. Giá tính TTĐB = 1.848 / (1 + 65%) = 1.120. TTĐB bán ra = 728.
TTĐB khâu nhập khẩu tương ứng 800 chai = 487,5 × 800 / 1.000 = 390. TTĐB phải nộp = 728 − 390 = 338 triệu đồng.
c) GTGT đầu ra = 1.848 × 10% = 184,8. GTGT phải nộp = 184,8 − 123,75 = 61,05 triệu đồng.
d) TTĐB chỉ khấu trừ phần đã nộp tương ứng với số hàng đã tiêu thụ. GTGT đầu vào được khấu trừ toàn bộ trong kỳ phát sinh khi đủ điều kiện, không phân biệt hàng đã bán hay còn tồn kho.
""","Luật Thuế TTĐB 66/2025/QH15 (VBHN 111); Luật Thuế GTGT; Luật Thuế XNK 107/2016/QH13")

E("tv-khac-04","khac","Nhập khẩu xăng và khai thác đá: BVMT, TTĐB, tài nguyên",40,"""
1. Công ty E1 nhập khẩu 100.000 lít xăng khoáng (không pha etanol), giá tính thuế nhập khẩu 15.000 đồng/lít. Thuế suất đề cho: nhập khẩu 10%, TTĐB 10%, GTGT 10%; thuế BVMT 2.000 đồng/lít.
2. Công ty F1 khai thác và bán 20.000 m³ đá, giá bán tại mỏ chưa có GTGT 180.000 đồng/m³; giá tính thuế do UBND cấp tỉnh quy định 200.000 đồng/m³; thuế suất thuế tài nguyên 10%.
""",["a) Tính các loại thuế khâu nhập khẩu của lô xăng (triệu đồng).","b) Tính thuế tài nguyên của Công ty F1, giải thích giá tính thuế.","c) So sánh cách tính thuế BVMT với TTĐB. Công ty thương mại mua lại xăng của E1 để bán có nộp thuế BVMT không?"],[
(0,"Thuế NK: 1.500 × 10% = 150",.3,150),
(0,"TTĐB: (1.500 + 150) × 10% = 165",.4,165),
(0,"BVMT: 100.000 × 2.000 đồng = 200",.4,200),
(0,"GTGT: (1.500 + 150 + 165 + 200) × 10% = 201,5",.5,201.5),
(1,"Giá bán 180.000 thấp hơn giá UBND 200.000 nên lấy 200.000",.5,"200.000"),
(1,"Thuế tài nguyên: 20.000 × 200.000 × 10% = 400",.4,400),
(2,"BVMT: mức tuyệt đối trên đơn vị hàng hóa; TTĐB: thuế suất % trên giá tính thuế",.5,["tuyệt đối","thuế suất|%"]),
(2,"Không: BVMT chỉ thu một lần khi nhập khẩu hoặc sản xuất",.3,"một lần")],"""
a) Trị giá = 100.000 × 15.000 = 1.500 triệu đồng.
Thuế nhập khẩu = 1.500 × 10% = 150.
TTĐB = (1.500 + 150) × 10% = 165.
BVMT = 100.000 × 2.000 = 200 triệu đồng.
GTGT = (1.500 + 150 + 165 + 200) × 10% = 201,5. Tổng thuế khâu nhập khẩu = 716,5 triệu đồng.
b) Giá tính thuế tài nguyên là giá bán đơn vị chưa GTGT nhưng không thấp hơn giá do UBND cấp tỉnh quy định. Giá bán 180.000 thấp hơn nên tính theo 200.000 đồng/m³.
Thuế tài nguyên = 20.000 × 200.000 × 10% = 400 triệu đồng.
c) BVMT = số lượng × mức thuế tuyệt đối, không phụ thuộc giá. TTĐB = giá tính thuế × thuế suất %. BVMT thu một lần với hàng hóa sản xuất hoặc nhập khẩu, E1 đã nộp khi nhập khẩu nên bên mua lại không nộp nữa.
""","Luật Thuế BVMT 57/2010/QH12; NQ 109/2025/UBTVQH15; Luật Thuế TTĐB 66/2025; Luật Thuế tài nguyên (VBHN 23)")

E("tv-khac-05","khac","Nhà máy bia và dịch vụ karaoke: thuế TTĐB, GTGT",35,"""
Công ty G1 sản xuất bia và kinh doanh karaoke. Tháng 8/2026:
1. Bán trong nước 20.000 thùng bia, giá bán chưa có GTGT 0,363/thùng, không có thuế BVMT.
2. Trực tiếp xuất khẩu 5.000 thùng, đủ hồ sơ.
3. Biếu đối tác 100 thùng cùng loại.
4. Doanh thu karaoke chưa có GTGT (đã gồm TTĐB): 1.300.
Thuế suất TTĐB: bia 65%, karaoke 30%. Thuế suất GTGT 10%.
""",["a) Tính giá tính thuế TTĐB một thùng bia và tổng thuế TTĐB của bia. Giải thích hàng xuất khẩu, hàng biếu.","b) Tính thuế TTĐB của dịch vụ karaoke.","c) Tính tổng thuế TTĐB và thuế GTGT đầu ra trong tháng.","d) Thuế suất TTĐB của bia năm 2027 thay đổi thế nào?"],[
(0,"Giá tính TTĐB: 0,363/1,65 = 0,22/thùng",.4,.22),
(0,"Xuất khẩu trực tiếp không chịu TTĐB; hàng biếu tính như hàng bán cùng loại",.5,["không chịu","cùng loại|biếu"]),
(0,"TTĐB bia: 20.100 × 0,22 × 65% = 2.874,3",.5,2874.3),
(1,"Karaoke: 1.300/1,3 = 1.000; TTĐB 300",.5,300),
(2,"Tổng TTĐB: 3.174,3",.3,3174.3),
(2,"GTGT đầu ra: 729,63 + 130 = 859,63 (xuất khẩu 0%)",.5,859.63),
(3,"Tăng lên 70% từ 01/01/2027",.3,"70%")],"""
a) Giá tính thuế TTĐB = giá bán chưa GTGT / (1 + thuế suất TTĐB) = 0,363 / 1,65 = 0,22 triệu đồng/thùng.
Bia trực tiếp xuất khẩu không chịu TTĐB. Bia biếu tặng tính thuế theo giá của hàng cùng loại.
Số thùng chịu thuế = 20.000 + 100 = 20.100. TTĐB = 20.100 × 0,22 × 65% = 2.874,3 triệu đồng.
b) Giá tính thuế = 1.300 / (1 + 30%) = 1.000. TTĐB = 300 triệu đồng.
c) Tổng TTĐB = 2.874,3 + 300 = 3.174,3 triệu đồng.
GTGT đầu ra: bia trong nước và biếu tặng 20.100 × 0,363 × 10% = 729,63; xuất khẩu 0%; karaoke 1.300 × 10% = 130. Tổng 859,63 triệu đồng.
d) Từ 01/01/2027 thuế suất TTĐB của bia là 70%, sau đó tăng 5 điểm phần trăm mỗi năm đến 90% vào năm 2031.
""","Luật Thuế TTĐB 66/2025/QH15 (VBHN 111); Luật Thuế GTGT (VBHN 114)")
