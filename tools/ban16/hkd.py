L="NĐ 68/2026/NĐ-CP (sđ NĐ 141/2026/NĐ-CP); Luật Thuế TNCN 109/2025/QH15; NĐ 398/2026/NĐ-CP"
eq(1050*.03,31.5); eq(50*.015*.7,.525); eq(45+7.5*.7,50.25)
E("hkd","Bước nhảy thuế quanh ngưỡng 01 tỷ đồng",30,"""
Ba hộ kinh doanh ăn uống (tỷ lệ GTGT 3%, TNCN 1,5%), nộp TNCN theo tỷ lệ % doanh thu, năm 2026 có doanh thu: hộ A 1.000; hộ B 1.050; hộ C 1.500.""",
["Tính thuế GTGT và TNCN của từng hộ (đã xét giảm theo NĐ 398/2026).","So sánh hộ A và hộ B, giải thích vì sao doanh thu tăng 50 mà thuế tăng nhiều.","Hộ A còn phải làm thủ tục gì? Hộ B có thêm nghĩa vụ gì về hóa đơn?"],
[(0,"Hộ A: không chịu GTGT, không nộp TNCN",.5,"không"),(0,"Hộ B: GTGT 1.050 × 3% = 31,5",.5,31.5),(0,"Hộ B: TNCN 50 × 1,5% = 0,75, giảm 30% còn 0,525",.6,.525),(0,"Hộ C: GTGT 45; TNCN 7,5 còn 5,25; tổng 50,25",.6,45,50.25),(1,"GTGT tính trên toàn bộ doanh thu, TNCN chỉ tính trên phần vượt",.5,"toàn bộ","vượt"),(2,"Hộ A: thông báo doanh thu chậm nhất 31/01/2027",.4,"31/01|31/1"),(2,"Hộ B: hóa đơn điện tử có mã hoặc từ máy tính tiền, đăng ký trong 30 ngày",.4,"máy tính tiền|có mã")],
"""a) Hộ A: doanh thu 1.000, không vượt 01 tỷ: không chịu GTGT, không nộp TNCN.
Hộ B: GTGT = 1.050 × 3% = 31,5. TNCN = (1.050 − 1.000) × 1,5% = 0,75; giảm 30% còn 0,525. Tổng 32,025.
Hộ C: GTGT = 1.500 × 3% = 45. TNCN = 500 × 1,5% = 7,5; giảm 30% còn 5,25. Tổng 50,25.
b) Khi vượt ngưỡng, GTGT tính trên toàn bộ doanh thu, không chỉ phần vượt; TNCN thì chỉ tính trên phần vượt 01 tỷ. Vì vậy doanh thu tăng 50 làm thuế tăng 32,025, chủ yếu là GTGT. GTGT không được giảm 30%.
c) Hộ A vẫn thông báo doanh thu với cơ quan thuế, chậm nhất 31/01/2027.
Hộ B phải dùng hóa đơn điện tử có mã hoặc khởi tạo từ máy tính tiền, đăng ký trong 30 ngày kể từ ngày cuối kỳ có doanh thu lũy kế vượt 01 tỷ.""",L)

