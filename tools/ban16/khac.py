T1="Luật Thuế TTĐB 66/2025/QH15 (VBHN 111); NĐ 360/2025/NĐ-CP"; G1="Luật Thuế GTGT (VBHN 114)"
eq(5000*.33/1.65*.65,650); eq(2000*.27/1.35*.35,140); eq(300*6/10,180); eq(5000*.33/1.7*.7,679.4118); eq(2000*.27/1.4*.4,154.2857)
E("khac","TTĐB nhà máy rượu, khấu trừ nguyên liệu, thuế suất 2027",40,"""
Công ty A sản xuất rượu, tháng 11/2026:
1. Bán 5.000 chai rượu 40 độ, giá chưa GTGT 0,33/chai (thuế suất TTĐB 65%).
2. Bán 2.000 chai rượu 15 độ, giá chưa GTGT 0,27/chai (thuế suất TTĐB 35%).
3. Mua 10.000 lít rượu nguyên liệu, đã trả TTĐB 300 ở khâu trước, có chứng từ hợp lệ; 6.000 lít đã dùng cho số rượu 40 độ đã bán.
Không có thuế BVMT.""",
["Tính giá tính thuế TTĐB và TTĐB đầu ra của từng loại.","Tính TTĐB được khấu trừ và số phải nộp.","Từ 01/01/2027 thuế suất hai loại là 70% và 40%. Nếu giữ nguyên giá bán, sản lượng thì TTĐB đầu ra là bao nhiêu? Nhận xét về doanh thu thuần của Công ty.","GTGT đầu ra tháng 11 (thuế suất 10%)."],
[(0,"Rượu 40 độ: 0,33 / 1,65 = 0,2; thuế 650",.6,"0,2",650),(0,"Rượu 15 độ: 0,27 / 1,35 = 0,2; thuế 140",.6,140),(1,"Khấu trừ theo số đã dùng cho hàng đã bán: 300 × 6.000 / 10.000 = 180",.6,180),(1,"Phải nộp 790 − 180 = 610",.4,790,610),(2,"Năm 2027: 679,412 + 154,286 = 833,697",.6,679.412,154.286,833.697),(2,"Thuế tăng 43,697, doanh thu thuần giảm tương ứng",.4,43.697),(3,"(1.650 + 540) × 10% = 219",.4,219)],
"""a) Giá tính thuế TTĐB = giá bán chưa GTGT / (1 + thuế suất).
Rượu 40 độ: 0,33 / 1,65 = 0,2/chai; TTĐB = 5.000 × 0,2 × 65% = 650.
Rượu 15 độ: 0,27 / 1,35 = 0,2/chai; TTĐB = 2.000 × 0,2 × 35% = 140.
Tổng 790.
b) Chỉ khấu trừ TTĐB của nguyên liệu tương ứng với số rượu đã bán: 300 × 6.000 / 10.000 = 180. Phải nộp = 790 − 180 = 610.
c) Rượu 40 độ: 1.650 / 1,7 × 70% = 679,412. Rượu 15 độ: 540 / 1,4 × 40% = 154,286. Tổng 833,697 (làm tròn từ số chưa làm tròn).
TTĐB tăng 43,697. Giá bán không đổi thì doanh thu thuần giảm đúng bằng số thuế tăng, nên Công ty phải tính lại giá bán.
d) Doanh thu = 5.000 × 0,33 + 2.000 × 0,27 = 1.650 + 540 = 2.190. GTGT = 219.""",T1+"; "+G1)

