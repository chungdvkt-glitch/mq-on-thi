L="Luật Thuế GTGT (VBHN 114); NĐ 181/2025/NĐ-CP (VBHN 67/2026)"
eq(300+40+24+10+20,394); eq(394-244-20,130)
E("gtgt","Giá tính thuế của tám nghiệp vụ và thuế phải nộp trong quý",40,"""
Công ty A nộp GTGT theo phương pháp khấu trừ, khai quý. Quý 3/2026 (các mặt hàng, dịch vụ đều có thuế suất 10%):
1. Bán hàng, giá chưa thuế 3.000.
2. Bán trả góp một máy: giá trả một lần chưa thuế 400, tổng tiền trả góp chưa thuế 460.
3. Cho thuê văn phòng, thu trước 12 tháng, giá chưa thuế 240.
4. Đổi 50 sản phẩm lấy vật tư; giá bán sản phẩm cùng loại chưa thuế 2/sản phẩm.
5. Bán vé dịch vụ, tổng tiền thu đã gồm thuế 220.
6. Khuyến mại 30 sản phẩm, chương trình đúng pháp luật thương mại.
7. Nhận 60 tiền bồi thường do đối tác vi phạm hợp đồng.
Thuế đầu vào theo hóa đơn trong quý là 250, trong đó có một hóa đơn 66 (đã gồm thuế 6) trả bằng tiền mặt. Kỳ trước chuyển sang 20.""",
["Xác định giá tính thuế và thuế đầu ra của từng nghiệp vụ.","Tính thuế đầu vào được khấu trừ và thuế phải nộp quý 3.","Khoản bồi thường khác hàng không chịu thuế ở điểm nào về khấu trừ đầu vào?"],
[(0,"Bán hàng: 3.000 × 10% = 300",.3,300),(0,"Trả góp: tính trên giá trả một lần 400, thuế 40",.5,40),(0,"Thu trước 12 tháng: tính trên toàn bộ 240, thuế 24",.5,24),(0,"Trao đổi: theo giá hàng cùng loại 100, thuế 10",.4,100),(0,"Vé đã gồm thuế: 220 / 1,1 = 200, thuế 20",.4,200),(0,"Khuyến mại đúng luật: giá tính thuế bằng 0; bồi thường: không phải kê khai",.4,"khuyến mại","bồi thường"),(1,"Loại 6 vì trả tiền mặt từ 5 triệu; được khấu trừ 244",.5,244),(1,"Đầu ra 394; phải nộp 394 − 244 − 20 = 130",.6,394,130),(2,"Không phải kê khai thì đầu vào vẫn được khấu trừ; không chịu thuế thì không",.4,"vẫn được khấu trừ")],
"""a) 1. Bán hàng: 3.000 × 10% = 300.
2. Trả góp: giá tính thuế là giá trả một lần, không gồm lãi trả góp: 400 × 10% = 40.
3. Cho thuê thu tiền trước nhiều kỳ: tính trên toàn bộ số thu trước: 240 × 10% = 24.
4. Trao đổi: theo giá của hàng cùng loại: 50 × 2 = 100; thuế 10.
5. Giá đã gồm thuế: 220 / (1 + 10%) = 200; thuế 20.
6. Khuyến mại đúng pháp luật thương mại: giá tính thuế bằng 0.
7. Tiền bồi thường: không phải kê khai, tính nộp thuế.
Tổng đầu ra = 300 + 40 + 24 + 10 + 20 = 394.
b) Hóa đơn 66 từ 5 triệu đồng trở lên mà trả tiền mặt: không được khấu trừ 6. Đầu vào được khấu trừ = 250 − 6 = 244.
Phải nộp = 394 − 244 − 20 = 130.
c) Khoản thuộc nhóm không phải kê khai, tính nộp thuế thì đầu vào liên quan vẫn được khấu trừ. Hàng hóa, dịch vụ thuộc đối tượng không chịu thuế thì đầu vào dùng cho hoạt động đó không được khấu trừ.""",L)