eq(12+25+21,58); eq((200*.015+1200*.005)*.7,6.3); eq((200*.005+500*.02+700*.015)*.7,15.05); eq(100*.15*.7,10.5)
E("hkd","Hộ ba ngành, hai địa điểm: chọn ngành để trừ 01 tỷ",40,"""
Hộ ông Đức có 2 địa điểm, năm 2026 tổng doanh thu 2.400: bán hàng hóa 1.200; sửa chữa (dịch vụ) 500; ăn uống 700. Tổng chi phí hợp lệ 2.300. Tỷ lệ GTGT | TNCN: hàng hóa 1% | 0,5%; dịch vụ 5% | 2%; ăn uống 3% | 1,5%.""",
["Tính thuế GTGT.","Tính TNCN theo tỷ lệ % khi trừ 01 tỷ theo cách có lợi nhất và khi trừ hết vào hàng hóa.","Tính TNCN theo thu nhập. Nên chọn cách nào? Tổng thuế phải nộp?","Mỗi địa điểm có được trừ 01 tỷ không? Phương pháp theo thu nhập phải ổn định bao lâu?"],
[(0,"GTGT 12 + 25 + 21 = 58",.6,58),(1,"Trừ vào ngành tỷ lệ cao trước: dịch vụ 500, ăn uống 500",.5,500),(1,"TNCN = 200 × 1,5% + 1.200 × 0,5% = 9, giảm còn 6,3",.6,9,6.3),(1,"Trừ hết vào hàng hóa: 21,5, giảm còn 15,05",.5,15.05),(2,"Theo thu nhập: 100 × 15% = 15, giảm còn 10,5",.5,10.5),(2,"Chọn tỷ lệ %: tổng 58 + 6,3 = 64,3",.5,64.3),(3,"Mức trừ 01 tỷ chỉ tính một lần/năm cho mọi địa điểm",.4,"một lần"),(3,"Ổn định 02 năm",.3,"02 năm|2 năm")],
"""a) 1.200 × 1% + 500 × 5% + 700 × 3% = 12 + 25 + 21 = 58.
b) Hộ được chọn ngành để trừ 01 tỷ nên trừ vào ngành có tỷ lệ TNCN cao trước: trừ hết dịch vụ 500 (2%), trừ tiếp ăn uống 500 (1,5%).
Còn tính thuế: ăn uống 200 × 1,5% = 3; hàng hóa 1.200 × 0,5% = 6. Tổng 9; giảm 30% còn 6,3.
Nếu trừ hết 1.000 vào hàng hóa: 200 × 0,5% + 500 × 2% + 700 × 1,5% = 1 + 10 + 10,5 = 21,5; giảm 30% còn 15,05.
c) Doanh thu trên 01 đến 03 tỷ được chọn 15% trên thu nhập: (2.400 − 2.300) × 15% = 15; giảm 30% còn 10,5.
Chọn tỷ lệ % với cách trừ có lợi nhất: 6,3. Tổng thuế = 58 + 6,3 = 64,3.
d) Không. Mức trừ 01 tỷ chỉ tính một lần trong năm cho mọi ngành nghề, địa điểm. Phương pháp theo thu nhập ổn định 02 năm liên tục.""",L)

eq(1300*.01-8,5); eq(300*.005*.7,1.05); eq(4-1.05,2.95)
E("hkd","Bán hàng qua sàn thương mại điện tử và mạng xã hội",35,"""
Chị Giang bán quần áo trực tuyến. Năm 2026: doanh thu qua sàn có chức năng thanh toán 800; bán qua mạng xã hội, khách chuyển khoản trực tiếp 500. Sàn đã khấu trừ, nộp thay theo từng giao dịch GTGT 1% và TNCN 0,5% trên doanh thu qua sàn. Chị nộp TNCN theo tỷ lệ % doanh thu.""",
["Ai có trách nhiệm khai, nộp thuế với từng kênh bán?","Tính số thuế sàn đã nộp thay.","Tính thuế cả năm (đã xét giảm 30% TNCN) và số còn phải nộp hoặc nộp thừa của từng loại thuế.","Xử lý số nộp thừa thế nào?"],
[(0,"Sàn có chức năng thanh toán: sàn khấu trừ, nộp thay",.4,"khấu trừ, nộp thay"),(0,"Mạng xã hội không có chức năng thanh toán: cá nhân tự khai",.4,"tự khai"),(1,"GTGT 8, TNCN 4, tổng 12",.5,8,4,12),(2,"GTGT cả năm 1.300 × 1% = 13, còn phải nộp 5",.6,13,5),(2,"TNCN (1.300 − 1.000) × 0,5% = 1,5, giảm còn 1,05",.6,1.05),(2,"TNCN nộp thừa 4 − 1,05 = 2,95",.5,2.95),(3,"Bù trừ nợ, bù kỳ sau hoặc đề nghị hoàn, trong 10 năm",.4,"bù trừ","hoàn")],
"""a) Kênh sàn có chức năng thanh toán: chủ sàn khấu trừ, nộp thay GTGT và TNCN. Kênh mạng xã hội không có chức năng thanh toán: chị Giang tự khai, tự nộp.
b) Sàn đã nộp thay: GTGT 800 × 1% = 8; TNCN 800 × 0,5% = 4; tổng 12.
c) Doanh thu cả năm 1.300, vượt 01 tỷ.
GTGT = 1.300 × 1% = 13; đã nộp 8; còn phải nộp 5.
TNCN = (1.300 − 1.000) × 0,5% = 1,5; giảm 30% còn 1,05; đã nộp 4; nộp thừa 2,95.
d) Số nộp thừa được bù trừ với khoản thuế còn nợ, bù trừ kỳ sau hoặc đề nghị hoàn. Quá 10 năm không đề nghị thì không được hoàn.""",L+"; Luật QLT 108/2025/QH15")

