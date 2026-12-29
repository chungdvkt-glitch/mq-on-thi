ND="NĐ 320/2025/NĐ-CP (VBHN 19/VBHN-BTC)"; L67="Luật Thuế TNDN 67/2025/QH15 (VBHN 113)"

eq(3700*.1+700*.2,510); eq(4000*.1+700*.2,540)
E("Bù trừ lãi lỗ: hoạt động ưu đãi, bất động sản, khoáng sản",45,"""
Công ty A có tổng doanh thu mỗi năm trên 50 tỷ đồng, các hoạt động hạch toán riêng. Kết quả năm 2026 (số âm là lỗ):
– Sản xuất đang hưởng thuế suất 10% (đã hết miễn, giảm): 4.000.
– Thương mại không ưu đãi: 1.500.
– Chuyển nhượng bất động sản: −1.800.
– Chuyển nhượng quyền khai thác khoáng sản: 900.
Lỗ các năm trước chưa chuyển: thương mại năm 2024 là 300; chuyển nhượng quyền khai thác khoáng sản năm 2023 là 200.""",
["Nêu nguyên tắc bù trừ lỗ của chuyển nhượng bất động sản và khoáng sản.","Thực hiện bù trừ trong kỳ và chuyển lỗ các năm trước.","Tính thuế TNDN năm 2026.","Năm 2027: sản xuất lãi 4.000, thương mại lãi 1.000, không có khoản khác. Tính thuế TNDN năm 2027. Lỗ bất động sản còn lại được chuyển đến năm nào?"],
[(0,"Lỗ bất động sản không bù vào hoạt động đang hưởng ưu đãi",.5,"không được bù|không bù"),(0,"Khoáng sản xác định riêng, không bù trừ với hoạt động khác",.5,"riêng"),(1,"Bất động sản bù vào thương mại 1.500, còn lỗ 300",.6,1500,300),(1,"Lỗ thương mại 2024 chuyển vào sản xuất: 4.000 − 300 = 3.700",.5,3700),(1,"Khoáng sản 900 − 200 = 700",.4,700),(2,"370 + 140 = 510",.5,370,140,510),(3,"Thương mại 1.000 − 300 = 700; thuế 400 + 140 = 540",.6,700,540),(3,"Lỗ phát sinh 2026 được chuyển đến 2031",.3,2031)],
"""a) Lỗ chuyển nhượng bất động sản KHÔNG được bù vào hoạt động sản xuất, kinh doanh đang hưởng ưu đãi, chỉ bù vào hoạt động không ưu đãi. Chuyển nhượng quyền khai thác khoáng sản phải xác định riêng, không bù trừ lãi, lỗ với hoạt động khác; lỗ chỉ chuyển vào thu nhập của chính hoạt động đó.
b) Bất động sản lỗ 1.800 bù vào thương mại 1.500: thương mại còn 0, bất động sản còn lỗ 300, không được bù vào sản xuất ưu đãi.
Lỗ thương mại năm 2024 là 300 phải chuyển toàn bộ, liên tục: thương mại không còn thu nhập nên chuyển vào sản xuất: 4.000 − 300 = 3.700.
Khoáng sản: 900 − 200 = 700.
c) 3.700 × 10% + 700 × 20% = 370 + 140 = 510.
d) Lỗ bất động sản 300 của năm 2026 chuyển vào thương mại (không ưu đãi): 1.000 − 300 = 700.
Thuế 2027 = 4.000 × 10% + 700 × 20% = 400 + 140 = 540. Lỗ phát sinh năm 2026 được chuyển liên tục đến hết năm 2031.""",
f"Điều 7 {L67}; Điều 6, 7, khoản 4 Điều 25 {ND}")

