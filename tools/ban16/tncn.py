L="Luật Thuế TNCN 109/2025/QH15 (VBHN 112); NĐ 253/2026/NĐ-CP"
def tx(t):
    return max(t*.05 if t<=10 else t*.1-.5 if t<=30 else t*.2-3.5 if t<=60 else t*.3-9.5 if t<=100 else t*.35-14.5,0)
def ty(t): return tx(t/12)*12
eq(64.3*.15,9.645); eq(64.3+9.645-29.7,44.245); eq(tx(44.245),5.349)
E("tncn","Phụ cấp, tiền nhà trả thay và thuế TNCN một tháng",40,"""
Anh An là cá nhân cư trú, hợp đồng lao động 2 năm, 1 người phụ thuộc. Tháng 9/2026 Công ty trả:
1. Lương 60.
2. Tiền ăn ca bằng tiền 1,5.
3. Tiền trang phục cả năm bằng tiền 7 (trả một lần trong tháng).
4. Tiền làm thêm giờ 8, trong đó 6 đúng mức pháp luật lao động, 2 trả cao hơn mức quy định.
5. Trả thay tiền thuê nhà 12.
Bảo hiểm bắt buộc phần anh An đóng 5. Anh An đóng quỹ hưu trí tự nguyện 4/tháng.""",
["Xác định phần tính vào thu nhập chịu thuế của từng khoản.","Tính tổng giảm trừ và thu nhập tính thuế.","Tính thuế TNCN Công ty khấu trừ tháng 9."],
[(0,"Ăn ca: vượt 1,2 nên tính 0,3",.4,"0,3"),(0,"Trang phục: vượt 5 nên tính 2",.4,2),(0,"Làm thêm: 6 miễn, phần trả vượt mức 2 chịu thuế",.5,"miễn"),(0,"Thu nhập chịu thuế chưa gồm tiền nhà 64,3",.4,64.3),(0,"Tiền nhà tối đa 15% × 64,3 = 9,645",.6,9.645),(1,"Hưu trí tự nguyện chỉ trừ tối đa 3",.4,3),(1,"Giảm trừ 15,5 + 6,2 + 5 + 3 = 29,7",.5,29.7),(1,"Thu nhập tính thuế 73,945 − 29,7 = 44,245",.4,44.245),(2,"44,245 × 20% − 3,5 = 5,349",.6,5.349)],
"""a) 1. Lương 60: tính đủ.
2. Ăn ca bằng tiền không tính đến 1,2/tháng; tính phần vượt 0,3.
3. Trang phục bằng tiền không tính đến 5/năm; tính phần vượt 2.
4. Làm thêm giờ trả đúng mức luật lao động 6: miễn; phần trả cao hơn 2: chịu thuế.
Thu nhập chịu thuế chưa gồm tiền nhà = 60 + 0,3 + 2 + 2 = 64,3.
5. Tiền thuê nhà trả thay tính theo số thực trả nhưng tối đa 15% × 64,3 = 9,645, thấp hơn 12, nên tính 9,645.
Tổng thu nhập chịu thuế = 73,945.
b) Giảm trừ: bản thân 15,5; người phụ thuộc 6,2; bảo hiểm bắt buộc 5; hưu trí tự nguyện tối đa 3 (đóng 4). Tổng 29,7.
Thu nhập tính thuế = 73,945 − 29,7 = 44,245.
c) Thuộc bậc trên 30 đến 60: 44,245 × 20% − 3,5 = 5,349.""",L)