eq(2510+480+360+120,3470); eq(1030*.17,175.1); eq(175.1*.7,122.57); eq(3500*.015*.7,36.75)
E("hkd","Chi phí được trừ của hộ nộp thuế theo thu nhập",40,"""
Hộ bà Hạnh kinh doanh nhà hàng, doanh thu năm 2026 là 4.500 (tỷ lệ GTGT 3%, TNCN 1,5%). Chi phí ghi sổ:
1. Nguyên liệu 2.600, trong đó 90 không có hóa đơn, chứng từ.
2. Lương 4 nhân viên 480, có hợp đồng, chứng từ trả lương.
3. Thuê nhà 360, có hóa đơn, chuyển khoản.
4. Điện, nước 150, trong đó 30 của sinh hoạt gia đình.
5. Mua bếp công nghiệp một lần 45, có hóa đơn, trả tiền mặt.""",
["Hộ phải tính TNCN theo cách nào trong năm 2026? Vì sao?","Xác định chi phí được trừ.","Tính GTGT, TNCN và tổng thuế năm 2026.","Giả sử kỳ 2027 doanh thu không đổi và hộ được áp dụng tỷ lệ % doanh thu, TNCN là bao nhiêu? Nhận xét."],
[(0,"Doanh thu trên 03 đến 50 tỷ: 17% × (doanh thu − chi phí)",.5,"17%"),(1,"Loại 90 không hóa đơn, 30 chi gia đình",.5,90,30),(1,"Loại 45 vì từ 5 triệu trả tiền mặt",.4,45,"tiền mặt"),(1,"Chi phí được trừ 3.470",.4,3470),(2,"GTGT 4.500 × 3% = 135",.3,135),(2,"TNCN 1.030 × 17% = 175,1; giảm 30% còn 122,57",.6,175.1,122.57),(2,"Tổng 257,57",.3,257.57),(3,"(4.500 − 1.000) × 1,5% = 52,5; giảm còn 36,75: có lợi hơn nhiều",.6,52.5,36.75)],
"""a) Năm 2026, doanh thu trên 03 đến 50 tỷ đồng phải tính theo thu nhập: 17% × (doanh thu − chi phí). Chỉ hộ đến 03 tỷ mới được chọn tỷ lệ %.
b) Nguyên liệu: 2.600 − 90 = 2.510. Lương: 480. Thuê nhà: 360. Điện, nước: 150 − 30 = 120. Bếp 45: từ 5 triệu đồng/lần mà trả tiền mặt, không được trừ.
Tổng = 2.510 + 480 + 360 + 120 = 3.470.
c) GTGT = 4.500 × 3% = 135.
TNCN = (4.500 − 3.470) × 17% = 1.030 × 17% = 175,1. Doanh thu không quá 10 tỷ, giảm 30% còn 122,57.
Tổng = 135 + 122,57 = 257,57.
d) Từ kỳ 2027 mức được chọn nâng lên 10 tỷ. Theo tỷ lệ %: (4.500 − 1.000) × 1,5% = 52,5; giảm 30% còn 36,75, thấp hơn 85,82 so với cách theo thu nhập. Hộ cần kiểm tra điều kiện ổn định phương pháp 02 năm trước khi chuyển.""",L+"; Luật 33/2026/QH16")

