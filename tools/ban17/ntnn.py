L="NĐ 320/2025/NĐ-CP (khoản 3 Điều 12); TT 20/2026/TT-BTC; TT 69/2025/TT-BTC"
eq(570/.95,600); eq(600/.95,631.5789473684); eq(520+50+30,600)
E("ntnn","Dạng đề thi: hợp đồng net bằng ngoại tệ, trả thay vé và khách sạn",35,"""
Tháng 11/2026 Công ty A (GTGT khấu trừ) thuê tổ chức nước ngoài không có cơ sở thường trú làm dịch vụ kỹ thuật tại Việt Nam. Hợp đồng ghi giá net 20.000 USD, nhà thầu nhận đủ, Công ty A chịu mọi loại thuế và trả thay tiền vé, khách sạn cho chuyên gia là 50. Tỷ giá tính thuế đề cho 26.000 đồng/USD. Tỷ lệ GTGT 5%, TNDN 5%. Dịch vụ phục vụ hoạt động chịu thuế GTGT.""",
["Xác định thu nhập net của nhà thầu bằng đồng Việt Nam.","Tính thuế TNDN và GTGT nộp thay.","Tổng tiền Công ty A phải chi, thuế GTGT được khấu trừ và chi phí được trừ là bao nhiêu?","Hạn khai, nộp thuế nếu thanh toán một lần ngày 16/11/2026?"],
[(0,"20.000 × 26.000 = 520",.4,520),(0,"Cộng khoản trả thay 50 thành 570",.6,570),(1,"Doanh thu tính TNDN 570 / 0,95 = 600; TNDN 30",.6,600,30),(1,"Doanh thu tính GTGT 600 / 0,95 = 631,579; GTGT 31,579",.6,631.579,31.579),(2,"Tổng chi 631,579",.4,631.579),(2,"Khấu trừ 31,579; chi phí được trừ 600",.6,31.579,600),(3,"10 ngày: chậm nhất 26/11/2026",.4,"26/11")],
"""a) 20.000 USD × 26.000 = 520 triệu đồng. Vé, khách sạn trả thay 50 cũng là lợi ích nhà thầu được hưởng nên cộng vào: 520 + 50 = 570.
b) Doanh thu tính TNDN = 570 / (1 − 5%) = 600; TNDN = 30.
Doanh thu tính GTGT = 600 / (1 − 5%) = 631,579; GTGT = 31,579.
c) Tổng chi = 570 + 30 + 31,579 = 631,579.
GTGT nộp thay 31,579 được khấu trừ theo chứng từ nộp thuế. Chi phí được trừ = 520 + 50 + 30 = 600.
d) Khai theo từng lần thanh toán, chậm nhất ngày thứ 10: 26/11/2026.
BẪY: quên cộng 50 trả thay; hoặc nhân 5% trực tiếp trên 570.""",L+"; NĐ 252/2026/NĐ-CP; TT 89/2026/TT-BTC")