eq(600*.35,210); eq(810*.1,81); eq(750*.28,210); eq(900*1.03*.1,92.7); eq(491+556+419.7,1466.7)
E("khac","Nhập khẩu ô tô xăng, hybrid và xe điện",40,"""
Công ty B nhập khẩu 3 ô tô 5 chỗ, thuế suất thuế nhập khẩu đề cho 50%, GTGT 10%:
– Xe X chạy xăng 1.400 cm³, trị giá tính thuế 400; TTĐB 35%.
– Xe Y hybrid đủ điều kiện, 1.800 cm³, trị giá 500; xe xăng cùng loại chịu TTĐB 40%, hybrid bằng 70% mức của xe xăng.
– Xe Z chạy điện bằng pin, trị giá 600; TTĐB 3%.""",
["Tính thuế nhập khẩu, TTĐB, GTGT của từng xe.","Tổng thuế khâu nhập khẩu. Tính tỷ lệ tổng thuế trên trị giá của từng xe.","Công ty B mua xe Z làm xe cho giám đốc: GTGT khâu nhập khẩu được khấu trừ bao nhiêu? Vì sao?"],
[(0,"Xe X: NK 200; TTĐB 210; GTGT 81",.7,200,210,81),(0,"Xe Y: thuế suất 28%; NK 250; TTĐB 210; GTGT 96",.8,"28%",250,96),(0,"Xe Z: NK 300; TTĐB 27; GTGT 92,7",.7,300,27,92.7),(1,"Tổng 491 + 556 + 419,7 = 1.466,7",.5,1466.7),(1,"Tỷ lệ 122,75%; 111,2%; 69,95%",.4,122.75,111.2,69.95),(2,"Giá tính GTGT 927, dưới 1.600: khấu trừ đủ 92,7",.5,927,1600)],
"""a) Xe X: NK = 400 × 50% = 200. TTĐB = 600 × 35% = 210. GTGT = 810 × 10% = 81. Tổng 491.
Xe Y: thuế suất TTĐB = 40% × 70% = 28%. NK = 250. TTĐB = 750 × 28% = 210. GTGT = 960 × 10% = 96. Tổng 556.
Xe Z: NK = 300. TTĐB = 900 × 3% = 27. GTGT = 927 × 10% = 92,7. Tổng 419,7.
b) Tổng = 491 + 556 + 419,7 = 1.466,7.
Tỷ lệ trên trị giá: X 491 / 400 = 122,75%; Y 556 / 500 = 111,2%; Z 419,7 / 600 = 69,95%.
c) Ô tô đến 9 chỗ chỉ bị khống chế khấu trừ phần giá vượt 1.600. Giá chưa thuế của xe Z là 927 nên được khấu trừ đủ 92,7, nếu xe dùng cho hoạt động chịu thuế GTGT và có chứng từ nộp thuế.""",T1+"; Luật Thuế XNK 107/2016/QH13; "+G1)

eq(70*14*.1,98); eq(98-84,14); eq(132-107.8,24.2)
E("khac","TTĐB hàng nhập khẩu bán trong nước: khấu trừ và giới hạn",40,"""
Công ty C nhập khẩu 100 máy điều hòa thuộc diện chịu TTĐB, trị giá tính thuế 10/máy. Thuế suất đề cho: nhập khẩu 20%, TTĐB 10%, GTGT 10%. Trong tháng bán 70 máy, giá chưa GTGT 15,4/máy.""",
["Tính thuế nhập khẩu, TTĐB, GTGT khâu nhập khẩu.","Tính TTĐB khâu bán ra, số được khấu trừ và số còn phải nộp.","Tính kết quả thuế GTGT trong tháng.","Nếu bán 70 máy với giá 11/máy thì TTĐB được khấu trừ tối đa bao nhiêu?","Công ty thương mại D mua lại của Công ty C rồi bán lẻ có phải nộp TTĐB không?"],
[(0,"NK 200; TTĐB 120; GTGT 132",.7,200,120,132),(1,"Giá tính thuế 15,4 / 1,1 = 14; TTĐB 98",.5,14,98),(1,"Khấu trừ 120 × 70/100 = 84; còn phải nộp 14",.6,84),(2,"Đầu ra 107,8; còn được khấu trừ 24,2",.5,107.8,24.2),(3,"TTĐB bán ra 70, nhỏ hơn 84: chỉ khấu trừ tối đa 70",.6,70),(4,"Không: TTĐB chỉ thu ở khâu sản xuất, nhập khẩu",.4,"không phải nộp|không nộp")],
"""a) Trị giá 100 × 10 = 1.000. NK = 200. TTĐB = 1.200 × 10% = 120. GTGT = 1.320 × 10% = 132.
b) Giá tính TTĐB = 15,4 / (1 + 10%) = 14/máy. TTĐB bán ra = 70 × 14 × 10% = 98.
Khấu trừ TTĐB khâu nhập khẩu tương ứng số máy đã bán: 120 × 70 / 100 = 84. Còn phải nộp = 98 − 84 = 14.
c) GTGT đầu ra = 70 × 15,4 × 10% = 107,8. Đầu vào khâu nhập khẩu 132 được khấu trừ toàn bộ, không phụ thuộc số máy đã bán. Còn được khấu trừ = 132 − 107,8 = 24,2.
d) Giá tính thuế = 11 / 1,1 = 10; TTĐB bán ra = 70 × 10 × 10% = 70. Số khấu trừ tối đa bằng số TTĐB khâu bán ra nên chỉ được trừ 70, không phải nộp thêm. Phần 14 vượt không được khấu trừ mà hạch toán vào chi phí theo quy định.
e) Công ty D không phải nộp: thuế TTĐB chỉ thu một lần ở khâu sản xuất, nhập khẩu hoặc kinh doanh dịch vụ. Cơ sở thương mại mua đi bán lại không nộp.""",T1+"; "+G1)