eq(1800*.005*.7,6.3); eq(28+6.3,34.3); eq(200*.15*.7,21); eq(25+21,46)
E("hkd","Giữ hộ kinh doanh hay chuyển lên doanh nghiệp",40,"""
Hộ ông Ích bán buôn vật tư, đã hoạt động 3 năm, doanh thu mỗi năm 2.800, thu nhập (doanh thu trừ chi phí hợp lệ) 200. Ông cân nhắc lập công ty từ đầu năm 2027, dự kiến các số liệu giữ nguyên. Nếu là công ty: nộp GTGT khấu trừ với đầu ra 280, đầu vào 255; thuế suất TNDN 15%.""",
["Tính thuế của hộ năm 2027 theo cách có lợi nhất (GTGT 1%, TNCN 0,5% hoặc 15% thu nhập; đã giảm 30%).","Tính thuế GTGT, TNDN của công ty trong thời gian được miễn và nếu không được miễn (năm 2027, đã giảm 30%).","Nêu điều kiện miễn thuế TNDN 02 năm.","Ngoài thuế, nêu ba điểm cần cân nhắc khi tư vấn."],
[(0,"GTGT hộ 28",.3,28),(0,"TNCN theo tỷ lệ: 1.800 × 0,5% = 9, giảm còn 6,3",.5,6.3),(0,"Theo thu nhập 30, giảm còn 21; chọn 6,3; tổng 34,3",.6,21,34.3),(1,"GTGT công ty 280 − 255 = 25",.4,25),(1,"Được miễn TNDN: tổng 25",.4,"miễn"),(1,"Không miễn: TNDN 21; tổng 46",.5,46),(2,"Hộ hoạt động liên tục ít nhất 12 tháng, công ty thuộc diện 15%, 17%; miễn 02 năm từ khi có thu nhập chịu thuế",.5,"12 tháng"),(3,"Trách nhiệm hữu hạn, sổ sách kế toán, hóa đơn GTGT cho khách doanh nghiệp, bảo hiểm xã hội…",.5,"kế toán","hóa đơn")],
"""a) GTGT = 2.800 × 1% = 28.
TNCN theo tỷ lệ %: (2.800 − 1.000) × 0,5% = 9; giảm 30% còn 6,3. Theo thu nhập: 200 × 15% = 30; giảm 30% còn 21.
Chọn tỷ lệ %. Tổng = 28 + 6,3 = 34,3.
b) GTGT = 280 − 255 = 25.
Trong 02 năm miễn TNDN: tổng 25, thấp hơn hộ 9,3.
Không được miễn: TNDN = 200 × 15% = 30; năm 2027 giảm 30% còn 21; tổng 46, cao hơn hộ 11,7.
c) Hộ đã hoạt động liên tục ít nhất 12 tháng; doanh nghiệp thuộc diện áp dụng thuế suất 15%, 17%. Miễn 02 năm liên tục kể từ khi có thu nhập chịu thuế.
d) Trách nhiệm: công ty TNHH chịu trách nhiệm trong phần vốn góp, chủ hộ chịu bằng toàn bộ tài sản.
Chi phí tuân thủ: công ty phải tổ chức kế toán, báo cáo tài chính, quyết toán thuế, bảo hiểm xã hội.
Thị trường: công ty xuất hóa đơn GTGT nên dễ bán cho doanh nghiệp, dễ vay vốn, đấu thầu.""",L+"; Luật Thuế TNDN 67/2025/QH15; NĐ 320/2025/NĐ-CP")

eq(100+450+600+400,1550); eq(550*.005*.7,1.925)
E("hkd","Lịch nghĩa vụ của hộ mới kinh doanh, vượt 01 tỷ giữa năm",40,"""
Hộ chị Kim bắt đầu bán hàng hóa ngày 10/3/2026 (GTGT 1%, TNCN 0,5% theo tỷ lệ). Doanh thu: quý 1: 100; quý 2: 450; quý 3: 600; quý 4: 400. Ngày 31/10/2026 là thứ Bảy, 31/01/2027 là Chủ nhật.""",
["Hộ phải thông báo doanh thu lần đầu khi nào? Doanh thu lũy kế vượt 01 tỷ ở quý nào?","Hạn đăng ký hóa đơn điện tử và hạn nộp tờ khai quý 3, quý 4.","Tính GTGT, TNCN cả năm 2026 (đã giảm 30% TNCN).","Hộ nộp tờ khai quý 3 chậm 20 ngày, không có tình tiết tăng nặng, giảm nhẹ. Tính mức phạt."],
[(0,"Mới kinh doanh trong 6 tháng đầu năm: thông báo chậm nhất 31/7/2026",.5,"31/7"),(0,"Lũy kế quý 3 là 1.150, vượt 01 tỷ trong quý 3",.4,1150),(1,"Đăng ký hóa đơn trong 30 ngày từ 30/9: chậm nhất 30/10/2026",.5,"30/10"),(1,"Quý 3: 02/11/2026; quý 4: 01/02/2027",.6,"02/11/2026|2/11/2026","01/02/2027|1/2/2027"),(2,"GTGT 1.550 × 1% = 15,5",.4,15.5),(2,"TNCN 550 × 0,5% = 2,75, giảm còn 1,925",.5,1.925),(3,"Khung hộ bằng nửa tổ chức: 1–2,5; trung bình 1,75",.5,1.75)],
"""a) Mới kinh doanh trong 6 tháng đầu năm: thông báo doanh thu lần đầu chậm nhất 31/7/2026.
Lũy kế: hết quý 2 là 550; hết quý 3 là 1.150, vượt 01 tỷ trong quý 3. Từ quý 3 hộ khai thuế theo quý.
b) Hóa đơn điện tử: đăng ký trong 30 ngày kể từ ngày cuối kỳ có doanh thu lũy kế vượt (30/9), chậm nhất 30/10/2026.
Tờ khai quý 3: 31/10/2026 là thứ Bảy, lùi sang 02/11/2026. Quý 4: 31/01/2027 là Chủ nhật, lùi sang 01/02/2027.
c) Doanh thu năm = 1.550. GTGT = 1.550 × 1% = 15,5 (trên toàn bộ doanh thu). TNCN = 550 × 0,5% = 2,75; giảm 30% còn 1,925.
d) Chậm 1–30 ngày: tổ chức 2–5 triệu đồng; hộ kinh doanh bằng một nửa: 1–2,5. Mức trung bình 1,75 triệu đồng.""",L+"; NĐ 125/2020/NĐ-CP (VBHN 27/2026)")