eq(20+5+25+30,80); eq(10+30+38+4.75+9.5+19.4+.8,112.45)
E("ntnn","Bẫy chọn tỷ lệ: bảy khoản trả cho nhà thầu nước ngoài",40,"""
Tháng 10/2026 Công ty B trả cho các tổ chức nước ngoài không có cơ sở thường trú, giá gross đã gồm mọi loại thuế:
1. Lãi vay 200.
2. Chuyển giao công nghệ 300.
3. Phí quản lý khách sạn 400.
4. Thuê cần cẩu 100.
5. Thuê tàu biển 500.
6. Thi công công trình có bao thầu vật liệu 1.000.
7. Phí tái bảo hiểm ra nước ngoài 800.
Quy ước của đề: doanh thu tính TNDN không gồm GTGT; dịch vụ cho thuê, quản lý áp GTGT 5%.""",
["Khoản nào không chịu GTGT? Nêu tỷ lệ GTGT của các khoản còn lại.","Nêu tỷ lệ TNDN và tính thuế TNDN từng khoản.","Tính tổng GTGT, TNDN và số tiền thực trả của khoản 3.","Nhóm các tỷ lệ TNDN 0,1%, 1%, 2%, 5%, 10% theo loại thu nhập để dễ nhớ."],
[(0,"Không chịu GTGT: lãi vay, chuyển giao công nghệ, tái bảo hiểm",.5,"lãi vay","công nghệ","tái bảo hiểm"),(0,"Quản lý, cho thuê 5%: 20; 5; 25. Xây dựng có bao thầu 3%: 30",.5,20,5,25,30),(1,"Lãi vay 5%: 10; công nghệ 10%: 30",.4,10,30),(1,"Quản lý khách sạn 10% × 380 = 38",.5,380,38),(1,"Cần cẩu 5% × 95 = 4,75; tàu biển 2% × 475 = 9,5",.5,4.75,9.5),(1,"Xây dựng 2% × 970 = 19,4; tái bảo hiểm 0,1% × 800 = 0,8",.5,19.4,.8),(2,"GTGT 80; TNDN 112,45; khoản 3 thực trả 342",.6,80,112.45,342),(3,"Xếp đúng các nhóm tỷ lệ",.4,"0,1%","10%")],
"""a) Không chịu GTGT: lãi vay (cấp tín dụng), chuyển giao công nghệ, tái bảo hiểm ra nước ngoài.
Quản lý khách sạn: 400 × 5% = 20. Cần cẩu: 100 × 5% = 5. Tàu biển: 500 × 5% = 25. Xây dựng có bao thầu: 1.000 × 3% = 30.
b) 1. Lãi vay 5%: 200 × 5% = 10.
2. Chuyển giao công nghệ là tiền bản quyền 10%: 300 × 10% = 30.
3. Quản lý khách sạn 10%, không phải 5% như dịch vụ thường: (400 − 20) × 10% = 380 × 10% = 38.
4. Thuê máy móc 5%: (100 − 5) × 5% = 4,75.
5. Thuê tàu biển 2%, khác thuê máy móc: (500 − 25) × 2% = 9,5.
6. Xây dựng 2%: (1.000 − 30) × 2% = 19,4.
7. Tái bảo hiểm 0,1%: 0,8.
c) GTGT = 20 + 5 + 25 + 30 = 80. TNDN = 10 + 30 + 38 + 4,75 + 9,5 + 19,4 + 0,8 = 112,45.
Khoản 3 thực trả = 400 − 20 − 38 = 342.
d) 0,1%: chuyển nhượng chứng khoán, tái bảo hiểm.
1%: bán hàng hóa.
2%: xây dựng, vận tải, thuê tàu bay, tàu biển, chuyển nhượng vốn, dịch vụ kèm hàng không tách được.
5%: dịch vụ, lãi vay, thuê máy móc.
10%: bản quyền; quản lý nhà hàng, khách sạn, casino.""",L)

eq(1140/.95,1200); eq(1200/.95*.05,63.1578947); eq(3+6.158,9.158); eq(9.158*.0003*40,.109896); eq(9.158*.2,1.8316)
E("ntnn","Bẫy tìm lỗi: kế toán quy đổi giá net sai",30,"""
Công ty C ký hợp đồng dịch vụ với nhà thầu nước ngoài, giá net 1.140, tỷ lệ GTGT 5%, TNDN 5%. Kế toán tính: TNDN = 1.140 × 5% = 57; GTGT = 1.140 × 5% = 57; đã khai, nộp đúng hạn 114.""",
["Chỉ ra lỗi và tính lại số thuế đúng.","Công ty tự phát hiện, khai bổ sung và nộp phần thiếu khi đã chậm 40 ngày, trước khi có quyết định kiểm tra. Phải nộp thêm những gì?","Nếu cơ quan thuế kiểm tra phát hiện và kết luận khai sai thì thêm khoản nào?","Vì sao phải quy đổi TNDN trước, GTGT sau?"],
[(0,"Tính thẳng trên giá net là sai, phải chia cho (1 − 5%)",.4,"chia|0,95|1 − 5%|1 - 5%"),(0,"TNDN: 1.140 / 0,95 = 1.200; thuế 60",.6,1200,60),(0,"GTGT: 1.200 / 0,95 = 1.263,158; thuế 63,158",.6,1263.158,63.158),(1,"Thiếu 3 + 6,158 = 9,158",.4,9.158),(1,"Chậm nộp 9,158 × 0,03% × 40 = 0,11; không bị phạt khai sai",.5,.11,"không bị phạt|không phạt"),(2,"Phạt 20% × 9,158 = 1,832",.4,1.832),(3,"Giá tính GTGT gồm cả thuế TNDN nên phải có doanh thu tính TNDN trước",.4,"gồm")],
"""a) 1.140 là số nhà thầu nhận sau thuế, chưa phải doanh thu tính thuế.
Doanh thu tính TNDN = 1.140 / (1 − 5%) = 1.200; TNDN = 60.
Doanh thu tính GTGT = 1.200 / (1 − 5%) = 1.263,158; GTGT = 63,158.
Kiểm tra: 1.263,158 − 63,158 − 60 = 1.140.
b) Thiếu TNDN 3, GTGT 6,158; tổng 9,158. Tiền chậm nộp = 9,158 × 0,03% × 40 = 0,11. Tự khai bổ sung trước khi có quyết định kiểm tra nên không bị phạt khai sai.
c) Thêm tiền phạt 20% × 9,158 = 1,832, ngoài thuế thiếu và tiền chậm nộp.
d) Doanh thu tính GTGT là doanh thu chưa trừ các loại thuế, tức đã gồm thuế TNDN. Phải tìm doanh thu tính TNDN (1.200) rồi mới quy tiếp sang doanh thu tính GTGT.""",L+"; Luật QLT 108/2025/QH15; NĐ 125/2020/NĐ-CP (VBHN 27/2026)")