eq(205+50+190+30,475)
E("khac","Thuế bảo vệ môi trường: túi ni lông, dầu, xăng E5, than",35,"""
Tháng 11/2026 (mức thuế đề cho):
1. Công ty E sản xuất 5.000 kg túi ni lông thuộc diện chịu thuế: bán trong nước 4.000 kg, biếu tặng 100 kg, trực tiếp xuất khẩu 900 kg. Mức thuế 50.000 đồng/kg.
2. Công ty F nhập khẩu 50.000 lít dầu diesel, mức 1.000 đồng/lít.
3. Công ty F sản xuất, bán 100.000 lít xăng E5 (5% etanol), mức thuế xăng 2.000 đồng/lít.
4. Công ty H khai thác, bán trong nước 2.000 tấn than, mức 15.000 đồng/tấn.""",
["Tính thuế BVMT của từng khoản và tổng cộng.","Vì sao thuế BVMT không phụ thuộc giá bán? Thu mấy lần?","Thuế BVMT ảnh hưởng thế nào đến giá tính thuế GTGT và TTĐB?"],
[(0,"Túi ni lông: 4.100 × 50.000 = 205; xuất khẩu không chịu",.7,4100,205,"xuất khẩu"),(0,"Dầu diesel: 50",.4,50),(0,"Xăng E5: 95.000 lít gốc hóa thạch × 2.000 = 190",.6,95000,190),(0,"Than: 30; tổng 475",.5,30,475),(1,"Mức thuế tuyệt đối trên số lượng; thu một lần khi sản xuất hoặc nhập khẩu",.5,"tuyệt đối","một lần"),(2,"Giá tính GTGT đã gồm BVMT; giá tính TTĐB hàng trong nước trừ BVMT",.6,"gồm","trừ")],
"""a) 1. Túi ni lông bán trong nước và biếu tặng: 4.000 + 100 = 4.100 kg × 50.000 đồng = 205 triệu đồng. Hàng trực tiếp xuất khẩu không chịu thuế BVMT.
2. Dầu diesel: 50.000 × 1.000 = 50 triệu đồng.
3. Xăng E5 chỉ tính phần gốc hóa thạch 95%: 100.000 × 95% = 95.000 lít × 2.000 = 190 triệu đồng.
4. Than: 2.000 × 15.000 = 30 triệu đồng.
Tổng = 205 + 50 + 190 + 30 = 475 triệu đồng.
b) Thuế BVMT tính bằng số lượng × mức thuế tuyệt đối trên một đơn vị nên không phụ thuộc giá. Thuế chỉ thu một lần, khi sản xuất hoặc nhập khẩu.
c) Giá tính thuế GTGT là giá đã gồm thuế BVMT. Với hàng sản xuất trong nước vừa chịu BVMT vừa chịu TTĐB, giá tính TTĐB = (giá bán chưa GTGT trừ thuế BVMT) / (1 + thuế suất TTĐB).
Lưu ý: mức thuế xăng dầu do nghị quyết từng năm quy định, cần kiểm tra lại trước kỳ thi 2027.""","Luật Thuế BVMT 57/2010/QH12; NQ 109/2025/UBTVQH15; "+T1)