eq(1600*.05+600*.02*.7,88.4); eq(88.4*.2,17.68); eq(88.4+17.68+20,126.08)
E("hkd","Hộ khai thiếu doanh thu bị kiểm tra",35,"""
Hộ anh Long làm dịch vụ (GTGT 5%, TNCN 2% theo tỷ lệ), thông báo doanh thu năm 2026 là 900 nên không nộp thuế. Cơ quan thuế đối chiếu tài khoản, xác định doanh thu thực tế 1.600 và 25 lần bán (25 số) không lập hóa đơn. Không có tình tiết tăng nặng, giảm nhẹ. TNCN năm 2026 được giảm 30%.""",
["Tính số thuế GTGT, TNCN phải truy thu.","Nếu hành vi bị kết luận là khai sai: tính tiền phạt. Nếu là trốn thuế, phạt 1 lần: tính tiền phạt.","Tính mức phạt không lập hóa đơn và tổng số phải nộp trong trường hợp khai sai (chưa kể tiền chậm nộp).","Vì sao mức phạt 20% không chia đôi cho hộ?"],
[(0,"GTGT 1.600 × 5% = 80",.4,80),(0,"TNCN 600 × 2% = 12, giảm còn 8,4",.5,8.4),(0,"Truy thu 88,4",.3,88.4),(1,"Khai sai: 20% × 88,4 = 17,68",.5,17.68),(1,"Trốn thuế 1 lần: 88,4",.3,"1 lần"),(2,"20 đến dưới 50 số: tổ chức 30–50; hộ 15–25; trung bình 20",.6,20,"15"),(2,"Tổng 126,08",.4,126.08),(3,"Chỉ khung tiền cố định mới chia đôi; mức phạt theo tỷ lệ số thuế áp dụng như nhau",.4,"tỷ lệ")],
"""a) Doanh thu thực tế vượt 01 tỷ. GTGT = 1.600 × 5% = 80. TNCN = (1.600 − 1.000) × 2% = 12; giảm 30% còn 8,4. Truy thu 88,4.
b) Khai sai dẫn đến thiếu thuế: 88,4 × 20% = 17,68. Trốn thuế phạt 1 lần: 88,4. Cả hai đều phải nộp đủ thuế và tiền chậm nộp 0,03%/ngày.
c) Không lập hóa đơn 25 số (từ 20 đến dưới 50 số): tổ chức 30–50 triệu đồng; hộ bằng một nửa: 15–25; mức trung bình 20.
Tổng = 88,4 + 17,68 + 20 = 126,08.
d) Quy định hộ, cá nhân bằng một nửa tổ chức áp dụng cho khung phạt tiền cố định. Mức 20% số thuế khai thiếu và 1–3 lần số thuế trốn tính theo tỷ lệ trên số thuế nên áp dụng như nhau.""",L+"; NĐ 125/2020/NĐ-CP (VBHN 27/2026; sđ NĐ 310/2025)")
