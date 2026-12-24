L="Luật Thuế GTGT (VBHN 114); NĐ 181/2025/NĐ-CP (VBHN 67/2026)"
eq((3600+1400+1000)/8000,.75); eq(252+120+22.5,394.5); eq(460-394.5-25,40.5)
E("gtgt","Dạng đề thi: GTGT tháng có phần mềm, xuất khẩu, dùng chung, sửa kỳ trước",45,"""
Công ty A (khấu trừ, khai tháng) tháng 10/2026, thuế suất phổ thông đề cho 10%:
1. Nhập khẩu 150 máy in để bán: giá tính thuế nhập khẩu 2.400, thuế nhập khẩu 5%; đã nộp đủ thuế.
2. Mua ô tô 7 chỗ dùng chung cho mọi hoạt động, giá chưa thuế 2.000, thuế 200, chuyển khoản.
3. Bán máy in trong nước, giá chưa thuế 3.600.
4. Bán phần mềm trong nước 2.000.
5. Bán phần mềm cho công ty nước ngoài 1.400: có hợp đồng, thu qua ngân hàng, tiêu dùng ngoài Việt Nam.
6. Dịch vụ bảo trì máy in 1.000 (chịu thuế).
7. Mua dịch vụ dùng chung, không hạch toán riêng được: thuế 30.
8. Khai bổ sung tháng 6/2026: giảm số thuế còn được khấu trừ chuyển kỳ sau 15. Số còn được khấu trừ đầu tháng 10 theo sổ là 40, chưa phản ánh khoản này.""",
["Xác định thuế suất và thuế đầu ra của từng khoản bán.","Tính tỷ lệ phân bổ và thuế đầu vào được khấu trừ của từng khoản mua.","Xử lý khoản 8 và tính thuế phải nộp tháng 10.","Nếu khoản 5 không có chứng từ thanh toán qua ngân hàng thì còn được hưởng 0% không?"],
[(0,"Máy in 360, bảo trì 100; tổng đầu ra 460",.5,360,460),(0,"Phần mềm bán trong nước: không chịu thuế",.3,"không chịu thuế"),(0,"Phần mềm xuất khẩu đủ điều kiện: 0%",.4,"0%"),(1,"Tỷ lệ = 6.000 / 8.000 = 75%, doanh thu 0% nằm trong tử số",.5,75),(1,"GTGT khâu nhập khẩu (2.400 + 120) × 10% = 252, khấu trừ hết",.5,252),(1,"Ô tô: chỉ tính đến 1.600, thuế 160 × 75% = 120",.6,160,120),(1,"Dùng chung 30 × 75% = 22,5; tổng 394,5",.4,22.5,394.5),(2,"Kỳ trước chuyển sang còn 40 − 15 = 25",.4,25),(2,"Phải nộp 460 − 394,5 − 25 = 40,5",.5,40.5),(3,"Không, vì thiếu điều kiện thanh toán không dùng tiền mặt",.3,"thanh toán")],
"""a) 3. Máy in: 3.600 × 10% = 360. 6. Bảo trì: 1.000 × 10% = 100.
4. Phần mềm bán trong nước: không chịu thuế, không tính đầu ra.
5. Dịch vụ, sản phẩm phần mềm cung cấp cho bên nước ngoài, tiêu dùng ngoài Việt Nam, có hợp đồng và thanh toán không dùng tiền mặt: thuế suất 0%.
Tổng đầu ra 460.
b) Doanh thu được khấu trừ = 3.600 + 1.400 + 1.000 = 6.000 (doanh thu 0% vẫn là doanh thu chịu thuế). Tổng doanh thu 8.000. Tỷ lệ 75%.
1. Nhập khẩu: thuế nhập khẩu 120; GTGT = (2.400 + 120) × 10% = 252. Dùng riêng cho hàng chịu thuế nên khấu trừ hết.
2. Ô tô đến 9 chỗ: giới hạn 1.600 trước (thuế 160), phân bổ sau: 160 × 75% = 120.
7. Dùng chung: 30 × 75% = 22,5.
Tổng = 252 + 120 + 22,5 = 394,5.
c) Khai bổ sung chỉ làm giảm số còn được khấu trừ thì điều chỉnh vào kỳ hiện tại: 40 − 15 = 25.
Phải nộp = 460 − 394,5 − 25 = 40,5.
d) Không. Thiếu chứng từ thanh toán không dùng tiền mặt thì không đủ điều kiện áp dụng 0%.
BẪY: (1) xếp doanh thu xuất khẩu vào nhóm không được khấu trừ; (2) phân bổ cả 200 của ô tô mà quên mức 1,6 tỷ; (3) lấy nguyên 40 của kỳ trước.""","Điều 5, 9, 14 Luật Thuế GTGT (VBHN 114); Điều 17, 18, 24, 26 NĐ 181/2025/NĐ-CP; Cổng Chính sách online của Chính phủ (thuế suất phần mềm xuất khẩu)")