eq(3000*.3*.1,90); eq(90+50+96+24,260)
E("gtgt","Thuế GTGT bất động sản, nhà ở xã hội và xây dựng",40,"""
Tháng 9/2026 Công ty B (phương pháp khấu trừ) có:
1. Bán căn nhà thương mại, giá bán chưa thuế 5.000 gồm cả giá đất; giá đất được trừ 2.000. Khách trả theo tiến độ hợp đồng 30% – 40% – 30%; trong tháng thu đợt 1 (30%). Thuế suất 10%.
2. Bán một căn nhà ở xã hội, giá chưa thuế 1.000, thu đủ, không có giá đất được trừ. Thuế suất 5%.
3. Thi công nhà xưởng có bao thầu nguyên vật liệu: nghiệm thu đợt 1 giá chưa thuế 1.200; ngoài ra nhận tạm ứng đợt 2 là 500. Thuế suất 8%.
4. Thi công không bao thầu vật liệu: nghiệm thu nhân công, máy 300; vật liệu do chủ đầu tư cấp trị giá 700. Thuế suất 8%.""",
["Tính thuế đầu ra của từng nghiệp vụ, giải thích giá tính thuế.","Tổng thuế GTGT của căn nhà thương mại khi thu đủ tiền là bao nhiêu?","Vì sao nhà thương mại không được giảm còn 8%?"],
[(0,"Nhà thương mại: giá tính thuế đợt 1 = (5.000 − 2.000) × 30% = 900",.6,900),(0,"Thuế đợt 1 là 90",.4,90),(0,"Nhà ở xã hội: 1.000 × 5% = 50",.4,50),(0,"Xây dựng có bao thầu: theo giá trị nghiệm thu 1.200 × 8% = 96; tạm ứng 500 chưa tính",.6,96,"tạm ứng"),(0,"Không bao thầu: chỉ tính trên 300, thuế 24",.5,24),(0,"Tổng đầu ra 260",.3,260),(1,"(5.000 − 2.000) × 10% = 300",.4,300),(2,"Bất động sản thuộc nhóm loại trừ của NQ 204/2025",.3,"bất động sản")],
"""a) 1. Chuyển nhượng bất động sản: giá tính thuế là giá bán chưa thuế trừ giá đất được trừ. Thu tiền theo tiến độ thì tính theo tỷ lệ số tiền thu: (5.000 − 2.000) × 30% = 900. Thuế = 90.
2. Nhà ở xã hội thuế suất 5%: 1.000 × 5% = 50.
3. Xây dựng tính khi nghiệm thu, bàn giao: 1.200 × 8% = 96, gồm cả giá trị vật liệu. Khoản tạm ứng 500 chưa có khối lượng nghiệm thu nên chưa tính thuế.
4. Không bao thầu vật liệu: giá tính thuế không gồm vật liệu do chủ đầu tư cấp: 300 × 8% = 24.
Tổng = 90 + 50 + 96 + 24 = 260.
b) (5.000 − 2.000) × 10% = 300.
c) Kinh doanh bất động sản thuộc nhóm không được giảm thuế suất theo NQ 204/2025/QH15. Mức 8% cho các nhóm còn lại chỉ áp dụng đến hết 31/12/2026.""",L+"; NQ 204/2025/QH15")