eq((80000+60000)/40000,3.5); eq(70000-42000-2000,26000); eq((42000-33600)*.2,1680)
E("Chuyển nhượng bất động sản: doanh thu, giá vốn, phân bổ hạ tầng, tạm nộp 1%",50,"""
Công ty B làm dự án phân lô đất nền, tổng diện tích được giao 50.000 m2, trong đó 10.000 m2 dùng vào mục đích công cộng. Tiền sử dụng đất đã nộp 80.000, chi phí đầu tư hạ tầng 60.000, đủ chứng từ, cùng phân bổ theo diện tích đất chuyển quyền.
– Năm 2025: thu tiền theo tiến độ 30.000 (chưa gồm GTGT), chưa xác định được chi phí tương ứng, chưa bàn giao; chi hoa hồng môi giới, quảng cáo 900.
– Năm 2026: bàn giao 12.000 m2, gồm 10.000 m2 giá hợp đồng 6 triệu đồng/m2 và 2.000 m2 giá hợp đồng 4,5 triệu đồng/m2 (giá chưa gồm GTGT). Bảng giá đất tại thời điểm ký hợp đồng là 5 triệu đồng/m2. Chi phí bán hàng năm 2026 là 1.100.""",
["Năm 2025 Công ty tạm nộp thuế TNDN bao nhiêu? Khoản 900 được trừ vào năm nào?","Tính doanh thu tính thuế năm 2026.","Tính giá vốn đất, hạ tầng của 12.000 m2.","Tính thuế TNDN năm 2026 và số còn phải nộp.","Nếu chia chi phí cho cả 50.000 m2 thì thuế sai lệch bao nhiêu?"],
[(0,"Tạm nộp 30.000 × 1% = 300",.5,300),(0,"900 được trừ vào năm 2026, năm đầu tiên bàn giao",.5,2026),(1,"2.000 m2 tính theo bảng giá 5 triệu: 10.000",.6,10000),(1,"Doanh thu 60.000 + 10.000 = 70.000",.4,70000),(2,"Mẫu số 40.000 m2, trừ đất công cộng",.5,40000),(2,"3,5 triệu/m2 × 12.000 = 42.000",.5,3.5,42000),(3,"70.000 − 42.000 − 2.000 = 26.000; thuế 5.200",.7,26000,5200),(3,"Còn phải nộp 4.900",.3,4900),(4,"Giá vốn chỉ còn 33.600, thuế tăng sai 1.680",.4,33600,1680)],
"""a) Thu tiền theo tiến độ, chưa xác định được chi phí: tạm nộp 1% trên số tiền thu, không gồm GTGT: 30.000 × 1% = 300. Doanh thu này chưa tính vào doanh thu tính thuế năm 2025, nên chi phí môi giới, quảng cáo 900 chưa được trừ năm 2025 mà trừ vào năm đầu tiên bàn giao: 2026.
b) 10.000 m2 × 6 = 60.000. 2.000 m2 có giá hợp đồng 4,5 thấp hơn bảng giá đất nên tính theo 5: 10.000. Doanh thu = 70.000.
c) Diện tích phân bổ = 50.000 − 10.000 = 40.000 m2.
Chi phí mỗi m2 = (80.000 + 60.000) / 40.000 = 3,5. Giá vốn = 12.000 × 3,5 = 42.000.
d) Thu nhập = 70.000 − 42.000 − 900 − 1.100 = 26.000. Thuế = 26.000 × 20% = 5.200.
Còn phải nộp 5.200 − 300 = 4.900.
e) Nếu chia cho 50.000 m2: 2,8 × 12.000 = 33.600, giá vốn thiếu 8.400, thuế tăng sai 8.400 × 20% = 1.680.""",
f"Điều 16, 17 {ND}")

