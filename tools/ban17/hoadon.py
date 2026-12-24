L="NĐ 254/2026/NĐ-CP; TT 91/2026/TT-BTC"
eq(40+20+96+48,204); eq(400+1200,1600)
E("hoadon","Dạng đề thi: cùng một giao dịch, hóa đơn, GTGT và TNDN rơi vào kỳ nào",40,"""
Công ty A (khấu trừ, khai tháng, năm tài chính dương lịch), giá chưa thuế, thuế suất đề cho 10%, trừ khoản 4 là 8%:
1. Giao hàng 28/12/2026 giá 400; khách trả tiền tháng 01/2027.
2. Ngày 15/12/2026 thu trước 200 tiền dịch vụ tư vấn; hoàn thành dịch vụ tháng 02/2027.
3. Ngày 20/12/2026 nhận 50 tiền đặt cọc bảo đảm thực hiện hợp đồng bán hàng, hàng giao năm 2027.
4. Công trình nghiệm thu, bàn giao 30/12/2026 giá 1.200; chưa thu tiền.
5. Ngày 25/12/2026 thu trước 24 tháng tiền thuê văn phòng 480, kỳ thuê từ 01/01/2027. Công ty chọn phân bổ doanh thu tính TNDN theo số năm trả trước.""",
["Khoản nào phải lập hóa đơn trong tháng 12/2026? Khoản nào chưa?","Tính thuế GTGT đầu ra tháng 12/2026.","Doanh thu tính thuế TNDN năm 2026 gồm những khoản nào, tổng bao nhiêu?","Rút ra khác biệt giữa thời điểm lập hóa đơn, tính GTGT và ghi doanh thu TNDN đối với tiền thu trước."],
[(0,"Hàng hóa: lập khi giao, không phụ thuộc thu tiền",.4,"giao"),(0,"Dịch vụ thu tiền trước: lập khi thu tiền",.4,"thu tiền"),(0,"Đặt cọc: chưa lập",.3,"đặt cọc"),(0,"Xây dựng: lập khi nghiệm thu; cho thuê thu trước: lập khi thu",.4,"nghiệm thu"),(1,"40 + 20 + 96 + 48 = 204",.7,40,20,96,48,204),(2,"Chỉ khoản 1 và 4: 400 + 1.200 = 1.600",.6,1600),(2,"Tư vấn ghi năm 2027; tiền thuê phân bổ 240 cho mỗi năm 2027, 2028",.5,240),(3,"Hóa đơn, GTGT theo lúc thu tiền; TNDN theo lúc hoàn thành hoặc kỳ thuê",.5,"hoàn thành")],
"""a) 1. Chuyển giao quyền sở hữu ngày 28/12: lập hóa đơn ngay, không phân biệt đã thu tiền hay chưa.
2. Dịch vụ thu tiền trước: lập hóa đơn khi thu tiền, 15/12.
3. Tiền đặt cọc bảo đảm thực hiện hợp đồng: chưa phải tiền bán hàng, chưa lập hóa đơn.
4. Nghiệm thu, bàn giao 30/12: lập hóa đơn, không phụ thuộc thu tiền.
5. Thu tiền thuê trước: lập hóa đơn khi thu, 25/12.
b) 400 × 10% = 40; 200 × 10% = 20; 1.200 × 8% = 96; 480 × 10% = 48 (tính trên toàn bộ tiền thu trước). Tổng 204.
c) Doanh thu TNDN 2026: hàng đã giao 400 và công trình đã nghiệm thu 1.200, tổng 1.600.
Dịch vụ tư vấn hoàn thành năm 2027 nên ghi 2027. Tiền thuê 480 chia 2 năm: 240 cho 2027 và 240 cho 2028.
d) Với tiền thu trước: hóa đơn và GTGT phát sinh ngay khi thu tiền; doanh thu tính TNDN xác định khi hoàn thành dịch vụ, hoặc phân bổ theo số năm thuê (cũng được chọn ghi một lần toàn bộ).
BẪY: thấy có hóa đơn năm 2026 là cộng hết vào doanh thu TNDN 2026.""",L+"; NĐ 181/2025/NĐ-CP; Điều 6 NĐ 320/2025/NĐ-CP (VBHN 74/2026)")