eq(1000/.95*.05,52.6315789); eq(300-120-52.632,127.368)
E("ntnn","Dạng liên hoàn: thuế nhà thầu nối sang GTGT và TNDN của bên Việt Nam",40,"""
Tháng 9/2026 Công ty D (GTGT khấu trừ, có lãi, thuế suất TNDN 20%) thanh toán cho các tổ chức nước ngoài không có cơ sở thường trú:
1. Tư vấn phục vụ hoạt động chịu thuế: giá net 950; GTGT 5%, TNDN 5%.
2. Tiền chuyển giao công nghệ: giá gross 400, nhà thầu chịu thuế; TNDN 10%.
3. Lãi vay: net 190; TNDN 5%.
Trong tháng, thuế GTGT đầu ra 300; đầu vào trong nước được khấu trừ 120. Các khoản chi đủ điều kiện được trừ, không bị khống chế.""",
["Tính thuế nhà thầu của từng khoản.","Tính thuế GTGT phải nộp của Công ty D. Nếu tháng 9 chưa có chứng từ nộp GTGT thay nhà thầu thì số phải nộp là bao nhiêu?","Tính chi phí được trừ của ba khoản và số thuế TNDN giảm được.","Vì sao thuế TNDN khoản 1, 3 được tính vào chi phí, còn khoản 2 thì không cộng thêm?"],
[(0,"Khoản 1: TNDN 50; GTGT 52,632",.6,50,52.632),(0,"Khoản 2: TNDN 40, không chịu GTGT, thực trả 360",.5,40,360),(0,"Khoản 3: 190 / 0,95 = 200; TNDN 10",.4,200,10),(1,"300 − 120 − 52,632 = 127,368",.5,127.368),(1,"Chưa có chứng từ: 180",.3,180),(2,"1.000 + 400 + 200 = 1.600; giảm thuế 320",.6,1600,320),(3,"Net: thuế do bên Việt Nam gánh; gross: thuế đã nằm trong giá hợp đồng",.5,"net","gross")],
"""a) 1. Doanh thu tính TNDN = 950 / 0,95 = 1.000; TNDN = 50. Doanh thu tính GTGT = 1.000 / 0,95 = 1.052,632; GTGT = 52,632.
2. Chuyển giao công nghệ không chịu GTGT; TNDN = 400 × 10% = 40; thực trả 360.
3. Lãi vay không chịu GTGT; 190 / 0,95 = 200; TNDN = 10.
b) GTGT nộp thay 52,632 được khấu trừ theo chứng từ nộp thuế: phải nộp = 300 − 120 − 52,632 = 127,368.
Chưa có chứng từ nộp thuế thì chưa được khấu trừ: 300 − 120 = 180; khấu trừ ở kỳ có chứng từ.
c) Khoản 1: 950 + 50 = 1.000. Khoản 2: 400. Khoản 3: 190 + 10 = 200. Tổng 1.600. Thuế TNDN giảm = 1.600 × 20% = 320.
d) Giá net: Công ty D gánh thuế TNDN của nhà thầu nên đó là chi phí thực tế của Công ty. Giá gross: 40 trừ vào tiền trả nhà thầu, đã nằm trong 400; cộng thêm nữa là tính hai lần.""",L+"; NĐ 181/2025/NĐ-CP")