eq(500-110,390); eq(300-190,110)
E("Tách doanh nghiệp: phân bổ lỗ; kiểm tra thuế điều chỉnh số lỗ",45,"""
Công ty C có lỗ chưa chuyển: năm 2023 là 900, năm 2024 là 600. Ngày 01/01/2026 Công ty C tách thành C và D; vốn chủ sở hữu sau tách: C 70%, D 30%. Mỗi công ty có tổng doanh thu mỗi năm trên 50 tỷ đồng, không ưu đãi.
Thu nhập trước chuyển lỗ: năm 2026: C 800, D 200; năm 2027: C 500, D 300.
Giữa năm 2027, khi hai công ty chưa quyết toán năm 2027, cơ quan thuế kiểm tra và kết luận lỗ năm 2024 của Công ty C (trước khi tách) chỉ là 400.""",
["Phân bổ lỗ cho C và D theo số tự xác định ban đầu. Mỗi khoản lỗ được chuyển đến năm nào?","Tính chuyển lỗ năm 2026 của từng công ty.","Sau kết luận kiểm tra, xác định số lỗ còn được chuyển sang năm 2027 của từng công ty.","Tính thuế TNDN năm 2027 của C và D."],
[(0,"C: 630 (2023) và 420 (2024); D: 270 và 180",.7,630,420,270,180),(0,"Lỗ 2023 đến 2028; lỗ 2024 đến 2029, không tính lại từ năm tách",.4,2028,2029),(1,"C chuyển 630 + 170 = 800; D chuyển 200 của năm 2023; đều không phải nộp",.6,170,200),(2,"Lỗ 2024 còn 400: C 280, D 120",.5,280,120),(2,"C còn 110; D còn 70 + 120 = 190",.6,110,190),(3,"C: (500 − 110) × 20% = 78",.4,390,78),(3,"D: (300 − 190) × 20% = 22",.4,22)],
"""a) Phân bổ theo tỷ lệ vốn chủ sở hữu:
C: 900 × 70% = 630 (năm 2023); 600 × 70% = 420 (năm 2024). D: 270 và 180.
Theo dõi theo năm phát sinh: lỗ 2023 đến hết 2028, lỗ 2024 đến hết 2029. Việc tách không làm tính lại 5 năm.
b) C: 800 − 630 (2023) − 170 (2024) = 0; còn lỗ 2024 là 250. D: 200 − 200 (2023) = 0; còn lỗ 2023 là 70, lỗ 2024 là 180.
c) Theo kết luận, lỗ 2024 là 400: C 280, D 120.
C đã dùng 170, còn 280 − 170 = 110. D còn 70 + 120 = 190. Thuế năm 2026 của hai công ty không đổi.
d) C: (500 − 110) × 20% = 390 × 20% = 78. D: (300 − 190) × 20% = 110 × 20% = 22.""",
f"Khoản 2, 4 Điều 7 {ND}; Điều 16 {L67}")

eq((3000-1000)*.2,400); eq(4000+500-1000,3500)
E("Chi phí nghiên cứu và phát triển được trừ 200%",35,"""
Năm 2026, bốn công ty (tổng doanh thu mỗi năm trên 50 tỷ đồng, không ưu đãi, không có lỗ năm trước) có chi phí nghiên cứu và phát triển thực tế, đủ hồ sơ, đã ghi vào chi phí. Lợi nhuận kế toán dưới đây tính sau khi đã trừ chi phí này, không có điều chỉnh khác:
– X1: chi nghiên cứu 1.000; lợi nhuận 3.000.
– X2: chi nghiên cứu 1.000; lợi nhuận 600.
– X3: chi nghiên cứu 800; lỗ 200.
– X4: chi nghiên cứu 1.500, trong đó 500 lấy từ Quỹ phát triển KH&CN của công ty; lợi nhuận 4.000.""",
["Nêu mức được trừ và điều kiện khống chế.","Tính phần được trừ bổ sung và thuế TNDN của từng công ty.","So với chỉ trừ 100%, X1 giảm được bao nhiêu thuế?"],
[(0,"Tối đa 200% chi phí thực tế, tức bổ sung tối đa thêm 100%",.5,200,100),(0,"Sau khi trừ bổ sung không được lỗ",.4,"không bị lỗ|không được lỗ|không lỗ"),(1,"X1: bổ sung 1.000; thuế 2.000 × 20% = 400",.5,1000,400),(1,"X2: bổ sung 600; thuế 0",.5,600,0),(1,"X3: không được bổ sung; lỗ vẫn 200",.4,200),(1,"X4: loại 500 chi từ Quỹ; căn cứ chỉ 1.000",.6,500,1000),(1,"X4: 4.000 + 500 − 1.000 = 3.500; thuế 700",.5,3500,700),(2,"Giảm 200",.3,200)],
"""a) Chi phí nghiên cứu và phát triển được trừ tối đa 200% chi phí thực tế, tức ngoài 100% đã ghi sổ được trừ BỔ SUNG tối đa thêm 100%. Điều kiện: sau khi trừ bổ sung doanh nghiệp không bị lỗ. Không tính phần chi từ Quỹ KH&CN hoặc được bù đắp bằng nguồn khác.
b) X1: bổ sung 1.000. Thuế = (3.000 − 1.000) × 20% = 400.
X2: bổ sung tối đa 600, không phải 1.000. Thu nhập còn 0, thuế 0.
X3: đang lỗ nên không được bổ sung. Lỗ chuyển năm sau vẫn là 200.
X4: phần 500 chi từ Quỹ không được trừ, phải cộng lại. Căn cứ tính là 1.500 − 500 = 1.000, bổ sung 1.000.
Thu nhập = 4.000 + 500 − 1.000 = 3.500. Thuế = 700.
c) Nếu chỉ trừ 100%: 3.000 × 20% = 600. Giảm được 600 − 400 = 200.""",
f"Điểm a khoản 1 Điều 9; khoản 3 Điều 10 {ND}")