eq((800+700+1000)*.02,50); eq(100-5+2,97)
E("hoadon","Bẫy chiết khấu thương mại, chiết khấu thanh toán, thưởng bằng hàng",35,"""
Công ty B (khấu trừ, khai tháng, thuế suất 10%) bán cho đại lý X (mua đứt bán đoạn) quý 3/2026, giá chưa thuế: tháng 7 là 800; tháng 8 là 700; tháng 9 là 1.000, đều đã lập hóa đơn theo giá đầy đủ. Theo chính sách:
1. Doanh số quý từ 2.400 trở lên được chiết khấu thương mại 2% trên doanh số quý, tính vào cuối tháng 9.
2. Trả tiền trước hạn được chiết khấu thanh toán 10, trả bằng chuyển khoản.
3. Thưởng thêm 20 sản phẩm, giá bán 1/sản phẩm, không thuộc chương trình khuyến mại đúng luật thương mại.""",
["Đại lý X có đạt chiết khấu thương mại không? Tính số chiết khấu và nêu cách lập hóa đơn.","Chiết khấu thanh toán có phải lập hóa đơn, giảm giá tính thuế GTGT không?","Hàng thưởng khoản 3 lập hóa đơn và tính thuế thế nào?","Tính thuế đầu ra tháng 9 của Công ty B từ các giao dịch trên."],
[(0,"Doanh số 2.500, đạt mức; chiết khấu 50",.5,2500,50),(0,"Lập hóa đơn điều chỉnh giảm kèm bảng kê hoặc trừ trên hóa đơn cuối; giảm thuế 5",.6,"điều chỉnh",5),(1,"Không lập hóa đơn, dùng chứng từ thu chi; không giảm giá tính thuế",.6,"chứng từ","không giảm"),(2,"Lập hóa đơn như bán hàng cùng loại: 20, thuế 2",.6,20,2),(3,"1.000 × 10% = 100; 100 − 5 + 2 = 97",.7,100,97)],
"""a) Doanh số quý = 800 + 700 + 1.000 = 2.500, từ 2.400 trở lên: đạt. Chiết khấu = 2.500 × 2% = 50.
Cách lập: trừ trên hóa đơn của lần mua cuối cùng hoặc kỳ sau; hoặc lập hóa đơn điều chỉnh giảm kèm bảng kê các hóa đơn, số tiền, tiền thuế điều chỉnh: giảm giá 50, giảm thuế 5.
b) Chiết khấu thanh toán là khoản thưởng vì trả tiền sớm, không phải giảm giá hàng. Không lập hóa đơn, dùng chứng từ thu, chi; không giảm giá tính thuế GTGT. Bên B ghi chi phí tài chính, bên X ghi thu nhập tài chính.
c) Không thuộc chương trình khuyến mại đúng luật nên tính thuế như bán hàng cùng loại: 20 × 1 = 20; thuế 2; phải lập hóa đơn. Nếu đúng luật thương mại thì giá tính thuế bằng 0 nhưng vẫn lập hóa đơn.
d) Tháng 9: 100 (hàng bán) − 5 (điều chỉnh chiết khấu cả quý vào tháng 9) + 2 (hàng thưởng) = 97. Không phải khai lại tháng 7, tháng 8.""",L+"; NĐ 181/2025/NĐ-CP")

eq(300*.17,51); eq(81*.2,16.2); eq(81*1.5,121.5); eq(30*.0003*100+51*.0003*60,1.818)
E("hoadon","Dạng tình huống: dùng hóa đơn không hợp pháp, hậu quả liên hoàn",40,"""
Kiểm tra Công ty C (khấu trừ, thuế suất TNDN 17%, có lãi) phát hiện một hóa đơn đầu vào không hợp pháp, giá thanh toán 330, trong đó thuế GTGT 30, đã khấu trừ và đã tính 300 vào chi phí. Số ngày chậm nộp: GTGT 100 ngày, TNDN 60 ngày. Xét hai giả định:
– Giả định 1: hàng có thật, sổ sách ghi đủ, lỗi do bên bán; cơ quan thuế kết luận Công ty khai sai dẫn đến thiếu thuế.
– Giả định 2: mua hóa đơn khống, không có hàng; kết luận trốn thuế, phạt 1,5 lần.""",
["Tính số thuế GTGT và TNDN thiếu.","Tính tiền chậm nộp.","Tính tiền phạt và tổng số phải nộp theo từng giả định.","Nêu bốn việc cần kiểm tra trước khi nhận một hóa đơn đầu vào."],
[(0,"GTGT thiếu 30; TNDN thiếu 300 × 17% = 51; tổng 81",.7,30,51,81),(1,"0,9 + 0,918 = 1,818",.5,1.818),(2,"Khai sai: 20% × 81 = 16,2; tổng 99,018",.6,16.2,99.018),(2,"Trốn thuế: 121,5; tổng 204,318",.6,121.5,204.318),(3,"Tra cứu hóa đơn trên cổng thuế, tình trạng bên bán",.4,"tra cứu"),(3,"Hợp đồng, giao nhận hàng thật, thanh toán không dùng tiền mặt",.4,"hợp đồng","thanh toán")],
"""a) GTGT đã khấu trừ sai: 30. Chi phí bị loại 300: TNDN thiếu 300 × 17% = 51. Tổng 81.
b) GTGT: 30 × 0,03% × 100 = 0,9. TNDN: 51 × 0,03% × 60 = 0,918. Tổng 1,818.
c) Giả định 1: phạt 20% × 81 = 16,2. Tổng = 81 + 1,818 + 16,2 = 99,018.
Giả định 2: phạt 81 × 1,5 = 121,5. Tổng = 81 + 1,818 + 121,5 = 204,318; còn có thể bị xem xét trách nhiệm hình sự.
d) (1) Tra cứu hóa đơn trên cổng của cơ quan thuế: có tồn tại, đúng trạng thái, chưa bị thay thế. (2) Tra tình trạng hoạt động của bên bán. (3) Có hợp đồng, phiếu giao nhận, hàng thật đúng số lượng. (4) Thanh toán không dùng tiền mặt vào tài khoản của bên bán từ 5 triệu đồng.
GHI NHỚ: một hóa đơn sai kéo theo bốn khoản: GTGT, TNDN, chậm nộp, tiền phạt.""",L+"; NĐ 125/2020/NĐ-CP (VBHN 27/2026); Luật QLT 108/2025/QH15")

