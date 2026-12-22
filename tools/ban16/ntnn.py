L="NĐ 320/2025/NĐ-CP (khoản 3 Điều 12); TT 20/2026/TT-BTC; TT 69/2025/TT-BTC"
eq((1050-52.5)*.05,49.875); eq(1050-52.5-49.875,947.625); eq(947.625/.95,997.5); eq(997.5/.95,1050)
E("ntnn","So sánh hợp đồng giá gross và giá net",40,"""
Công ty A (GTGT khấu trừ) thuê tổ chức nước ngoài không có cơ sở thường trú làm dịch vụ kỹ thuật tại Việt Nam. Tỷ lệ GTGT 5%, TNDN 5%. Hai phương án:
– Phương án 1 (gross): giá hợp đồng 1.050, đã gồm mọi loại thuế, bên Việt Nam khấu trừ thuế trước khi trả.
– Phương án 2 (net): nhà thầu nhận đủ 947,625, Công ty A chịu thuế.
Quy ước của đề: doanh thu tính thuế TNDN không gồm thuế GTGT.""",
["Phương án 1: tính GTGT, TNDN và số tiền trả nhà thầu.","Phương án 2: quy đổi và tính GTGT, TNDN.","So sánh hai phương án về số thuế, tổng tiền chi ra.","Bên Việt Nam xử lý GTGT, TNDN nộp thay ở mỗi phương án thế nào khi tính thuế của mình?"],
[(0,"GTGT = 1.050 × 5% = 52,5",.5,52.5),(0,"TNDN = (1.050 − 52,5) × 5% = 49,875",.5,49.875),(0,"Trả nhà thầu 947,625",.4,947.625),(1,"Doanh thu tính TNDN = 947,625 / 0,95 = 997,5; TNDN 49,875",.6,997.5),(1,"Doanh thu tính GTGT = 997,5 / 0,95 = 1.050; GTGT 52,5",.5,1050),(2,"Kết quả như nhau, tổng chi 1.050, thuế 102,375",.5,102.375),(3,"GTGT nộp thay được khấu trừ theo chứng từ nộp thuế",.4,"khấu trừ"),(3,"TNDN: net được tính vào chi phí; gross đã nằm trong giá hợp đồng, trừ vào tiền trả nhà thầu",.5,"chi phí")],
"""a) GTGT = 1.050 × 5% = 52,5. TNDN = (1.050 − 52,5) × 5% = 997,5 × 5% = 49,875. Trả nhà thầu = 1.050 − 52,5 − 49,875 = 947,625.
b) Bước 1: doanh thu tính TNDN = 947,625 / (1 − 5%) = 997,5; TNDN = 49,875.
Bước 2: doanh thu tính GTGT = 997,5 / (1 − 5%) = 1.050; GTGT = 52,5.
c) Hai phương án cho cùng số thuế 102,375 và cùng tổng tiền chi ra 1.050, vì quy đổi net chính là phép tính ngược của gross. Khác nhau ở bên nào chịu rủi ro khi tỷ lệ thuế thay đổi: gross là nhà thầu, net là bên Việt Nam.
d) GTGT 52,5: cả hai phương án được khấu trừ đầu vào theo chứng từ nộp thuế nếu phục vụ hoạt động chịu thuế.
TNDN: hợp đồng net thì khoản nộp thay 49,875 được tính vào chi phí được trừ. Hợp đồng gross thì khấu trừ vào tiền trả nhà thầu, chi phí của Công ty A là giá hợp đồng chưa GTGT 997,5, không cộng thêm thuế.""",L)