eq(30000*.12*.1,360); eq(15000*.22*.1,330); eq(10000*.04*.07,28); eq(360+330+28,718)
E("khac","Thuế tài nguyên: giá bán, giá UBND tỉnh và cước vận chuyển",35,"""
Tháng 10/2026 Công ty K khai thác:
1. 30.000 m³ cát, bán tại bến, giá chưa GTGT 120.000 đồng/m³; giá do UBND cấp tỉnh quy định 100.000 đồng/m³; thuế suất 10%.
2. 15.000 m³ đá, bán tại công trình của khách, giá chưa GTGT 250.000 đồng/m³ trong đó cước vận chuyển từ mỏ 30.000 đồng/m³, ghi riêng trên hóa đơn; giá UBND cấp tỉnh 200.000 đồng/m³; thuế suất 10%.
3. 10.000 m³ đất dùng san lấp mặt bằng của chính Công ty; giá UBND cấp tỉnh 40.000 đồng/m³; thuế suất 7%.""",
["Xác định giá tính thuế đơn vị của từng loại.","Tính thuế tài nguyên phải nộp.","Thuế tài nguyên xử lý thế nào khi tính thuế TNDN? Người mua cát về bán lại có nộp thuế tài nguyên không?"],
[(0,"Cát: giá bán 120.000 cao hơn giá UBND nên dùng 120.000",.5,120000),(0,"Đá: trừ cước vận chuyển còn 220.000",.6,220000),(0,"Đất tự dùng: theo giá UBND 40.000",.5,40000),(1,"Cát 360; đá 330; đất 28",.7,360,330,28),(1,"Tổng 718",.3,718),(2,"Được tính vào chi phí được trừ",.4,"chi phí"),(2,"Người mua bán lại không nộp, chỉ tổ chức, cá nhân khai thác nộp",.4,"khai thác")],
"""a) Giá tính thuế là giá bán đơn vị tại nơi khai thác, chưa GTGT, không thấp hơn giá UBND cấp tỉnh quy định.
1. Cát: 120.000 đồng/m³ (cao hơn 100.000).
2. Đá: loại cước vận chuyển ghi riêng: 250.000 − 30.000 = 220.000 đồng/m³ (cao hơn 200.000).
3. Đất tự dùng không có giá bán: theo giá UBND cấp tỉnh 40.000 đồng/m³.
b) Cát: 30.000 × 120.000 × 10% = 360 triệu đồng.
Đá: 15.000 × 220.000 × 10% = 330 triệu đồng.
Đất: 10.000 × 40.000 × 7% = 28 triệu đồng.
Tổng 718 triệu đồng.
c) Thuế tài nguyên là chi phí được trừ khi tính thuế TNDN. Chỉ tổ chức, cá nhân khai thác tài nguyên phải nộp; người mua về bán lại không nộp.""","Luật Thuế tài nguyên (VBHN 23)")

eq(40000*26200/1e6,1048); eq(970*.15,145.5); eq((970+145.5)*.1,111.55); eq((1048+104.8)*.1,115.28); eq(100+145.5+104.8+111.55+115.28,577.13)
E("khac","Xuất khẩu, nhập khẩu, gia công và tạm nhập tái xuất",40,"""
Tháng 11/2026 Công ty M:
1. Xuất khẩu lô gỗ, giá FOB 2.000; thuế suất thuế xuất khẩu đề cho 5%.
2. Nhập khẩu hàng Z: giá FOB nước xuất khẩu 900, cước vận tải quốc tế 60, bảo hiểm 10; thuế nhập khẩu 15%, GTGT 10%.
3. Nhập khẩu hàng T: giá CIF 40.000 USD, tỷ giá tính thuế 26.200 đồng/USD; thuế nhập khẩu 10%, GTGT 10%.
4. Nhập nguyên liệu 1.500 để gia công cho nước ngoài, xuất trả thành phẩm đúng hạn.
5. Tạm nhập máy trưng bày hội chợ 800, tái xuất đúng thời hạn.""",
["Khoản nào được miễn thuế nhập khẩu?","Tính thuế xuất khẩu, nhập khẩu của khoản 1, 2, 3.","Tính GTGT khâu nhập khẩu của khoản 2, 3 và tổng thuế phải nộp hải quan.","Nêu thời điểm tính thuế và thứ tự tính các loại thuế với hàng nhập khẩu."],
[(0,"Nguyên liệu gia công và hàng tạm nhập tái xuất đúng hạn",.5,"gia công","tạm nhập"),(1,"Xuất khẩu tính theo FOB: 2.000 × 5% = 100",.4,100),(1,"Hàng Z: trị giá CIF 970; thuế 145,5",.6,970,145.5),(1,"Hàng T: trị giá 1.048; thuế 104,8",.5,1048,104.8),(2,"GTGT 111,55 và 115,28",.6,111.55,115.28),(2,"Tổng 577,13",.3,577.13),(3,"Ngày đăng ký tờ khai hải quan",.3,"đăng ký tờ khai"),(3,"Nhập khẩu → TTĐB → BVMT → GTGT",.3,"TTĐB")],
"""a) Khoản 4: nguyên liệu nhập khẩu để gia công hàng xuất khẩu. Khoản 5: hàng tạm nhập, tái xuất đúng thời hạn để dự hội chợ. Cả hai được miễn thuế nhập khẩu.
b) 1. Xuất khẩu tính theo giá FOB: 2.000 × 5% = 100.
2. Nhập khẩu tính theo giá đến cửa khẩu nhập đầu tiên (CIF): 900 + 60 + 10 = 970; thuế = 970 × 15% = 145,5.
3. 40.000 × 26.200 = 1.048 triệu đồng; thuế = 104,8.
c) GTGT hàng Z = (970 + 145,5) × 10% = 111,55. GTGT hàng T = (1.048 + 104,8) × 10% = 115,28. Hàng xuất khẩu GTGT 0%.
Tổng = 100 + 145,5 + 104,8 + 111,55 + 115,28 = 577,13.
d) Thời điểm tính thuế là thời điểm đăng ký tờ khai hải quan. Thứ tự: thuế nhập khẩu → TTĐB (nếu có) → BVMT (nếu có) → GTGT; thuế tính sau cộng các thuế trước vào giá.""","Luật Thuế XNK 107/2016/QH13; "+G1)