eq(18+5.7+40+84,147.7); eq(1647.7*.2,329.54)
E("Hóa đơn, chứng từ và thanh toán không dùng tiền mặt",45,"""
Công ty E ở Hải Phòng (địa bàn không khó khăn), tổng doanh thu mỗi năm trên 50 tỷ đồng, lợi nhuận kế toán trước thuế năm 2026 là 1.500. Các khoản sau đã ghi vào chi phí, trừ khoản 5 (đã ghi chi phí năm 2025):
1. Nhân viên mua hộ vật tư 18, trả người bán bằng tiền mặt; Công ty chuyển khoản trả lại nhân viên.
2. Nhân viên mua hộ vật tư 12 bằng thẻ cá nhân; có hóa đơn, quy chế cho phép, Công ty chuyển khoản trả lại.
3. Trong một ngày mua của một cửa hàng ba lần: 2; 1,8; 1,9, đều trả tiền mặt, có hóa đơn.
4. Mua hàng 90 đã bán hết, cuối năm chưa trả tiền; có hóa đơn, hợp đồng, biên bản bàn giao.
5. Năm 2026 trả bằng tiền mặt khoản nợ mua hàng 40 của năm 2025.
6. Thuê nhà của cá nhân 240, chuyển khoản; hợp đồng ghi giá chưa gồm thuế, Công ty nộp thay 24, có chứng từ nộp thuế.
7. Mua cá của ngư dân 25 trong một ngày, trả tiền mặt, có Bảng kê; nơi ở hiện tại của người bán thuộc địa bàn đặc biệt khó khăn.
8. Trả lương bằng tiền mặt cho một lao động làm việc tại Hải Phòng 14/tháng trong 6 tháng: 84.""",
["Xét từng khoản 1 đến 8 và giải thích.","Tính tổng số điều chỉnh tăng thu nhập chịu thuế và thuế TNDN năm 2026.","Khoản 5 điều chỉnh vào năm 2025 hay 2026? Nếu cơ quan thuế đang kiểm tra năm 2025 thì sao?"],
[(0,"Khoản 1 loại 18: nhân viên trả tiền mặt",.4,18),(0,"Khoản 2 được trừ",.3,"khoản 2|2."),(0,"Khoản 3 loại 5,7: cộng dồn trong ngày từ 5 triệu",.4,5.7),(0,"Khoản 4 được trừ",.3,90),(0,"Khoản 6 được trừ cả 240 và 24 thuế nộp thay",.4,240,24),(0,"Khoản 7 được trừ theo NĐ 441/2026",.4,"441"),(0,"Khoản 8 loại 84: từ 5 triệu trả tiền mặt, không thuộc địa bàn ngoại lệ",.5,84),(1,"18 + 5,7 + 40 + 84 = 147,7",.5,147.7),(1,"(1.500 + 147,7) × 20% = 329,54",.4,329.54),(2,"Năm 2026, kỳ trả tiền mặt, kể cả khi đang kiểm tra năm 2025",.4,2026)],
"""a) 1. Loại 18. Người lao động mua hộ cũng phải thanh toán không dùng tiền mặt.
2. Được trừ: đủ hóa đơn, quy chế và chứng từ thanh toán của cả hai bước.
3. Loại 5,7. Cùng một người bán trong ngày, tổng từ 5 triệu đồng trở lên phải thanh toán không dùng tiền mặt.
4. Được trừ 90; sau này phải trả không dùng tiền mặt.
5. Giảm chi phí 40.
6. Được trừ 240 và 24 thuế nộp thay, vì hợp đồng ghi giá chưa gồm thuế và có chứng từ nộp thuế.
7. Được trừ 25: NĐ 441/2026 không yêu cầu thanh toán không dùng tiền mặt khi người bán có nơi ở hiện tại tại địa bàn khó khăn, đặc biệt khó khăn.
8. Loại 84. Mỗi lần trả 14 triệu đồng, từ 5 triệu trở lên; người lao động không làm việc ở địa bàn được ngoại lệ.
b) Điều chỉnh tăng = 18 + 5,7 + 40 + 84 = 147,7.
Thuế = (1.500 + 147,7) × 20% = 1.647,7 × 20% = 329,54.
c) Điều chỉnh vào năm 2026, là kỳ thanh toán bằng tiền mặt, kể cả khi cơ quan thuế đã có quyết định kiểm tra năm 2025.""",
f"Khoản 1 Điều 9 {ND}, sđ NĐ 441/2026/NĐ-CP; khoản 13 Điều 3 TT 20/2026/TT-BTC")