eq(400/.95*.05,21.0526); eq(485*.02,9.7); eq(20+21.0526+20+15+9.7,85.7526)
E("ntnn","Quảng cáo trực tuyến, phần mềm, vận tải, đào tạo",40,"""
Tháng 10/2026 Công ty B trả tiền cho các tổ chức nước ngoài không có cơ sở thường trú (nộp theo tỷ lệ %):
1. Quảng cáo trên mạng xã hội nhắm khách hàng tại Việt Nam: giá net 380. Đề cho GTGT 5%, TNDN 5%.
2. Bản quyền phần mềm: giá gross 200, nhà thầu chịu thuế.
3. Vận chuyển hàng trong nội địa Việt Nam: giá gross 500 đã gồm thuế. GTGT 3%, TNDN 2%.
4. Đào tạo trực tiếp cho nhân viên tại Singapore: 150.
5. Mua hàng 900, giao tại cảng nước ngoài, không kèm dịch vụ tại Việt Nam.
Doanh thu tính TNDN không gồm GTGT.""",
["Khoản nào không thuộc đối tượng áp dụng thuế nhà thầu? Vì sao?","Tính GTGT, TNDN của các khoản còn lại.","Tổng thuế nộp thay và số tiền thực trả của khoản 2, khoản 3."],
[(0,"Khoản 4: đào tạo thực hiện ở nước ngoài",.4,"đào tạo"),(0,"Khoản 5: giao hàng ở nước ngoài, không kèm dịch vụ tại Việt Nam",.4,"không kèm dịch vụ"),(1,"Quảng cáo: TNDN 400 × 5% = 20; GTGT 21,053",.7,400,21.053),(1,"Phần mềm: không chịu GTGT; TNDN 200 × 10% = 20",.6,"không chịu",20),(1,"Vận tải: GTGT 500 × 3% = 15",.4,15),(1,"Vận tải: TNDN (500 − 15) × 2% = 9,7",.5,485,9.7),(2,"Tổng 85,753",.4,85.753),(2,"Thực trả: phần mềm 180; vận tải 475,3",.4,180,475.3)],
"""a) Khoản 4: đào tạo thực hiện ở nước ngoài không áp dụng (đào tạo trực tuyến thì vẫn chịu thuế).
Khoản 5: hàng giao ở nước ngoài, không kèm dịch vụ tại Việt Nam nên không áp dụng.
b) 1. Quảng cáo trên internet vẫn chịu thuế. Doanh thu tính TNDN = 380 / 0,95 = 400; TNDN = 20. Doanh thu tính GTGT = 400 / 0,95 = 421,053; GTGT = 21,053.
2. Phần mềm không chịu GTGT; bản quyền áp TNDN 10%: 200 × 10% = 20.
3. GTGT = 500 × 3% = 15. TNDN = (500 − 15) × 2% = 485 × 2% = 9,7.
c) Tổng = 20 + 21,053 + 20 + 15 + 9,7 = 85,753.
Thực trả: khoản 2 là 200 − 20 = 180; khoản 3 là 500 − 15 − 9,7 = 475,3.
Lưu ý: dịch vụ số qua nền tảng số đang có hướng dẫn khác nhau về tỷ lệ GTGT khấu trừ (5% hoặc 10%); làm bài theo tỷ lệ đề cho.""",L)

eq(50+60+24,134); eq(1000/.95*.05+1200/.95*.05,115.7895); eq(8200*.05,410); eq(8200/.95*.05,431.5789)
E("ntnn","Hợp đồng nhiều hoạt động: tách riêng và không tách riêng",45,"""
Công ty C ký hợp đồng với nhà thầu nước ngoài xây dây chuyền, giá chưa gồm GTGT nhưng đã gồm TNDN: thiết kế 1.000; máy móc 6.000 (nhập khẩu, GTGT đã nộp ở khâu nhập khẩu nên không tính lại); lắp đặt không bao thầu nguyên vật liệu 1.200. Tỷ lệ GTGT | TNDN: thiết kế 5% | 5%; máy móc TNDN 1%; lắp đặt 5% | 2%.""",
["Hợp đồng tách riêng giá trị từng phần: tính TNDN, GTGT.","Hợp đồng chỉ ghi tổng giá 8.200, không tách riêng, áp mức cao nhất 5% | 5% trên toàn bộ: tính TNDN, GTGT.","Chênh lệch và lời khuyên khi soạn hợp đồng."],
[(0,"TNDN: 50 + 60 + 24 = 134",.7,50,60,24,134),(0,"GTGT thiết kế: 1.000 / 0,95 × 5% = 52,632",.5,52.632),(0,"GTGT lắp đặt: 1.200 / 0,95 × 5% = 63,158; tổng 115,789",.6,63.158,115.789),(1,"TNDN 8.200 × 5% = 410",.4,410),(1,"GTGT 8.200 / 0,95 × 5% = 431,579",.5,431.579),(2,"Chênh 841,579 − 249,789 = 591,79",.4,591.79),(2,"Tách riêng giá trị máy móc, dịch vụ, lắp đặt trong hợp đồng",.5,"tách riêng")],
"""a) TNDN: thiết kế 1.000 × 5% = 50; máy móc 6.000 × 1% = 60; lắp đặt 1.200 × 2% = 24; tổng 134.
GTGT: thiết kế 1.000 / (1 − 5%) × 5% = 52,632; lắp đặt 1.200 / (1 − 5%) × 5% = 63,158; máy móc đã nộp GTGT khâu nhập khẩu. Tổng 115,789.
Tổng thuế = 249,789 (làm tròn).
b) Không tách riêng được: áp tỷ lệ cao nhất trên toàn bộ giá trị.
TNDN = 8.200 × 5% = 410. GTGT = 8.200 / 0,95 × 5% = 431,579. Tổng 841,579.
c) Chênh lệch = 841,579 − 249,789 = 591,79. Khi soạn hợp đồng cần tách riêng giá trị máy móc, thiết kế, lắp đặt, có phụ lục giá, để áp tỷ lệ của từng hoạt động.""",L)