eq((22.1-.5)/.9,24); eq(tx(24),1.9); T=(64.5-9.5)/.7; eq(T,78.5714); eq(tx(T),14.0714)
E("tncn","Quy đổi lương net sang thu nhập tính thuế",40,"""
Công ty B ký hợp đồng lao động dài hạn trả lương net (thực nhận sau bảo hiểm và thuế, Công ty chịu thuế thay):
– Ông Bình nhận net 50/tháng, 2 người phụ thuộc.
– Bà Cúc nhận net 80/tháng, không có người phụ thuộc.
Cả hai là cá nhân cư trú, không có khoản miễn thuế hay giảm trừ khác.""",
["Giải thích vì sao phải quy đổi. Lập công thức quy đổi cho các bậc trên 10 đến 30 và trên 60 đến 100.","Tính thu nhập tính thuế và thuế TNCN của từng người.","Khoản thuế Công ty nộp thay có được tính vào chi phí được trừ không?"],
[(0,"Thu nhập net chưa có thuế nên phải cộng phần thuế trả thay vào thu nhập",.4,"trả thay|nộp thay"),(0,"Bậc 10–30: thu nhập tính thuế = (X − 0,5) / 0,9",.5,"0,9"),(0,"Bậc 60–100: thu nhập tính thuế = (X − 9,5) / 0,7",.5,"0,7"),(1,"Ông Bình: X = 50 − 27,9 = 22,1; thu nhập tính thuế 24",.6,22.1,24),(1,"Thuế 24 × 10% − 0,5 = 1,9",.4,1.9),(1,"Bà Cúc: X = 80 − 15,5 = 64,5; thu nhập tính thuế 78,571",.6,64.5,78.571),(1,"Thuế 78,571 × 30% − 9,5 = 14,071",.4,14.071),(2,"Được trừ nếu hợp đồng lao động ghi lương net, Công ty chịu thuế",.4,"được trừ|được tính vào chi phí")],
"""a) Lương net là số đã trừ thuế. Thuế do Công ty nộp thay cũng là lợi ích của người lao động nên phải quy đổi về thu nhập trước thuế.
Gọi X = lương net − giảm trừ gia cảnh (thu nhập làm căn cứ quy đổi), T = thu nhập tính thuế. X = T − thuế.
Bậc trên 10 đến 30: thuế = 0,1T − 0,5, nên X = 0,9T + 0,5; T = (X − 0,5) / 0,9, áp dụng khi X trên 9,5 đến 27,5.
Bậc trên 60 đến 100: thuế = 0,3T − 9,5, nên X = 0,7T + 9,5; T = (X − 9,5) / 0,7, áp dụng khi X trên 51,5 đến 79,5.
b) Ông Bình: giảm trừ 15,5 + 2 × 6,2 = 27,9; X = 50 − 27,9 = 22,1. T = (22,1 − 0,5) / 0,9 = 24. Thuế = 24 × 10% − 0,5 = 1,9. Kiểm tra: 24 − 1,9 = 22,1.
Bà Cúc: X = 80 − 15,5 = 64,5. T = (64,5 − 9,5) / 0,7 = 78,571. Thuế = 78,571 × 30% − 9,5 = 14,071. Kiểm tra: 78,571 − 14,071 = 64,5.
c) Hợp đồng lao động ghi rõ lương chưa gồm thuế TNCN, Công ty chịu thuế thì thuế nộp thay là chi phí tiền lương, được trừ khi tính thuế TNDN.""",L)

eq(70+40+18+118,246)
E("tncn","Chuyển nhượng, thừa kế và tặng cho bất động sản",35,"""
Trong quý 4/2026 có các giao dịch độc lập của cá nhân cư trú:
1. Ông Dũng có 2 căn nhà, bán một căn giá 3.500.
2. Bà Em bán căn hộ hình thành trong tương lai giá 2.000; đây là bất động sản duy nhất của bà.
3. Ông Giang chỉ có một thửa đất ở, sở hữu 3 năm, bán một nửa diện tích giá 900.
4. Bà Hoa chỉ có một nhà ở, sở hữu 5 năm, bán toàn bộ giá 6.000.
5. Anh Khang được ông nội tặng căn nhà trị giá 5.000.
6. Chị Lan được chú ruột tặng thửa đất trị giá 1.200.
7. Vợ chồng ông Minh chuyển quyền sở hữu nhà từ chồng sang vợ, trị giá 4.000.""",
["Giao dịch nào được miễn thuế? Nêu lý do.","Tính thuế TNCN của các giao dịch phải nộp.","Nêu ba điều kiện miễn thuế khi bán nhà ở, đất ở duy nhất."],
[(0,"Miễn: giao dịch 4 (nhà duy nhất, bán toàn bộ)",.4,"duy nhất"),(0,"Miễn: giao dịch 5 (ông – cháu) và 7 (vợ chồng), không giới hạn giá trị",.5,"ông","vợ"),(1,"Giao dịch 1: 3.500 × 2% = 70",.4,70),(1,"Giao dịch 2: nhà tương lai không được miễn, 40",.5,40),(1,"Giao dịch 3: không bán toàn bộ, 900 × 2% = 18",.5,18),(1,"Giao dịch 6: chú – cháu không thuộc diện miễn; (1.200 − 20) × 10% = 118",.6,118),(2,"Chỉ có một nhà ở hoặc đất ở; đã sở hữu từ 183 ngày; chuyển nhượng toàn bộ",.5,183,"toàn bộ")],
"""a) Giao dịch 4: bà Hoa chỉ có một nhà ở, sở hữu trên 183 ngày, bán toàn bộ: miễn. Không có mức trần giá bán.
Giao dịch 5: tặng cho giữa ông nội và cháu nội: miễn, không giới hạn giá trị.
Giao dịch 7: chuyển nhượng giữa vợ và chồng: miễn.
b) Chuyển nhượng bất động sản: 2% trên giá chuyển nhượng.
1. 3.500 × 2% = 70 (có 2 căn nên không phải nhà duy nhất).
2. Nhà hình thành trong tương lai không thuộc diện miễn: 2.000 × 2% = 40.
3. Chỉ bán một nửa, không phải toàn bộ: 900 × 2% = 18.
6. Chú ruột – cháu không nằm trong các quan hệ được miễn. Quà tặng là bất động sản: (1.200 − 20) × 10% = 118.
c) Tại thời điểm chuyển nhượng chỉ có duy nhất một nhà ở hoặc một thửa đất ở; đã có quyền sở hữu, sử dụng tối thiểu 183 ngày; chuyển nhượng toàn bộ.""",L)