eq(600*.01+200*.05,16); eq(800*.1-70,10); eq(80-16,64)
E("gtgt","Chọn phương pháp khấu trừ hay trực tiếp trên doanh thu",35,"""
Công ty C có doanh thu chưa thuế mỗi năm 800, gồm bán hàng hóa 600 và dịch vụ sửa chữa 200. Công ty đang nộp GTGT trực tiếp trên doanh thu và cân nhắc tự nguyện đăng ký phương pháp khấu trừ. Nếu khấu trừ: hàng hóa, dịch vụ đều chịu thuế suất 10% (giả định), thuế đầu vào đủ điều kiện mỗi năm 70.""",
["Tính thuế GTGT phải nộp theo từng phương pháp.","Đầu vào ở mức nào thì hai phương pháp nộp bằng nhau? Nếu đầu vào chỉ 50 thì nên chọn cách nào?","Nêu ngưỡng doanh thu, thời gian ổn định phương pháp, loại hóa đơn và cách xử lý thuế đầu vào của từng phương pháp."],
[(0,"Trực tiếp: 600 × 1% = 6 và 200 × 5% = 10",.5,6,10),(0,"Tổng trực tiếp 16",.3,16),(0,"Khấu trừ: 80 − 70 = 10",.5,80),(1,"Bằng nhau khi đầu vào = 80 − 16 = 64",.5,64),(1,"Đầu vào 50: khấu trừ phải nộp 30, nên chọn trực tiếp",.5,30,"trực tiếp"),(2,"Doanh thu từ 1 tỷ hoặc tự nguyện thì khấu trừ; ổn định 02 năm",.5,"1 tỷ|01 tỷ","02 năm|2 năm"),(2,"Khấu trừ dùng hóa đơn GTGT, trực tiếp dùng hóa đơn bán hàng",.4,"hóa đơn GTGT","hóa đơn bán hàng"),(2,"Trực tiếp: đầu vào không được khấu trừ, tính vào chi phí",.4,"chi phí")],
"""a) Trực tiếp trên doanh thu: hàng hóa 600 × 1% = 6; dịch vụ 200 × 5% = 10; tổng 16.
Khấu trừ: đầu ra 800 × 10% = 80; phải nộp 80 − 70 = 10.
Với đầu vào 70, phương pháp khấu trừ nộp ít hơn 6.
b) Hai phương pháp bằng nhau khi 80 − đầu vào = 16, tức đầu vào = 64. Nếu đầu vào chỉ 50 thì khấu trừ phải nộp 30, cao hơn 16, nên chọn trực tiếp.
c) Doanh thu từ 1 tỷ đồng/năm phải áp dụng khấu trừ; dưới mức này được tự nguyện đăng ký. Phương pháp ổn định 02 năm liên tục.
Phương pháp khấu trừ dùng hóa đơn GTGT, đầu vào đủ điều kiện được khấu trừ. Phương pháp trực tiếp dùng hóa đơn bán hàng, đầu vào không được khấu trừ mà tính vào chi phí hoặc nguyên giá.
Lưu ý khi tư vấn: khách là doanh nghiệp khấu trừ thường cần hóa đơn GTGT.""","Điều 12 "+L)