eq(700/.95*.05,36.8421); eq((dt.date(2026,11,4)-dt.date(2026,10,16)).days,19); eq(round(36.842*.0003*19,3),.21)
E("ntnn","Lãi vay nước ngoài net và nộp thuế chậm",35,"""
Công ty D vay ngân hàng nước ngoài 20.000, lãi suất 7%/năm, trả lãi 6 tháng một lần, hợp đồng ghi lãi net (bên vay chịu thuế). Ngày 05/10/2026 trả kỳ lãi đầu 700. Công ty khai thuế theo từng lần thanh toán. Đến 04/11/2026 mới nộp hồ sơ khai và nộp tiền thuế. Không có tình tiết tăng nặng, giảm nhẹ.""",
["Lãi vay chịu những loại thuế nào? Tính số thuế nộp thay kỳ đầu.","Xác định hạn nộp, tính tiền chậm nộp và tiền phạt chậm nộp hồ sơ.","Chi phí lãi vay được tính vào chi phí của Công ty D là bao nhiêu? Khoản phạt và tiền chậm nộp có được trừ không?"],
[(0,"Cấp tín dụng không chịu GTGT; TNDN 5%",.5,"không chịu","5%"),(0,"Quy đổi 700 / 0,95 = 736,842; TNDN 36,842",.6,736.842,36.842),(1,"Hạn: 10 ngày, chậm nhất 15/10/2026",.4,"15/10"),(1,"Chậm 19 ngày: 36,842 × 0,03% × 19 = 0,21",.6,"19 ngày",.21),(1,"Hồ sơ chậm 20 ngày: khung 2–5, trung bình 3,5",.5,3.5),(2,"Chi phí 736,842 gồm lãi trả và thuế nộp thay",.5,736.842),(2,"Tiền phạt, tiền chậm nộp không được trừ",.4,"không được trừ")],
"""a) Cấp tín dụng thuộc đối tượng không chịu GTGT. Lãi vay chịu TNDN 5%.
Doanh thu tính thuế = 700 / (1 − 5%) = 736,842. TNDN = 36,842.
b) Khai theo từng lần thanh toán: chậm nhất ngày thứ 10 kể từ ngày phát sinh, tức 15/10/2026.
Số ngày chậm nộp tiền: từ 16/10 đến 03/11/2026 là 19 ngày. Tiền chậm nộp = 36,842 × 0,03% × 19 = 0,21.
Hồ sơ nộp ngày 04/11, chậm 20 ngày (16/10 đến 04/11): khung 2–5 triệu đồng, mức trung bình 3,5 triệu đồng.
c) Hợp đồng net nên thuế nộp thay được tính vào chi phí: 700 + 36,842 = 736,842 (nếu khoản vay phục vụ kinh doanh và không bị khống chế khác).
Tiền phạt vi phạm hành chính và tiền chậm nộp không được trừ khi tính thuế TNDN.""",L+"; NĐ 252/2026/NĐ-CP; NĐ 125/2020/NĐ-CP (VBHN 27/2026)")