eq((600+400+700+1500)/4000,.8); eq(40*330/440,30); eq(140-30-32,78)
E("gtgt","Dạng đề thi: công ty nông sản, mỗi khâu một cách tính",40,"""
Tháng 9/2026 Công ty B (khấu trừ) kinh doanh nông sản, giá chưa thuế:
1. Nhập khẩu táo tươi 800 để bán.
2. Bán táo tươi cho Công ty X 600.
3. Bán táo tươi cho các hộ, cá nhân 400.
4. Bán thanh long do chính Công ty trồng 800.
5. Mua thanh long của nông dân rồi xuất khẩu 700, đủ hồ sơ.
6. Bán mứt trái cây (đã chế biến) 1.500, đề cho thuế suất 8%.
7. Mua xe tải cũ dùng riêng chở mứt và táo: giá thanh toán 440, trong đó thuế 40. Theo hợp đồng, bù trừ công nợ 330 (có biên bản); phần còn lại 110 trả tiền mặt.
8. Thuế đầu vào dùng chung 40; thuế đầu vào dùng riêng cho vườn thanh long 12.
Tỷ lệ phân bổ: doanh thu thuộc diện được khấu trừ / tổng doanh thu bán ra.""",
["Xác định cách tính thuế từ khoản 1 đến khoản 6, nêu lý do.","Tính thuế đầu vào được khấu trừ.","Tính thuế phải nộp. So sánh khoản 2 với khoản 4 về quyền khấu trừ đầu vào."],
[(0,"Nông sản chưa chế biến ở khâu nhập khẩu: không chịu thuế",.4,"nhập khẩu"),(0,"Bán cho doanh nghiệp khác: không phải kê khai, tính nộp",.5,"không phải kê khai"),(0,"Bán cho hộ, cá nhân: 5%, thuế 20",.4,20),(0,"Tự trồng bán ra: không chịu thuế; xuất khẩu 0%",.4,"không chịu thuế","0%"),(0,"Mứt đã chế biến: 1.500 × 8% = 120",.3,120),(1,"Tỷ lệ 3.200 / 4.000 = 80%; dùng chung 32",.5,80,32),(1,"Xe tải: chỉ khấu trừ phần bù trừ 40 × 330 / 440 = 30",.6,30),(1,"12 của vườn thanh long không được khấu trừ; tổng 62",.4,62),(2,"140 − 62 = 78",.4,140,78),(2,"Không phải kê khai thì được khấu trừ, không chịu thuế thì không",.3,"được khấu trừ")],
"""a) 1. Nông sản chưa chế biến ở khâu nhập khẩu: không chịu thuế.
2. Doanh nghiệp mua nông sản chưa chế biến bán cho doanh nghiệp, hợp tác xã khác: không phải kê khai, tính nộp nhưng được khấu trừ đầu vào (từ 01/01/2026).
3. Bán cho hộ, cá nhân: 5% × 400 = 20.
4. Tự trồng bán ra: không chịu thuế.
5. Xuất khẩu đủ điều kiện: 0%.
6. Mứt là hàng đã chế biến: 1.500 × 8% = 120.
Tổng đầu ra = 140.
b) Doanh thu được khấu trừ = 600 + 400 + 700 + 1.500 = 3.200; tổng 4.000; tỷ lệ 80%.
Dùng chung: 40 × 80% = 32.
Xe tải: bù trừ công nợ theo hợp đồng, có biên bản được coi là thanh toán không dùng tiền mặt. Phần còn lại 110 từ 5 triệu đồng trả tiền mặt nên không được khấu trừ: 40 × 330 / 440 = 30.
Vườn thanh long dùng cho hàng không chịu thuế: 12 không được khấu trừ.
Tổng = 32 + 30 = 62.
c) Phải nộp = 140 − 62 = 78.
Khoản 2 không phải kê khai, tính nộp nên đầu vào vẫn được khấu trừ. Khoản 4 không chịu thuế nên đầu vào không được khấu trừ, tính vào chi phí.
BẪY: cùng là nông sản chưa chế biến nhưng cách tính thay đổi theo người bán, người mua và khâu bán.""","Khoản 1 Điều 5, Điều 9, 14 Luật Thuế GTGT (sđ Luật 149/2025/QH15, VBHN 114); Điều 26 NĐ 181/2025/NĐ-CP")