eq(2100-40-600,1460); eq(2060-1800,260)
E("gtgt","Hoàn thuế GTGT của dự án đầu tư",40,"""
Công ty D đang sản xuất, nộp thuế theo phương pháp khấu trừ, đồng thời xây nhà máy mới (dự án đầu tư chưa hoạt động, đủ điều kiện hoàn thuế). Trong kỳ:
– Hoạt động sản xuất: thuế đầu ra 1.500, thuế đầu vào được khấu trừ 900.
– Dự án đầu tư: thuế đầu vào theo hóa đơn 2.100, trong đó có hóa đơn mua thiết bị thuế GTGT 40 đã trả bằng tiền mặt.""",
["Tính số thuế GTGT đề nghị hoàn của dự án trong kỳ.","Nếu thuế phải nộp của hoạt động sản xuất trong kỳ là 1.800 thì dự án có được hoàn không?","Dự án hoàn thành ngày 15/11/2026 thì hạn nộp hồ sơ đề nghị hoàn là khi nào?","So sánh ba trường hợp hoàn thuế: xuất khẩu, dự án đầu tư, chỉ sản xuất hàng chịu 5%."],
[(0,"Loại 40 trả tiền mặt; đầu vào dự án còn 2.060",.5,2060),(0,"Thuế phải nộp hoạt động sản xuất 1.500 − 900 = 600",.4,600),(0,"Bù trừ: 2.060 − 600 = 1.460, từ 300 triệu nên được hoàn",.6,1460,300),(1,"2.060 − 1.800 = 260, dưới 300 triệu: chuyển kỳ sau",.6,260),(2,"Trong 01 năm từ ngày hoàn thành: chậm nhất 15/11/2027",.4,"15/11/2027"),(3,"Xuất khẩu: từ 300 triệu, tối đa 10% doanh thu xuất khẩu",.4,10,"xuất khẩu"),(3,"Chỉ sản xuất hàng 5%: từ 300 triệu sau 12 tháng hoặc 04 quý liên tục",.4,"12 tháng|04 quý")],
"""a) Hóa đơn trả tiền mặt từ 5 triệu đồng trở lên không đủ điều kiện khấu trừ: loại 40. Đầu vào của dự án = 2.100 − 40 = 2.060.
Thuế phải nộp của hoạt động sản xuất = 1.500 − 900 = 600, được bù trừ với đầu vào của dự án.
Còn lại 2.060 − 600 = 1.460, từ 300 triệu trở lên nên được đề nghị hoàn 1.460. Hoạt động sản xuất không phải nộp thuế kỳ này.
b) 2.060 − 1.800 = 260, chưa đủ 300 triệu: chưa được hoàn, chuyển khấu trừ kỳ tiếp theo.
c) Trong 01 năm kể từ ngày dự án hoàn thành: chậm nhất 15/11/2027.
d) Xuất khẩu: đầu vào chưa khấu trừ hết từ 300 triệu, số hoàn không quá 10% doanh thu xuất khẩu của kỳ.
Dự án đầu tư: bù trừ với hoạt động đang kinh doanh, còn từ 300 triệu.
Chỉ sản xuất hàng hóa, dịch vụ chịu 5%: chưa khấu trừ hết từ 300 triệu sau 12 tháng hoặc 04 quý liên tục.""","Điều 15 Luật Thuế GTGT (VBHN 114); Điều 29–31 NĐ 181/2025/NĐ-CP")

eq(200+95-8,287); eq(287-145,142)
E("gtgt","Chiết khấu, hàng trả lại, hàng tổn thất và điều chỉnh đầu vào",35,"""
Công ty E (khấu trừ, khai tháng) tháng 10/2026, thuế suất 10%:
1. Bán hàng giá chưa thuế 2.000.
2. Bán cho đại lý giá niêm yết chưa thuế 1.000, chiết khấu thương mại 5% trừ ngay trên hóa đơn.
3. Khách trả lại hàng đã bán tháng 9, giá chưa thuế 80; đã lập hóa đơn điều chỉnh giảm trong tháng 10.
4. Thuế đầu vào của hóa đơn mua trong tháng 150, đủ điều kiện.
5. Lô hàng giá chưa thuế 300, thuế đã khấu trừ 30, bị cháy do hỏa hoạn, có hồ sơ xác nhận, không được bồi thường.
6. Lô vật tư mua trả chậm từ tháng 7, giá chưa thuế 50, thuế đã khấu trừ 5; đến hạn trong tháng 10, Công ty trả bằng tiền mặt.""",
["Tính thuế đầu ra tháng 10.","Tính thuế đầu vào được khấu trừ, giải thích khoản 5 và 6.","Tính thuế phải nộp. Nếu chiết khấu ở khoản 2 không ghi trên hóa đơn mà thưởng sau bằng tiền không gắn với giá bán thì xử lý thế nào?"],
[(0,"Bán hàng 200",.3,200),(0,"Chiết khấu trừ trên hóa đơn: 950 × 10% = 95",.5,950,95),(0,"Hàng trả lại: giảm 8; tổng đầu ra 287",.5,8,287),(1,"Hàng cháy không được bồi thường: vẫn khấu trừ, không điều chỉnh 30",.5,"vẫn được khấu trừ|vẫn khấu trừ"),(1,"Trả chậm đến hạn trả tiền mặt: điều chỉnh giảm 5",.5,"điều chỉnh giảm"),(1,"Đầu vào được khấu trừ 150 − 5 = 145",.4,145),(2,"Phải nộp 287 − 145 = 142",.5,142),(2,"Không giảm giá tính thuế; thuế khoản 2 là 100",.3,100)],
"""a) 1. 2.000 × 10% = 200.
2. Chiết khấu thương mại thể hiện trên hóa đơn: giá tính thuế là giá đã chiết khấu 1.000 × 95% = 950; thuế 95.
3. Hàng trả lại: giảm đầu ra 80 × 10% = 8.
Tổng = 200 + 95 − 8 = 287.
b) Khoản 5: hàng tổn thất do hỏa hoạn, không được bồi thường, có hồ sơ: thuế đầu vào 30 vẫn được khấu trừ, không phải điều chỉnh.
Khoản 6: mua trả chậm được khấu trừ khi chưa đến hạn; đến hạn mà trả bằng tiền mặt (55, từ 5 triệu đồng) thì điều chỉnh giảm 5.
Đầu vào được khấu trừ = 150 − 5 = 145.
c) Phải nộp = 287 − 145 = 142.
Nếu giá trên hóa đơn không giảm thì giá tính thuế vẫn là 1.000, thuế 100. Khoản tiền thưởng không gắn với giá bán hàng thì không phải kê khai, tính nộp thuế, hai bên lập chứng từ thu, chi.""",L)