eq(.5+4+2+30+6+2+40+5,89.5)
E("tncn","Tài sản số, vốn góp, trúng thưởng, quà tặng",40,"""
Năm 2026 (từ tháng 7), ông Nam, cá nhân cư trú, có các khoản:
1. Bán tài sản số thu 500, giá mua trước đó 560.
2. Lãi tiền gửi tiết kiệm ngân hàng 45.
3. Lãi cho Công ty X vay 80; lãi trái phiếu doanh nghiệp 40.
4. Chuyển nhượng biển số xe trúng đấu giá, thu 620.
5. Chuyển nhượng phần vốn góp giá 300, không xác định được giá mua và chi phí.
6. Trúng 2 giải trong cùng một cuộc chơi có thưởng: 15 và 25.
7. Được bạn tặng ô tô trị giá 420 (phải đăng ký quyền sở hữu) và 100 tiền mặt.
8. Thu nhượng quyền thương mại 120 theo một hợp đồng.""",
["Khoản nào không phải nộp thuế? Vì sao?","Tính thuế TNCN của các khoản còn lại.","Vì sao bán tài sản số bị lỗ vẫn phải nộp thuế?"],
[(0,"Lãi tiết kiệm 45: miễn thuế",.3,"tiết kiệm"),(0,"Quà tặng tiền mặt 100: không thuộc loại quà tặng chịu thuế",.4,"tiền mặt"),(1,"Tài sản số: 500 × 0,1% = 0,5",.4,"0,5"),(1,"Lãi cho vay 4, lãi trái phiếu 2 (5%)",.5,"5%",4),(1,"Biển số: (620 − 20) × 5% = 30",.5,30),(1,"Vốn góp không xác định giá mua: 300 × 2% = 6",.5,6),(1,"Trúng thưởng: (40 − 20) × 10% = 2",.5,40),(1,"Ô tô: (420 − 20) × 10% = 40; nhượng quyền: (120 − 20) × 5% = 5",.6,400,5),(1,"Tổng 89,5",.3,89.5),(2,"Thuế tính trên giá chuyển nhượng từng lần, không theo lãi",.3,"giá chuyển nhượng|giá bán")],
"""a) Khoản 2: lãi tiền gửi tiết kiệm được miễn thuế. Khoản 7, phần tiền mặt 100: quà tặng chịu thuế chỉ gồm chứng khoán, phần vốn, bất động sản và tài sản phải đăng ký, nên không chịu thuế.
b) 1. Tài sản số: 0,1% giá chuyển nhượng: 500 × 0,1% = 0,5.
3. Đầu tư vốn 5%: 80 × 5% = 4; 40 × 5% = 2.
4. Biển số trúng đấu giá: 5% phần vượt 20: (620 − 20) × 5% = 30.
5. Không xác định được giá mua: 2% giá bán: 300 × 2% = 6.
6. Trúng nhiều giải trong một cuộc chơi thì cộng lại: 15 + 25 = 40; (40 − 20) × 10% = 2.
7. Ô tô: 420 − 20 = 400; × 10% = 40.
8. Nhượng quyền: (120 − 20) × 5% = 5.
Tổng = 0,5 + 4 + 2 + 30 + 6 + 2 + 40 + 5 = 89,5.
c) Thuế với tài sản số, như chứng khoán, tính trên giá chuyển nhượng từng lần, không xét giá mua, nên lỗ vẫn nộp.""",L)