E("hoadon","Bẫy đúng hay sai: tám nhận định về hóa đơn điện tử",30,"""
Cho biết mỗi nhận định đúng hay sai và giải thích ngắn gọn:
1. Bán hàng dưới 200.000 đồng, khách không lấy hóa đơn thì không phải lập.
2. Hóa đơn khởi tạo từ máy tính tiền không có chữ ký số nên không dùng để khấu trừ thuế.
3. Hóa đơn sai tên người mua nhưng đúng mã số thuế, số tiền thì phải lập hóa đơn thay thế.
4. Hóa đơn ghi sai thuế suất thì chỉ cần thông báo cho người mua.
5. Hàng khuyến mại có giá tính thuế bằng 0 nên không phải lập hóa đơn.
6. Tiền tạm ứng của hợp đồng xây dựng, chưa có khối lượng nghiệm thu, chưa phải lập hóa đơn.
7. Hóa đơn 1K26TAA là hóa đơn GTGT không có mã của cơ quan thuế, lập năm 2026.
8. Xuất hàng cho đại lý bán đúng giá phải lập ngay hóa đơn GTGT cho toàn bộ hàng gửi.""",
["Nhận định 1 đến 4.","Nhận định 5 đến 8.","Lập bảng phân biệt ba cách xử lý sai sót: thông báo, điều chỉnh, thay thế."],
[(0,"1 sai: không phân biệt giá trị từng lần bán",.4,"không phân biệt"),(0,"2 sai: vẫn được khấu trừ, tính chi phí",.4,"vẫn"),(0,"3 sai: chỉ thông báo, gửi mẫu 04/SS-HĐĐT",.4,"04/SS|thông báo"),(0,"4 sai: phải điều chỉnh hoặc thay thế",.4,"điều chỉnh","thay thế"),(1,"5 sai: vẫn phải lập hóa đơn",.3,"vẫn phải lập"),(1,"6 đúng; 7 đúng",.4,"đúng"),(1,"8 sai: dùng phiếu xuất kho gửi bán đại lý, lập hóa đơn khi bán được",.4,"phiếu xuất kho"),(2,"Tên, địa chỉ: thông báo; mã số thuế, tiền, thuế suất, hàng hóa: điều chỉnh hoặc thay thế",.6,"địa chỉ","mã số thuế")],
"""a) 1. Sai. Phải lập hóa đơn khi bán hàng, không phân biệt giá trị từng lần bán.
2. Sai. Hóa đơn từ máy tính tiền không bắt buộc chữ ký số nhưng vẫn được dùng để khấu trừ thuế, tính chi phí.
3. Sai. Chỉ sai tên, địa chỉ: thông báo cho người mua, gửi mẫu 04/SS-HĐĐT cho cơ quan thuế, không lập lại.
4. Sai. Sai thuế suất, tiền thuế: lập hóa đơn điều chỉnh hoặc thay thế.
b) 5. Sai. Hàng khuyến mại vẫn phải lập hóa đơn.
6. Đúng. Xây dựng lập hóa đơn khi nghiệm thu, bàn giao.
7. Đúng. Số 1: hóa đơn GTGT; K: không mã; 26: năm 2026; T: doanh nghiệp đăng ký sử dụng.
8. Sai. Khi gửi hàng dùng phiếu xuất kho hàng gửi bán đại lý; khi đại lý bán được mới lập hóa đơn.
c) – Thông báo (mẫu 04/SS-HĐĐT): sai tên, địa chỉ người mua, các nội dung khác đúng.
– Điều chỉnh: sai mã số thuế, số tiền, thuế suất, tiền thuế, hàng hóa; lập hóa đơn mới ghi phần tăng, giảm hoặc nội dung sửa.
– Thay thế: cùng các lỗi trên; lập hóa đơn mới ghi đầy đủ, hóa đơn cũ không còn giá trị.""",L)