eq(120+80*.6+250+160*.6,514); eq(514-300,214)
E("gtgt","Phân bổ đầu vào, ô tô trên 1,6 tỷ và xe vận tải",40,"""
Công ty F kinh doanh vận tải hành khách (chịu thuế 10%) và dạy nghề lái xe (không chịu thuế). Trong kỳ, doanh thu chưa thuế vận tải 3.000, dạy nghề 2.000. Đầu vào đều có hóa đơn GTGT, chuyển khoản:
1. Xăng, sửa chữa dùng riêng cho vận tải: thuế 120.
2. Mua tài liệu, xe tập lái dùng riêng cho dạy nghề: thuế 45.
3. Thuê văn phòng, điện, phần mềm dùng chung: thuế 80.
4. Mua xe 7 chỗ để chở khách theo hợp đồng, giá chưa thuế 2.500, thuế 250.
5. Mua xe 5 chỗ cho ban giám đốc điều hành chung hai hoạt động, giá chưa thuế 2.000, thuế 200.""",
["Tính tỷ lệ phân bổ và thuế đầu vào được khấu trừ của từng khoản.","Tính số thuế phải nộp hoặc còn được khấu trừ.","Phần thuế không được khấu trừ xử lý thế nào khi tính thuế TNDN?"],
[(0,"Tỷ lệ 3.000 / 5.000 = 60%",.4,60),(0,"Dùng riêng vận tải 120 được khấu trừ; dùng riêng dạy nghề 45 không được",.5,120,45),(0,"Dùng chung: 80 × 60% = 48",.4,48),(0,"Xe 7 chỗ kinh doanh vận tải không bị khống chế 1,6 tỷ: 250",.5,250),(0,"Xe 5 chỗ: phần đến 1.600 là 160, phân bổ 60% còn 96",.7,160,96),(1,"Đầu vào 514; đầu ra 300; còn được khấu trừ 214",.6,514,214),(2,"Tính vào chi phí hoặc nguyên giá",.4,"nguyên giá")],
"""a) Tỷ lệ doanh thu chịu thuế = 3.000 / (3.000 + 2.000) = 60%.
1. Dùng riêng cho hoạt động chịu thuế: khấu trừ 120.
2. Dùng riêng cho hoạt động không chịu thuế: 45 không được khấu trừ.
3. Dùng chung: 80 × 60% = 48.
4. Xe dùng kinh doanh vận tải hành khách: không áp mức khống chế 1,6 tỷ, khấu trừ cả 250.
5. Xe đến 9 chỗ không dùng kinh doanh vận tải: chỉ xét thuế của phần giá đến 1.600, tức 160; xe dùng chung nên phân bổ 160 × 60% = 96.
Tổng = 120 + 48 + 250 + 96 = 514.
b) Đầu ra = 3.000 × 10% = 300. Còn được khấu trừ chuyển kỳ sau = 514 − 300 = 214.
c) Thuế không được khấu trừ của hàng hóa, dịch vụ được tính vào chi phí được trừ; của tài sản cố định thì tính vào nguyên giá. Riêng xe 5 chỗ, khấu hao chỉ được trừ trên phần nguyên giá đến 1,6 tỷ đồng.""","Điều 14 Luật Thuế GTGT (VBHN 114); Điều 24, 26 NĐ 181/2025/NĐ-CP")