eq(570-54-241.8-10,264.2); eq(ty(264.2),20.42); eq(35-20.42,14.58)
E("tncn","Quyết toán năm của người đổi việc giữa năm",40,"""
Chị Phương là cá nhân cư trú. Năm 2026:
– Từ tháng 1 đến tháng 6 làm tại Công ty 1: thu nhập chịu thuế 40/tháng, bảo hiểm bắt buộc 4/tháng.
– Từ tháng 7 đến tháng 12 làm tại Công ty 2: thu nhập chịu thuế 55/tháng, bảo hiểm bắt buộc 5/tháng.
– Có con sinh tháng 4/2026, đăng ký người phụ thuộc từ tháng 4.
– Đóng góp từ thiện 10 qua quỹ được phép, có chứng từ.
– Hai công ty đã khấu trừ tổng cộng 35.""",
["Tính thu nhập tính thuế cả năm.","Tính thuế cả năm và số còn phải nộp hoặc được hoàn.","Chị Phương có được ủy quyền quyết toán không? Hạn nộp hồ sơ khi tự quyết toán?"],
[(0,"Thu nhập chịu thuế 240 + 330 = 570",.4,570),(0,"Bảo hiểm 24 + 30 = 54",.3,54),(0,"Giảm trừ gia cảnh 186 + 9 × 6,2 = 241,8",.6,186,241.8),(0,"Từ thiện 10; thu nhập tính thuế 264,2",.5,264.2),(1,"Biểu năm: 120 × 5% + 144,2 × 10% = 20,42",.6,20.42),(1,"Được hoàn 35 − 20,42 = 14,58",.4,14.58),(2,"Không: có thu nhập ở hai nơi, muốn trừ từ thiện phải tự quyết toán",.4,"tự quyết toán|trực tiếp quyết toán"),(2,"Hạn: cuối tháng thứ 4, 30/4/2027, trùng ngày nghỉ thì lùi",.4,"30/4/2027")],
"""a) Thu nhập chịu thuế = 40 × 6 + 55 × 6 = 240 + 330 = 570.
Bảo hiểm = 4 × 6 + 5 × 6 = 54.
Giảm trừ bản thân tính đủ 12 tháng: 15,5 × 12 = 186. Người phụ thuộc từ tháng 4 đến tháng 12: 9 × 6,2 = 55,8. Tổng 241,8.
Từ thiện 10.
Thu nhập tính thuế = 570 − 54 − 241,8 − 10 = 264,2.
b) Biểu năm: đến 120 áp 5%; trên 120 đến 360 áp 10%. Thuế = 120 × 5% + 144,2 × 10% = 6 + 14,42 = 20,42.
Đã khấu trừ 35, được hoàn hoặc bù trừ kỳ sau 14,58.
c) Không. Chị có thu nhập từ hai nơi trong năm và muốn giảm trừ khoản từ thiện nên phải tự quyết toán. Hạn là ngày cuối cùng của tháng thứ 4: 30/4/2027; đây là ngày nghỉ lễ nên lùi sang ngày làm việc tiếp theo.""",L)