eq(.45+3+20+10,33.45); eq(.5+8,8.5)
E("gtgt","Bẫy thanh toán: bảy hóa đơn, hóa đơn nào được khấu trừ",30,"""
Tháng 11/2026 Công ty C (khấu trừ) nhận các hóa đơn, giá thanh toán đã gồm thuế, thuế suất 10%, đều phục vụ hoạt động chịu thuế:
1. Hóa đơn 4,95 trả tiền mặt.
2. Hai hóa đơn cùng ngày, cùng người bán: 3,3 và 2,2, đều trả tiền mặt.
3. Hóa đơn 88: Công ty nộp tiền mặt tại ngân hàng vào tài khoản của bên bán.
4. Hóa đơn 33: nhân viên quẹt thẻ cá nhân trả trước theo quy chế, ủy quyền của Công ty; Công ty chuyển khoản trả lại nhân viên.
5. Hóa đơn 220: bù trừ công nợ 165 theo hợp đồng và biên bản, còn lại chuyển khoản.
6. Hóa đơn 110 mua trả chậm, đến hạn 31/3/2027, chưa trả.
7. Hóa đơn bán hàng 50 của hộ kinh doanh, chuyển khoản.""",
["Xét từng hóa đơn: được khấu trừ bao nhiêu, vì sao?","Tính tổng thuế được khấu trừ và tổng thuế bị loại.","Ngày 31/3/2027 Công ty trả hóa đơn 6 bằng tiền mặt thì xử lý thế nào về GTGT và TNDN?"],
[(0,"4,95 dưới 5 triệu: khấu trừ 0,45",.3,.45),(0,"Cộng cùng ngày cùng người bán 5,5: loại 0,5",.5,5.5,.5),(0,"Nộp tiền mặt vào tài khoản bên bán không phải thanh toán không dùng tiền mặt: loại 8",.6,8),(0,"Thẻ cá nhân có ủy quyền, Công ty chuyển khoản trả lại: khấu trừ 3",.4,3),(0,"Bù trừ công nợ hợp lệ: khấu trừ 20",.4,20),(0,"Trả chậm chưa đến hạn: khấu trừ 10",.3,10),(0,"Hóa đơn bán hàng không có thuế GTGT để khấu trừ",.3,"hóa đơn bán hàng"),(1,"Được khấu trừ 33,45; bị loại 8,5",.5,33.45,8.5),(2,"Giảm 10 thuế đầu vào của kỳ trả tiền mặt",.4,"điều chỉnh giảm"),(2,"Giảm 100 chi phí được trừ của năm 2027",.4,100,2027)],
"""a) Ngưỡng là từ 5 triệu đồng, đã gồm thuế, cộng các lần mua cùng ngày của cùng người bán.
1. 4,95: dưới ngưỡng, khấu trừ 0,45.
2. 3,3 + 2,2 = 5,5: từ 5 triệu mà trả tiền mặt, loại 0,3 + 0,2 = 0,5.
3. Bên mua nộp tiền mặt vào tài khoản bên bán không được coi là chứng từ thanh toán không dùng tiền mặt: loại 8.
4. Ủy quyền cho người lao động trả không dùng tiền mặt, Công ty hoàn lại không dùng tiền mặt: khấu trừ 3.
5. Bù trừ công nợ có hợp đồng, biên bản và phần còn lại chuyển khoản: khấu trừ 20.
6. Chưa đến hạn thanh toán vẫn được khấu trừ 10.
7. Hóa đơn bán hàng không ghi thuế GTGT nên không có gì để khấu trừ; toàn bộ 50 tính vào giá mua.
b) Được khấu trừ = 0,45 + 3 + 20 + 10 = 33,45. Bị loại = 0,5 + 8 = 8,5.
c) GTGT: điều chỉnh giảm 10 thuế đầu vào vào kỳ trả tiền mặt.
TNDN: điều chỉnh giảm chi phí 100 vào kỳ tính thuế phát sinh việc trả tiền mặt, tức năm 2027, không sửa lại năm 2026.""","Điều 26 NĐ 181/2025/NĐ-CP (VBHN 67/2026); điểm c khoản 1 Điều 9 NĐ 320/2025/NĐ-CP (VBHN 74/2026)")