eq((1000+200+120)*.1,132); eq(150+30,180); eq(132+25+60+8-180,45)
E("gtgt","Nhập khẩu, xuất khẩu, phần mềm và nộp thay nhà thầu",40,"""
Công ty G (khấu trừ, khai tháng) trong tháng 11/2026, thuế suất GTGT 10%:
1. Nhập khẩu lô hàng chịu TTĐB: giá tính thuế nhập khẩu 1.000; thuế nhập khẩu 20%; TTĐB 10%. Đã nộp đủ thuế.
2. Thuê công ty nước ngoài tư vấn cho hoạt động bán hàng; đã nộp thay GTGT 25, có chứng từ nộp thuế.
3. Mua hàng trong nước, thuế đầu vào 60, đủ điều kiện.
4. Bán trong nước, giá chưa thuế 1.500.
5. Xuất khẩu 600, đủ hợp đồng, tờ khai hải quan, thanh toán qua ngân hàng.
6. Bán hàng 300 (chưa thuế) cho khách nước ngoài, giao và sử dụng tại Việt Nam.
7. Bán phần mềm cho công ty nước ngoài 200, tiêu dùng ngoài Việt Nam, có hợp đồng, thanh toán qua ngân hàng; thuế đầu vào dùng riêng 8, đủ điều kiện (chưa gồm trong khoản 3).""",
["Tính thuế nhập khẩu, TTĐB, GTGT của khoản 1.","Xác định thuế suất và thuế đầu ra của khoản 4 đến 7.","Tính thuế đầu vào được khấu trừ và kết quả của tháng."],
[(0,"Thuế nhập khẩu 200",.3,200),(0,"TTĐB = (1.000 + 200) × 10% = 120",.4,120),(0,"GTGT = (1.000 + 200 + 120) × 10% = 132",.5,132),(1,"Bán trong nước 150; xuất khẩu 0%",.4,150,"0%"),(1,"Bán cho khách nước ngoài tiêu dùng tại Việt Nam: 10%, thuế 30",.5,30),(1,"Phần mềm xuất khẩu đủ hồ sơ: thuế suất 0%",.4,"0%"),(2,"Khấu trừ 132 + 25 + 60 + 8 = 225, gồm cả đầu vào của phần mềm xuất khẩu",.6,225),(2,"Đầu ra 180; còn được khấu trừ 45",.5,180,45)],
"""a) Thuế nhập khẩu = 1.000 × 20% = 200. TTĐB = (1.000 + 200) × 10% = 120. GTGT = (1.000 + 200 + 120) × 10% = 132.
b) 4. Trong nước: 1.500 × 10% = 150.
5. Xuất khẩu đủ điều kiện: thuế suất 0%, thuế bằng 0.
6. Hàng giao và tiêu dùng tại Việt Nam không phải xuất khẩu, dù người mua là khách nước ngoài: 300 × 10% = 30.
7. Phần mềm xuất khẩu, tiêu dùng ngoài Việt Nam, có hợp đồng và thanh toán không dùng tiền mặt: thuế suất 0%, thuế bằng 0.
Tổng đầu ra = 150 + 30 = 180.
c) Được khấu trừ: GTGT khâu nhập khẩu 132; GTGT nộp thay nhà thầu 25 (theo chứng từ nộp thuế); mua trong nước 60; đầu vào 8 của phần mềm xuất khẩu (0% vẫn là đối tượng chịu thuế nên được khấu trừ). Tổng 225.
Còn được khấu trừ = 225 − 180 = 45, chuyển tháng 12.
PHÂN BIỆT: phần mềm nhập khẩu hoặc bán trong nước: không chịu thuế, đầu vào không được khấu trừ. Phần mềm xuất khẩu đủ hồ sơ: 0%. Chuyển giao công nghệ, chuyển nhượng quyền sở hữu trí tuệ ra nước ngoài: không được áp dụng 0%.""",L+"; khoản 1 Điều 9 Luật Thuế GTGT; Điều 17, 18 NĐ 181/2025/NĐ-CP; Luật Thuế TTĐB 66/2025/QH15")