eq(tx(30-3.15-15.5),.635); eq(.635+1.2+10+.5,12.335); assert dt.date(2026,10,31).weekday()==5
E("tncn","Công ty khấu trừ thuế cho nhiều loại lao động",35,"""
Tháng 9/2026 Công ty Q trả thu nhập (tất cả là cá nhân cư trú, trừ khoản 5):
1. Chị R: hợp đồng 12 tháng, thu nhập chịu thuế 30, bảo hiểm bắt buộc 3,15, không người phụ thuộc.
2. Anh S: hợp đồng thử việc 2 tháng, lương 12, không có cam kết.
3. Cộng tác viên T: không ký hợp đồng lao động, một lần 4.
4. Cộng tác viên U: một lần 8, có bản cam kết hợp lệ là ước tính tổng thu nhập chưa đến mức phải nộp thuế.
5. Ông V: chuyên gia nước ngoài không cư trú, lương 50.
6. Cộng tác viên X: một lần đúng 5, không cam kết.""",
["Tính thuế Công ty khấu trừ của từng người và giải thích.","Tổng thuế khấu trừ tháng 9 và hạn nộp tờ khai quý 3/2026 (31/10/2026 là thứ Bảy).","Công ty trả lương tháng 9 vào ngày 05/10 thì tính thuế vào kỳ nào?"],
[(0,"Chị R: 30 − 3,15 − 15,5 = 11,35; thuế 0,635",.6,11.35,.635),(0,"Anh S: dưới 3 tháng, 10% × 12 = 1,2",.5,"1,2"),(0,"T: dưới 5 triệu/lần, chưa khấu trừ",.4,"5 triệu"),(0,"U: có cam kết nên tạm chưa khấu trừ",.4,"cam kết"),(0,"Ông V: 20% × 50 = 10, không giảm trừ",.5,"20%",10),(0,"X: từ 5 triệu, khấu trừ 0,5",.4,"0,5"),(1,"Tổng 12,335",.3,12.335),(1,"Khai quý; hạn lùi sang 02/11/2026",.4,"02/11/2026|2/11/2026"),(2,"Tính vào tháng 10, thời điểm trả thu nhập",.4,"tháng 10")],
"""a) 1. Hợp đồng từ 3 tháng: biểu lũy tiến. Thu nhập tính thuế = 30 − 3,15 − 15,5 = 11,35. Thuế = 11,35 × 10% − 0,5 = 0,635.
2. Hợp đồng dưới 3 tháng, từ 5 triệu/lần: 12 × 10% = 1,2.
3. Mức trả 4, dưới 5 triệu/lần: chưa khấu trừ.
4. Có cam kết hợp lệ: tạm thời chưa khấu trừ.
5. Không cư trú: 50 × 20% = 10, không giảm trừ gia cảnh.
6. Từ 5 triệu/lần: 5 × 10% = 0,5.
b) Tổng = 0,635 + 1,2 + 10 + 0,5 = 12,335.
Tổ chức trả thu nhập khai theo quý. Hạn quý 3 là 31/10/2026, thứ Bảy, nên lùi sang thứ Hai 02/11/2026.
c) Thời điểm tính thuế là khi trả thu nhập, không theo tháng làm việc. Lương trả ngày 05/10 tính vào tháng 10, tức quý 4.""",L)

eq(tx(9.8),.49); eq(tx(109.8),23.93); eq(.49*11+23.93,29.32); eq(ty(217.6),15.76); eq(ty(117.6),5.88)
E("tncn","Thưởng cuối năm: khấu trừ tháng và quyết toán năm",35,"""
Ông Hải là cá nhân cư trú, một nguồn thu nhập, hợp đồng dài hạn, 1 người phụ thuộc cả năm. Mỗi tháng năm 2026 thu nhập chịu thuế 35, bảo hiểm bắt buộc 3,5. Tháng 12/2026 Công ty trả thêm thưởng 100.""",
["Tính thuế khấu trừ mỗi tháng từ tháng 1 đến tháng 11 và tháng 12.","Quyết toán cả năm: tính thuế phải nộp và số được hoàn. Vì sao có chênh lệch?","Nếu Công ty trả khoản thưởng vào tháng 01/2027 thì thuế cả năm 2026 là bao nhiêu?"],
[(0,"Thu nhập tính thuế tháng 35 − 3,5 − 21,7 = 9,8",.4,9.8),(0,"Thuế tháng 1–11: 0,49/tháng",.3,.49),(0,"Tháng 12: 109,8 × 35% − 14,5 = 23,93",.6,109.8,23.93),(0,"Tổng đã khấu trừ 29,32",.3,29.32),(1,"Thu nhập tính thuế năm 9,8 × 12 + 100 = 217,6",.5,217.6),(1,"Thuế 6 + 97,6 × 10% = 15,76; hoàn 13,56",.6,15.76,13.56),(1,"Do biểu tháng dồn thưởng vào bậc cao, quyết toán chia đều cho 12 tháng",.4,"bậc"),(2,"117,6 × 5% = 5,88; thưởng tính vào năm 2027",.5,5.88,"2027")],
"""a) Giảm trừ gia cảnh = 15,5 + 6,2 = 21,7. Thu nhập tính thuế tháng = 35 − 3,5 − 21,7 = 9,8. Thuế = 9,8 × 5% = 0,49.
Tháng 12: 9,8 + 100 = 109,8. Thuế = 109,8 × 35% − 14,5 = 23,93.
Tổng khấu trừ = 0,49 × 11 + 23,93 = 29,32.
b) Thu nhập tính thuế năm = 9,8 × 12 + 100 = 217,6. Thuế = 120 × 5% + 97,6 × 10% = 6 + 9,76 = 15,76.
Được hoàn = 29,32 − 15,76 = 13,56.
Khi khấu trừ, khoản thưởng dồn vào một tháng nên chịu đến bậc 35%. Quyết toán tính theo biểu năm, tương đương chia đều cho 12 tháng, nên chỉ đến bậc 10%.
c) Thưởng tính vào thời điểm trả, tức năm 2027. Thu nhập tính thuế 2026 = 117,6; thuế = 117,6 × 5% = 5,88.""",L)