eq(5+24+31.5+2+6+50,118.5)
E("gtgt","Bẫy giá tính thuế: đại lý, gia công, trợ giá, tặng quà, tiền phạt",35,"""
Tháng 10/2026 Công ty D (khấu trừ), thuế suất đề cho 10%, giá chưa thuế:
1. Làm đại lý bán đúng giá cho hãng: bán được 1.000, hoa hồng 5%.
2. Nhận gia công: tiền công 200, vật liệu phụ của Công ty 40, nguyên liệu chính do bên thuê cung cấp 600.
3. Bán hàng 300, thu thêm phụ thu 15 theo hợp đồng.
4. Xuất 30 sản phẩm do Công ty làm ra để phân xưởng khác tiếp tục sản xuất hàng chịu thuế.
5. Tặng khách hàng 20 sản phẩm, giá bán 1/sản phẩm, không thuộc chương trình khuyến mại theo pháp luật thương mại.
6. Nhận 60 của hãng để làm dịch vụ bảo hành cho khách của hãng.
7. Thu 12 tiền phạt vi phạm hợp đồng của khách.
8. Thanh lý ô tô 5 chỗ đã dùng, giá 500; khi mua chỉ được khấu trừ một phần thuế.""",
["Xác định giá tính thuế và thuế đầu ra từng khoản.","Tính tổng thuế đầu ra.","Hãy phân biệt khoản 6 với khoản 7: vì sao cùng là tiền nhận được mà cách tính khác nhau?"],
[(0,"Đại lý: chỉ tính trên hoa hồng 50, thuế 5",.5,50,5),(0,"Gia công: 200 + 40 = 240, thuế 24, không tính nguyên liệu bên thuê",.6,240,24),(0,"Phụ thu nằm trong giá: 315, thuế 31,5",.4,315,31.5),(0,"Luân chuyển nội bộ để tiếp tục sản xuất: không tính thuế",.4,"nội bộ"),(0,"Tặng quà ngoài khuyến mại: 20, thuế 2",.4,2),(0,"Dịch vụ bảo hành 6; thanh lý ô tô tính trên toàn bộ 500, thuế 50",.5,6,50),(1,"Tổng 118,5",.4,118.5),(2,"Khoản 6 là tiền trả cho dịch vụ; khoản 7 không gắn với bán hàng, không phải kê khai",.5,"dịch vụ","không phải kê khai")],
"""a) 1. Đại lý bán đúng giá: hàng là của hãng, đại lý tính thuế trên hoa hồng 1.000 × 5% = 50; thuế 5.
2. Gia công: giá gồm tiền công, nhiên liệu, vật liệu phụ: 200 + 40 = 240; thuế 24. Nguyên liệu 600 của bên thuê không tính.
3. Phụ thu bên bán được hưởng nằm trong giá tính thuế: 300 + 15 = 315; thuế 31,5.
4. Luân chuyển nội bộ để tiếp tục sản xuất: không phải tính thuế.
5. Tặng không theo chương trình khuyến mại đúng luật: tính như bán hàng cùng loại 20 × 1 = 20; thuế 2.
6. Nhận tiền để làm dịch vụ bảo hành cho hãng: doanh thu dịch vụ 60; thuế 6.
7. Tiền phạt vi phạm hợp đồng: không phải kê khai, tính nộp thuế.
8. Bán ô tô đã dùng: tính trên toàn bộ giá bán 500; thuế 50. Việc bị giới hạn khấu trừ khi mua không làm giảm giá tính thuế khi bán.
b) Tổng = 5 + 24 + 31,5 + 2 + 6 + 50 = 118,5.
c) Khoản 6 là tiền trả cho việc Công ty thực hiện dịch vụ, tức có cung cấp dịch vụ chịu thuế. Khoản 7 là khoản bồi thường, không phải tiền bán hàng, cung cấp dịch vụ nên không phải kê khai.
MẸO: hỏi "Công ty có giao hàng hay làm dịch vụ gì để đổi lấy khoản tiền này không?" Có thì tính thuế.""",L)