import datetime as dt
D=dt.date
assert D(2027,1,31).weekday()==6 and D(2027,2,20).weekday()==5 and D(2027,3,20).weekday()==5
eq((D(2027,2,11)-D(2027,2,2)).days,9); eq(240*.0003*9,.648)
E("gtgt","Kỳ khai thuế tháng, quý và hạn nộp dịp đầu năm 2027",30,"""
Công ty K có tổng doanh thu bán hàng hóa, dịch vụ năm 2025 là 48 tỷ đồng, năm 2026 là 56 tỷ đồng; năm 2026 khai GTGT theo quý. Công ty M thành lập tháng 8/2026. Thuế GTGT phải nộp quý 4/2026 của Công ty K là 240; Công ty nộp tờ khai đúng hạn nhưng đến 11/02/2027 mới nộp tiền. Ngày nghỉ hằng tuần là thứ Bảy, Chủ nhật; ngày 31/01/2027 là Chủ nhật, 20/02/2027 và 20/3/2027 là thứ Bảy.""",
["Công ty K khai GTGT theo kỳ nào trong năm 2026 và năm 2027? Công ty M khai theo kỳ nào?","Xác định hạn nộp tờ khai GTGT của Công ty K cho quý 4/2026, tháng 01/2027 và tháng 02/2027.","Tính tiền chậm nộp của quý 4/2026.","Công ty khai tháng mà doanh thu năm trước giảm còn 45 tỷ, muốn chuyển sang khai quý thì làm gì?"],
[(0,"Năm 2026: quý, vì doanh thu 2025 không quá 50 tỷ",.4,"quý",50),(0,"Năm 2027: tháng, vì doanh thu 2026 trên 50 tỷ",.4,"tháng"),(0,"Doanh nghiệp mới thành lập khai quý",.3,"mới thành lập"),(1,"Quý 4/2026: 01/02/2027",.4,"01/02/2027|1/2/2027"),(1,"Tháng 01/2027 và 02/2027: 22/02/2027 và 22/3/2027",.6,"22/02/2027|22/2/2027","22/3/2027|22/03/2027"),(2,"Từ 02/02 đến 10/02 là 9 ngày",.4,"9 ngày"),(2,"240 × 0,03% × 9 = 0,648",.5,.648),(3,"Gửi đề nghị chậm nhất 31/01 của năm bắt đầu khai quý; ổn định trọn năm",.4,"31/01|31/1")],
"""a) Căn cứ tổng doanh thu của năm trước liền kề. Năm 2026: doanh thu 2025 là 48 tỷ, không quá 50 tỷ, được khai theo quý. Năm 2027: doanh thu 2026 là 56 tỷ, trên 50 tỷ, phải khai theo tháng.
Công ty M mới thành lập: khai theo quý.
b) Quý 4/2026: hạn 31/01/2027 là Chủ nhật, lùi sang thứ Hai 01/02/2027.
Tháng 01/2027: hạn 20/02/2027 là thứ Bảy, lùi sang 22/02/2027.
Tháng 02/2027: hạn 20/3/2027 là thứ Bảy, lùi sang 22/3/2027.
c) Hạn nộp tiền trùng hạn nộp tờ khai 01/02/2027. Số ngày chậm tính từ 02/02 đến 10/02/2027: 9 ngày. Tiền chậm nộp = 240 × 0,03% × 9 = 0,648.
d) Doanh thu năm trước không quá 50 tỷ thì đủ điều kiện khai quý. Công ty gửi văn bản đề nghị chậm nhất 31/01 của năm bắt đầu khai quý; kỳ khai ổn định trọn năm dương lịch.""","Luật QLT 108/2025/QH15; NĐ 252/2026/NĐ-CP")