eq(tx(50-5-27.9),1.21); eq(tx(50-5-40.3),.235); eq((1.21-.235)*12,11.7); eq(11.7*.2,2.34)
E("tncn","Xét điều kiện người phụ thuộc",35,"""
Ông Khoa (cư trú) có thu nhập chịu thuế 50/tháng, bảo hiểm bắt buộc 5/tháng. Ông muốn đăng ký người phụ thuộc:
1. Con 16 tuổi, có thu nhập quảng cáo bình quân 10/tháng.
2. Con 20 tuổi học đại học, làm thêm bình quân 2,5/tháng.
3. Con 23 tuổi đã tốt nghiệp, đi làm lương 8/tháng.
4. Mẹ 62 tuổi, lương hưu 3,5/tháng.
5. Vợ 40 tuổi, khỏe mạnh, làm nội trợ, không có thu nhập.
6. Cha 70 tuổi, không có thu nhập, em trai ông Khoa đã đăng ký giảm trừ.""",
["Ai được tính là người phụ thuộc của ông Khoa? Giải thích từng trường hợp.","Tính thuế TNCN mỗi tháng.","Ông Khoa đã khai sai, tính thêm mẹ và vợ suốt 12 tháng. Cơ quan thuế kiểm tra phát hiện: tính số thuế thiếu cả năm và tiền phạt khai sai."],
[(0,"Con 16 tuổi: được, dưới 18 tuổi không xét thu nhập",.4,"18"),(0,"Con 20 tuổi: được, đang học, thu nhập không quá 3/tháng",.4,"đang học"),(0,"Con 23 tuổi đi làm: không",.3,"23"),(0,"Mẹ: không, thu nhập 3,5 vượt 3",.4,"3,5"),(0,"Vợ: không, còn tuổi lao động và có khả năng lao động",.4,"khả năng lao động"),(0,"Cha: không, mỗi người chỉ tính vào một người nộp thuế",.4,"một người nộp thuế|một lần"),(1,"50 − 5 − 27,9 = 17,1; thuế 1,21",.5,17.1,1.21),(2,"Khai sai: thuế 0,235/tháng; thiếu 0,975 × 12 = 11,7",.6,11.7),(2,"Phạt 20%: 2,34, cộng tiền chậm nộp",.4,2.34)],
"""a) 1. Được: con dưới 18 tuổi không xét điều kiện thu nhập.
2. Được: con trên 18 tuổi đang học, thu nhập bình quân không quá 3/tháng.
3. Không: con 23 tuổi đã đi làm, thu nhập 8/tháng.
4. Không: thu nhập bình quân 3,5/tháng, vượt mức 3.
5. Không: vợ trong tuổi lao động và có khả năng lao động.
6. Không: mỗi người phụ thuộc chỉ được tính một lần vào một người nộp thuế, người em đã đăng ký.
Ông Khoa có 2 người phụ thuộc.
b) Giảm trừ = 15,5 + 2 × 6,2 = 27,9. Thu nhập tính thuế = 50 − 5 − 27,9 = 17,1. Thuế = 17,1 × 10% − 0,5 = 1,21/tháng.
c) Khai 4 người: giảm trừ 40,3; thu nhập tính thuế 4,7; thuế 0,235/tháng. Thiếu 1,21 − 0,235 = 0,975/tháng, cả năm 11,7 (tính theo biểu năm cũng ra 11,7).
Phạt khai sai 20%: 2,34; ngoài ra nộp đủ 11,7 và tiền chậm nộp 0,03%/ngày.""",L+"; NĐ 125/2020/NĐ-CP (VBHN 27/2026)")