eq(1000/.95*.05,52.6316); eq((500-25)*.05,23.75); eq(20+52.6316+25+23.75+8+60,189.3816)
E("ntnn","Thuê tàu biển, thuê máy, chuyển nhượng chứng khoán và vốn góp",40,"""
Năm 2026, các khoản liên quan tổ chức nước ngoài không có cơ sở thường trú:
1. Công ty E thuê tàu biển, giá net 980. TNDN 2%, đề cho GTGT 5%.
2. Công ty E thuê giàn khoan, giá gross 500 đã gồm thuế. TNDN 5%, GTGT 5%; doanh thu tính TNDN không gồm GTGT.
3. Quỹ nước ngoài F bán cổ phiếu niêm yết thu 8.000, giá mua 8.500.
4. Công ty nước ngoài G bán phần vốn góp tại Công ty E giá 3.000, giá vốn 2.200.""",
["Tính thuế của từng khoản.","Vì sao quỹ F bán lỗ vẫn nộp thuế?","So sánh thuế khoản 4 với cách tính cũ 20% trên lãi.","Tổng số thuế của 4 khoản."],
[(0,"Tàu biển: 980 / 0,98 = 1.000; TNDN 20",.5,1000,20),(0,"Tàu biển: GTGT 1.000 / 0,95 × 5% = 52,632",.5,52.632),(0,"Giàn khoan: GTGT 25; TNDN 475 × 5% = 23,75",.6,25,23.75),(0,"Cổ phiếu: 8.000 × 0,1% = 8",.5,8),(0,"Vốn góp: 3.000 × 2% = 60",.5,60),(1,"Thuế tính theo tỷ lệ trên doanh thu, không theo lãi",.4,"doanh thu"),(2,"Cách cũ: 800 × 20% = 160, cao hơn 100",.5,160),(3,"Tổng 189,382",.3,189.382)],
"""a) 1. Thuê tàu biển TNDN 2%: doanh thu tính TNDN = 980 / (1 − 2%) = 1.000; TNDN = 20. Doanh thu tính GTGT = 1.000 / 0,95 = 1.052,632; GTGT = 52,632.
2. Giàn khoan: GTGT = 500 × 5% = 25; TNDN = (500 − 25) × 5% = 23,75.
3. Chuyển nhượng chứng khoán 0,1% doanh thu: 8.000 × 0,1% = 8; không chịu GTGT.
4. Chuyển nhượng vốn 2% doanh thu: 3.000 × 2% = 60; không chịu GTGT.
b) Thuế được tính theo tỷ lệ % trên doanh thu chuyển nhượng, không trừ giá mua, nên lỗ vẫn phải nộp.
c) Cách cũ: (3.000 − 2.200) × 20% = 160. Cách mới 60, thấp hơn 100. Nếu lãi ít hoặc lỗ thì cách mới lại bất lợi hơn; hai cách bằng nhau khi lãi bằng 10% giá bán.
d) Tổng = 20 + 52,632 + 25 + 23,75 + 8 + 60 = 189,382.""",L)

eq(350+140,490); eq(350+200,550); eq(10000/.97*.03,309.2784); eq(309.2784+200,509.2784)
E("ntnn","Ba phương pháp nộp thuế của nhà thầu nước ngoài",45,"""
Nhà thầu nước ngoài H xây dựng nhà máy có bao thầu nguyên vật liệu tại Việt Nam, thời gian 14 tháng. Doanh thu chưa gồm GTGT, đã gồm TNDN là 10.000; chi phí hợp lệ 9.300; thuế GTGT đầu vào đủ điều kiện 650. Thuế suất GTGT 10%, thuế suất TNDN 20%. Theo tỷ lệ: GTGT 3%, TNDN 2%.""",
["Tính thuế theo phương pháp kê khai.","Tính thuế theo phương pháp GTGT khấu trừ, TNDN theo tỷ lệ %.","Tính thuế theo phương pháp trực tiếp (GTGT và TNDN đều theo tỷ lệ %).","Nêu điều kiện áp dụng phương pháp kê khai. Nhận xét phương pháp có lợi."],
[(0,"GTGT 1.000 − 650 = 350",.5,350),(0,"TNDN 700 × 20% = 140; tổng 490",.5,140,490),(1,"GTGT 350; TNDN 10.000 × 2% = 200; tổng 550",.6,200,550),(2,"GTGT 10.000 / 0,97 × 3% = 309,278",.6,309.278),(2,"TNDN 200; tổng 509,278",.4,509.278),(3,"Có cơ sở thường trú, kinh doanh từ 183 ngày, áp dụng kế toán Việt Nam, đăng ký thuế",.6,183,"kế toán"),(3,"Kê khai thấp nhất ở ví dụ này; lãi thấp thì kê khai có lợi",.3,"thấp nhất|có lợi")],
"""a) Kê khai: GTGT = 10.000 × 10% − 650 = 350. TNDN = (10.000 − 9.300) × 20% = 140. Tổng 490.
b) Hỗn hợp: GTGT = 350. TNDN = 10.000 × 2% = 200. Tổng 550.
c) Trực tiếp: TNDN = 200. Doanh thu tính GTGT = 10.000 / (1 − 3%) = 10.309,278; GTGT = 309,278. Tổng 509,278. Đầu vào không được khấu trừ.
d) Phương pháp kê khai cần đủ: có cơ sở thường trú tại Việt Nam hoặc là đối tượng cư trú; thời hạn kinh doanh từ 183 ngày; áp dụng chế độ kế toán Việt Nam và đăng ký thuế. Nhà thầu H làm 14 tháng nên có thể đáp ứng.
Trong ví dụ này kê khai có tổng thuế thấp nhất vì tỷ suất lãi 7% thấp hơn mức hòa 10% (2% / 20%). Lãi trên 10% doanh thu thì tính TNDN theo tỷ lệ có lợi hơn.""",L+"; TT 89/2026/TT-BTC")