eq(3000*.1*9/12,225); eq(3000/6000*600,300); eq(1500*.04,60)
E("Lãi vay không được trừ: vốn điều lệ góp thiếu, vay cá nhân, giai đoạn đầu tư",45,"""
Bốn công ty độc lập, không có giao dịch liên kết, số liệu năm 2026:
– F1: vốn điều lệ còn thiếu 3.000 theo tiến độ từ đầu năm, góp đủ ngày 01/10/2026. Chỉ có một khoản vay ngân hàng 8.000 trong cả năm, lãi suất 10%/năm.
– F2: vốn điều lệ còn thiếu 3.000 trong cả năm. Vay ngân hàng X 4.000, lãi 9%/năm; vay ngân hàng Y 2.000, lãi 12%/năm, đều cả năm.
– F3: vốn điều lệ còn thiếu 3.000 trong cả năm. Vay ngân hàng 2.500, lãi cả năm 250.
– F4: đã góp đủ vốn điều lệ. Vay một cá nhân 1.500 cả năm, lãi suất 24%/năm; vay ngân hàng để góp vốn vào công ty khác, lãi 300; vay ngân hàng xây nhà xưởng đang dở dang, lãi 180, lãi tiền gửi của số tiền vay chưa dùng 30. Kế toán ghi toàn bộ lãi vay vào chi phí, lãi tiền gửi vào doanh thu tài chính.""",
["Nêu cách xác định lãi vay không được trừ khi góp thiếu vốn điều lệ.","Tính lãi vay không được trừ của F1, F2, F3.","Xử lý từng khoản lãi vay của F4."],
[(0,"Vay không quá vốn thiếu: loại toàn bộ",.4,"toàn bộ"),(0,"Một khoản vay: vốn thiếu × lãi suất × thời gian; nhiều khoản: tỷ lệ vốn thiếu trên tổng vay × tổng lãi",.6,"thời gian","tỷ lệ|tổng"),(1,"F1: 3.000 × 10% × 9/12 = 225",.6,225),(1,"F2: 3.000/6.000 × 600 = 300",.6,600,300),(1,"F3: 250",.4,250),(2,"Vay cá nhân: vượt 20%/năm, loại 1.500 × 4% = 60",.5,20,60),(2,"Vay để góp vốn: 300 được trừ",.3,300),(2,"Vay xây xưởng: đưa 180 ra khỏi chi phí, ghi giá trị công trình 180 − 30 = 150",.6,180,150)],
"""a) – Số tiền vay nhỏ hơn hoặc bằng vốn điều lệ còn thiếu: loại toàn bộ lãi vay.
– Số tiền vay lớn hơn: một khoản vay thì loại = vốn còn thiếu × lãi suất × thời gian còn thiếu; nhiều khoản vay thì loại = tỷ lệ vốn còn thiếu trên tổng số tiền vay × tổng lãi vay.
b) F1: thiếu 9 tháng: 3.000 × 10% × 9/12 = 225.
F2: tổng lãi = 360 + 240 = 600; loại 3.000 / 6.000 × 600 = 300.
F3: vay 2.500 nhỏ hơn 3.000: loại toàn bộ 250.
c) F4: – Vay cá nhân: mức tối đa theo Bộ luật Dân sự 20%/năm; loại 1.500 × (24% − 20%) = 60.
– Vay để góp vốn vào công ty khác: đã góp đủ vốn điều lệ nên 300 được trừ.
– Vay xây nhà xưởng: trong giai đoạn đầu tư, bù trừ lãi vay 180 với lãi tiền gửi 30, còn 150 ghi vào giá trị công trình. Phải loại 180 khỏi chi phí và 30 khỏi doanh thu tài chính.""",
f"Khoản 9, 10, điểm b khoản 18 Điều 10 {ND}; khoản 1 Điều 468 Bộ luật Dân sự 2015")