eq(2400/1.2*.2,400); eq(840/1.4*.4,240); eq(390/1.3*.3,90); eq(400+240+90,730); eq((2400+840+390+500)*.1,413)
E("khac","Dịch vụ chịu TTĐB: golf, vũ trường, mát-xa",35,"""
Tháng 10/2026 Công ty N kinh doanh khu nghỉ dưỡng (giá chưa GTGT, đã gồm TTĐB nếu có; thuế suất GTGT 10%):
1. Bán thẻ hội viên và vé chơi golf 2.400 (TTĐB 20%).
2. Vũ trường: tiền vé 700; đồ uống bán kèm trong vũ trường 140 (TTĐB 40%).
3. Mát-xa 390 (TTĐB 30%).
4. Nhà hàng riêng, hạch toán riêng: ăn uống 500.""",
["Tính TTĐB của từng hoạt động và tổng cộng. Giải thích cách xử lý đồ uống.","Tính GTGT đầu ra.","Các dịch vụ chịu TTĐB có được giảm GTGT còn 8% trong năm 2026 không?","So sánh TTĐB và GTGT: cách tính giá, số lần thu, khấu trừ."],
[(0,"Golf: 2.400 / 1,2 = 2.000; thuế 400",.5,2000,400),(0,"Vũ trường: gồm cả đồ uống bán kèm: 840 / 1,4 = 600; thuế 240",.7,840,600,240),(0,"Mát-xa: 300; thuế 90",.4,300,90),(0,"Nhà hàng không chịu TTĐB; tổng 730",.4,730),(1,"(2.400 + 840 + 390 + 500) × 10% = 413",.5,413),(2,"Không: hàng hóa, dịch vụ chịu TTĐB bị loại trừ",.4,"loại trừ|không được giảm"),(3,"TTĐB thu một lần, nằm trong giá tính GTGT; GTGT thu ở mọi khâu, được khấu trừ đầu vào",.6,"một lần","khấu trừ")],
"""a) Giá tính thuế = giá chưa GTGT / (1 + thuế suất TTĐB).
1. Golf: 2.400 / 1,2 = 2.000; TTĐB = 400.
2. Vũ trường: doanh thu tính thuế gồm toàn bộ doanh thu trong vũ trường, kể cả đồ uống, dịch vụ đi kèm: (700 + 140) = 840; 840 / 1,4 = 600; TTĐB = 240.
3. Mát-xa: 390 / 1,3 = 300; TTĐB = 90.
4. Nhà hàng hạch toán riêng: không chịu TTĐB.
Tổng = 400 + 240 + 90 = 730.
b) GTGT tính trên giá đã gồm TTĐB: (2.400 + 840 + 390 + 500) × 10% = 413.
c) Không. Hàng hóa, dịch vụ chịu TTĐB thuộc nhóm loại trừ, vẫn áp dụng 10%.
d) TTĐB chỉ đánh vào một số mặt hàng, thu một lần ở khâu sản xuất, nhập khẩu, kinh doanh dịch vụ; giá tính thuế chưa gồm TTĐB. GTGT đánh rộng, thu ở mọi khâu, giá tính thuế đã gồm TTĐB; đầu vào được khấu trừ rộng rãi, còn TTĐB chỉ khấu trừ phần nguyên liệu hoặc hàng nhập khẩu tương ứng số đã bán.""",T1+"; "+G1)