eq(6+5.7,11.7); eq(tx(120-15.5),22.075)
E("ntnn","Chuyên gia nước ngoài: TNCN hay thuế nhà thầu",35,"""
Công ty I cần một chuyên gia nước ngoài, chi phí 120. Ba phương án độc lập:
1. Ký hợp đồng lao động với ông J, có mặt tại Việt Nam 100 ngày trong năm, không có nơi ở thường xuyên, trả một lần 120.
2. Ký hợp đồng dịch vụ với công ty nước ngoài K, K cử chuyên gia sang; giá gross 120 đã gồm thuế, GTGT 5%, TNDN 5%, doanh thu tính TNDN không gồm GTGT.
3. Ký hợp đồng lao động 2 năm với bà M, có mặt cả năm, lương 120/tháng, không người phụ thuộc, không đóng bảo hiểm bắt buộc. Ngoài lương, Công ty trả 1 vé máy bay về phép 60 và học phí tiểu học cho con 90.""",
["Phương án 1: xác định tình trạng cư trú và thuế khấu trừ.","Phương án 2: tính thuế nhà thầu và số tiền trả công ty K.","Phương án 3: tính thuế TNCN một tháng; vé máy bay, học phí xử lý thế nào?","Nêu tiêu chí phân biệt khi nào nộp TNCN, khi nào nộp thuế nhà thầu của tổ chức."],
[(0,"Dưới 183 ngày, không có nơi ở thường xuyên: không cư trú",.4,"không cư trú"),(0,"120 × 20% = 24, không giảm trừ",.5,24),(1,"GTGT 6; TNDN 114 × 5% = 5,7",.6,6,5.7),(1,"Tổng 11,7; trả 108,3",.4,11.7,108.3),(2,"Thu nhập tính thuế 104,5; thuế 104,5 × 35% − 14,5 = 22,075",.6,104.5,22.075),(2,"Vé về phép 1 lần/năm và học phí từ mầm non đến phổ thông: không tính vào thu nhập chịu thuế",.5,"vé","học phí"),(3,"Hợp đồng lao động trả cho cá nhân: TNCN; hợp đồng dịch vụ với tổ chức: GTGT, TNDN",.4,"hợp đồng lao động","hợp đồng dịch vụ|tổ chức")],
"""a) Ông J có mặt 100 ngày, dưới 183 ngày, không có nơi ở thường xuyên: cá nhân không cư trú. Thuế TNCN = 120 × 20% = 24, không được giảm trừ gia cảnh.
b) GTGT = 120 × 5% = 6. TNDN = (120 − 6) × 5% = 114 × 5% = 5,7. Tổng 11,7. Trả công ty K 108,3.
c) Bà M là cá nhân cư trú. Thu nhập tính thuế tháng = 120 − 15,5 = 104,5. Thuế = 104,5 × 35% − 14,5 = 22,075.
Tiền vé máy bay về phép mỗi năm 1 lần và học phí cho con bậc mầm non đến trung học phổ thông tại Việt Nam do Công ty trả thay: không tính vào thu nhập chịu thuế của chuyên gia nước ngoài.
d) Trả tiền công cho cá nhân theo hợp đồng lao động: thuế TNCN. Trả cho tổ chức nước ngoài theo hợp đồng dịch vụ: thuế nhà thầu gồm GTGT và TNDN, dù người trực tiếp làm việc là chuyên gia được cử sang.""",L+"; Luật Thuế TNCN 109/2025/QH15")