eq(1100-.17*6000,80); eq(560-6000/12,60); eq((2000+490)*.2,498)
E("Quỹ tiền lương thực hiện: dự phòng lương và phúc lợi có số liệu gây nhiễu",40,"""
Công ty G hoạt động đủ 12 tháng, tổng doanh thu mỗi năm trên 50 tỷ đồng, lợi nhuận kế toán trước thuế năm 2026 là 2.000. Số liệu:
– Tiền lương của năm 2026 thực chi đến hạn nộp hồ sơ quyết toán: 6.000. Ngoài ra còn 150 tiền lương đã ghi chi phí năm 2026 nhưng đến hạn nộp hồ sơ quyết toán vẫn chưa chi (không thuộc quỹ dự phòng).
– Quỹ dự phòng tiền lương trích năm 2025 là 700; đến 30/6/2026 đã chi 500, còn 200 chưa sử dụng, kế toán chưa xử lý.
– Cuối năm 2026 trích quỹ dự phòng tiền lương 1.100, ghi vào chi phí.
– Chi phúc lợi trực tiếp cho người lao động 560, đủ chứng từ.""",
["Xác định quỹ tiền lương thực hiện năm 2026. Vì sao không cộng, không trừ 500?","Tính phần không được trừ của dự phòng tiền lương và phúc lợi.","Xử lý khoản 200 của quỹ dự phòng năm 2025 và khoản lương 150.","Tính thuế TNDN năm 2026.","Nếu thu nhập trước khi trích dự phòng lương chỉ còn 600 thì được trích tối đa bao nhiêu?"],
[(0,"6.000; khoản 500 là chi từ dự phòng năm trước, đề đã tách riêng",.7,6000),(1,"Dự phòng tối đa 17% × 6.000 = 1.020; loại 80",.6,1020,80),(1,"Phúc lợi tối đa 500; loại 60",.5,500,60),(2,"200 quá 6 tháng chưa dùng: giảm chi phí năm 2026",.5,200),(2,"150 chưa chi: không được trừ",.4,150),(3,"Điều chỉnh 80 + 60 + 200 + 150 = 490; thuế 498",.6,490,498),(4,"Tối đa 600, vì không được lỗ",.4,600)],
"""a) Quỹ tiền lương thực hiện là tiền lương CỦA NĂM quyết toán đã thực chi đến hạn nộp hồ sơ quyết toán: 6.000. Khoản 500 chi từ quỹ dự phòng năm 2025 không thuộc quỹ lương thực hiện năm 2026. Đề đã tách riêng nên không cộng vào, cũng không trừ ra khỏi 6.000. Chỉ trừ khi đề ghi "trong đó có" khoản chi từ dự phòng năm trước.
b) Dự phòng tối đa = 17% × 6.000 = 1.020; loại 1.100 − 1.020 = 80.
Phúc lợi tối đa = 6.000 / 12 = 500; loại 560 − 500 = 60.
c) Quỹ dự phòng năm 2025 sau 6 tháng còn 200 chưa dùng: tính giảm chi phí năm 2026, tức cộng 200 vào thu nhập.
Lương 150 chưa chi khi hết hạn nộp hồ sơ quyết toán: không được trừ.
d) Điều chỉnh tăng = 80 + 60 + 200 + 150 = 490. Thu nhập tính thuế = 2.490. Thuế = 2.490 × 20% = 498.
e) Mức 17% là 1.020 nhưng sau khi trích không được lỗ, nên chỉ được trích tối đa 600.""",
f"Điểm d khoản 4; điểm a, c khoản 8 Điều 10 {ND}")

eq(1500+100+50+80+60+400,2190); eq(5190*.2,1038)
E("Khoản chi không gắn trực tiếp với doanh thu: tổn thất, hủy hàng, tài trợ",45,"""
Công ty H có tổng doanh thu mỗi năm trên 50 tỷ đồng, lợi nhuận kế toán trước thuế năm 2026 là 3.000. Trong chi phí đã ghi:
1. Chi phí dự thầu một gói thầu không trúng: 120, đủ hồ sơ.
2. Tổn thất hàng hóa do cháy kho: 2.000. Công ty bảo hiểm phải bồi thường 1.500, dự kiến trả năm 2027.
3. Hủy hàng hết hạn: giá vốn 300 và chi phí tiêu hủy 20, đủ hồ sơ; lô hàng này đã trích dự phòng giảm giá 100 vào chi phí các năm trước.
4. Tài trợ một trường trung học phổ thông 200, đủ biên bản theo mẫu.
5. Tài trợ trực tiếp cho một người bệnh 50; biên bản chỉ có chữ ký của Công ty và người bệnh.
6. Ủng hộ giải thể thao của một hội đồng hương: 80.
7. Nghiên cứu sản phẩm mới nhưng dừng triển khai: 400, có báo cáo nghiên cứu lưu tại Công ty.
8. Lỗ do đánh giá lại cuối năm: tiền gửi ngoại tệ 60; nợ phải trả ngoại tệ 90.
9. Mua quyền sử dụng nhãn hiệu ngày 01/01/2026: 600, ghi một lần vào chi phí; Công ty chọn phân bổ 3 năm khi tính thuế.""",
["Xét từng khoản: được trừ bao nhiêu, loại bao nhiêu, vì sao.","Tính tổng điều chỉnh tăng và thuế TNDN năm 2026.","Nếu năm 2026 Công ty đã trừ toàn bộ 2.000 tổn thất thì khoản bồi thường nhận năm 2027 xử lý thế nào?"],
[(0,"Khoản 1, 4, 7 được trừ toàn bộ",.6,120,200,400),(0,"Khoản 2 chỉ trừ 500, loại 1.500",.5,500,1500),(0,"Khoản 3 trừ 220, loại 100 đã trích dự phòng",.5,220,100),(0,"Khoản 5 loại 50: thiếu xác nhận của tổ chức huy động tài trợ",.4,50),(0,"Khoản 6 loại 80",.2,80),(0,"Khoản 8 loại 60, được trừ 90",.4,60,90),(0,"Khoản 9 mỗi năm 200, loại 400",.4,200,400),(1,"Tổng 2.190; thuế 5.190 × 20% = 1.038",.6,2190,1038),(2,"Tính vào thu nhập khác năm 2027",.4,"thu nhập khác")],
"""a) 1. Được trừ 120: chi phí dự thầu không trúng thuộc khoản chi được trừ dù chưa có doanh thu.
2. Chỉ phần tổn thất KHÔNG được bồi thường: 2.000 − 1.500 = 500. Loại 1.500, dù chưa nhận tiền, vì bảo hiểm phải bồi thường.
3. Chi phí hủy = 300 − 100 đã trích dự phòng + 20 = 220. Loại 100.
4. Được trừ 200: tài trợ giáo dục, đủ hồ sơ.
5. Loại 50: tài trợ cho người bệnh phải thông qua, có xác nhận của tổ chức có chức năng huy động tài trợ.
6. Loại 80: không thuộc các nhóm tài trợ được trừ.
7. Được trừ 400: có báo cáo nghiên cứu lưu tại doanh nghiệp.
8. Loại 60 (đánh giá lại tiền gửi). Được trừ 90 (đánh giá lại nợ phải trả).
9. Phân bổ tối đa 3 năm: 600 / 3 = 200. Loại 400.
b) Điều chỉnh tăng = 1.500 + 100 + 50 + 80 + 60 + 400 = 2.190.
Thuế = (3.000 + 2.190) × 20% = 5.190 × 20% = 1.038.
c) Khoản bồi thường chưa trừ vào giá trị tổn thất thì tính vào thu nhập khác của kỳ nhận bồi thường, năm 2027.""",
f"Khoản 2 Điều 9; khoản 15, 16, 17 Điều 10 {ND}; Điều 3 TT 20/2026/TT-BTC")
