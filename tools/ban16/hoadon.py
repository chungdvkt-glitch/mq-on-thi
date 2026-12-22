PH="NĐ 125/2020/NĐ-CP (VBHN 27/2026; sđ NĐ 310/2025, NĐ 291/2026)"; HD="NĐ 254/2026/NĐ-CP; TT 91/2026/TT-BTC"
assert d(2026,11,6).weekday()==4 and d(2026,11,7).weekday()==5
E("hoadon","Giao hàng nhiều lần, đối soát, xuất khẩu, thu tiền trước",35,"""
Tháng 10 và 11/2026 (doanh nghiệp làm việc từ thứ Hai đến thứ Sáu, thuế suất 10%):
1. Hợp đồng bán 500 sản phẩm, giá chưa thuế 2/sản phẩm; giao ngày 05/10: 100; ngày 15/10: 150; ngày 28/10: 250. Khách trả đủ tiền ngày 30/11.
2. Lô hàng xuất khẩu thông quan thứ Sáu 06/11/2026.
3. Dịch vụ giao hàng số lượng lớn cho một khách trong tháng 10, hai bên đối soát theo tháng, giá trị 300.
4. Trung tâm thu trước học phí khóa kỹ năng (chịu thuế) 40 ngày 12/10, khóa học khai giảng 20/11.
5. Nhận đặt cọc 100 bảo đảm thực hiện hợp đồng ngày 20/10.
6. Công trình xây dựng: nhận tạm ứng 500 ngày 01/10; nghiệm thu đợt 1 giá trị 800 ngày 25/10.""",
["Xác định ngày lập hóa đơn và giá trị chưa thuế trên từng hóa đơn.","Tính tổng thuế GTGT đầu ra của các hóa đơn lập cho khoản 1, 4 và 6.","Hóa đơn lập ngày 28/10 nhưng ký số ngày 29/10 có được không?"],
[(0,"Khoản 1: ba hóa đơn 05/10, 15/10, 28/10 giá trị 200, 300, 500",.7,200,300,500),(0,"Khoản 2: chậm nhất ngày làm việc tiếp theo, 09/11/2026",.5,"09/11|9/11"),(0,"Khoản 3: chậm nhất 07/11/2026",.5,"07/11|7/11"),(0,"Khoản 4: 12/10, khi thu tiền",.4,"12/10"),(0,"Khoản 5: đặt cọc chưa phải lập",.4,"đặt cọc"),(0,"Khoản 6: 25/10, giá trị 800; tạm ứng chưa lập",.5,"25/10",800),(1,"(1.000 + 40 + 800) × 10% = 184",.5,184),(2,"Được: ký số chậm nhất ngày làm việc tiếp theo",.4,"ngày làm việc tiếp theo")],
"""a) 1. Giao nhiều lần: mỗi lần giao lập một hóa đơn theo giá trị giao, không chờ thu tiền: 05/10: 200; 15/10: 300; 28/10: 500.
2. Xuất khẩu: chậm nhất ngày làm việc tiếp theo từ ngày thông quan. 06/11 là thứ Sáu nên chậm nhất thứ Hai 09/11/2026.
3. Cung cấp số lượng lớn, thường xuyên cần đối soát: chậm nhất ngày 07 tháng sau: 07/11/2026; giá trị 300.
4. Dịch vụ thu tiền trước: lập khi thu tiền, 12/10, giá trị 40.
5. Tiền đặt cọc bảo đảm thực hiện hợp đồng: chưa phải lập hóa đơn.
6. Xây dựng: lập khi nghiệm thu 25/10, giá trị 800. Tiền tạm ứng 500 chưa phải lập hóa đơn.
b) (1.000 + 40 + 800) × 10% = 184.
c) Được. Thời điểm ký số có thể khác thời điểm lập nhưng chậm nhất là ngày làm việc tiếp theo kể từ thời điểm lập.""",HD)

eq(-2-10-12,-24)
E("hoadon","Hóa đơn điều chỉnh: tính số liệu ghi trên hóa đơn",35,"""
Công ty B phát hiện các hóa đơn GTGT đã gửi người mua có sai sót:
1. Ghi đơn giá 1,2, đơn giá đúng 1,0; số lượng 100; thuế suất 10%.
2. Hàng trị giá chưa thuế 500 thuộc diện thuế suất 8% nhưng ghi 10%.
3. Ghi sai mã số thuế người mua; giá trị 200, thuế 20 đều đúng.
4. Ghi sai địa chỉ người mua, mã số thuế và số tiền đúng.
5. Hàng trị giá chưa thuế 400 (thuế suất 10%), khách trả lại 30% do lỗi chất lượng.""",
["Nêu cách xử lý từng hóa đơn.","Tính số tiền hàng, tiền thuế ghi trên các hóa đơn điều chỉnh của khoản 1, 2, 5.","Tổng ảnh hưởng đến thuế đầu ra của Công ty B. Hóa đơn điều chỉnh, thay thế phải ghi dòng nội dung gì?"],
[(0,"Khoản 1, 2: lập hóa đơn điều chỉnh hoặc thay thế",.4,"điều chỉnh","thay thế"),(0,"Khoản 3: sai mã số thuế, điều chỉnh hoặc thay thế",.4,"mã số thuế"),(0,"Khoản 4: thông báo người mua, gửi Mẫu 04/SS-HĐĐT, không lập lại",.5,"04/SS"),(0,"Khoản 5: người bán lập điều chỉnh giảm, hoặc người mua lập nếu thỏa thuận",.4,"trả lại"),(1,"Khoản 1: −20 tiền hàng, −2 thuế",.5,20,2),(1,"Khoản 2: tiền hàng 0, thuế −10",.5,10),(1,"Khoản 5: −120 tiền hàng, −12 thuế",.5,120,12),(2,"Đầu ra giảm 24",.4,24),(2,"Dòng dẫn chiếu: điều chỉnh (thay thế) cho hóa đơn mẫu số, ký hiệu, số, ngày",.4,"ký hiệu","số")],
"""a) 1 và 2. Sai đơn giá, thuế suất: lập hóa đơn điều chỉnh hoặc hóa đơn thay thế.
3. Sai mã số thuế: lập hóa đơn điều chỉnh hoặc thay thế, dù số tiền đúng.
4. Chỉ sai địa chỉ: thông báo cho người mua và gửi Mẫu 04/SS-HĐĐT đến cơ quan thuế, không lập lại hóa đơn.
5. Hàng bán bị trả lại: người bán lập hóa đơn điều chỉnh giảm; nếu hai bên thỏa thuận thì người mua lập hóa đơn trả hàng.
b) Khoản 1: (1,0 − 1,2) × 100 = −20 tiền hàng; thuế −2.
Khoản 2: tiền hàng không đổi; thuế 500 × (8% − 10%) = −10.
Khoản 5: tiền hàng −400 × 30% = −120; thuế −12.
c) Thuế đầu ra giảm 2 + 10 + 12 = 24. Khoản 3 và 4 không làm thay đổi số thuế.
Hóa đơn điều chỉnh phải có dòng "Điều chỉnh cho hóa đơn Mẫu số... ký hiệu... số... ngày... tháng... năm"; hóa đơn thay thế ghi "Thay thế cho hóa đơn..." với cùng nội dung dẫn chiếu.""",HD)

eq(40*1.1,44); eq(44+3.5+6.5+35,89)
E("hoadon","Tổng hợp mức phạt vi phạm hóa đơn",35,"""
Kiểm tra Công ty C và hộ kinh doanh D (mức phạt trung bình khung; mỗi tình tiết tăng nặng cộng 10% mức trung bình):
1. Công ty C không lập hóa đơn cho 25 số, có một tình tiết tăng nặng.
2. Công ty C lập hóa đơn sai thời điểm 8 số.
3. Công ty C chuyển dữ liệu hóa đơn điện tử chậm 7 ngày làm việc.
4. Công ty C không lập hóa đơn khi tặng quà khách hàng, 1 số.
5. Công ty C bán hóa đơn khống cho đơn vị khác.
6. Hộ D không lập hóa đơn 15 số.""",
["Xác định khung và mức phạt từng hành vi.","Tổng tiền phạt của Công ty C.","Hành vi 2 xảy ra ngày 15/11/2024, phát hiện 20/12/2026 thì có phạt không?","Vì sao cần lập hóa đơn cho quà tặng? Giá tính thuế GTGT là bao nhiêu?"],
[(0,"Hành vi 1: khung 30–50, trung bình 40, tăng còn 44",.6,40,44),(0,"Hành vi 2: khung 2–5, mức 3,5",.5,3.5),(0,"Hành vi 3: khung 5–8, mức 6,5",.5,6.5),(0,"Hành vi 4: cảnh cáo",.4,"cảnh cáo"),(0,"Hành vi 5: khung 20–50, mức 35",.5,35),(0,"Hành vi 6: khung tổ chức 10–30, hộ 5–15, mức 10",.5,10),(1,"44 + 3,5 + 6,5 + 35 = 89",.3,89),(2,"Hết thời hiệu 02 năm từ 15/11/2026, không phạt",.5,"thời hiệu"),(3,"Biếu tặng phải lập hóa đơn, giá tính thuế theo hàng cùng loại",.4,"cùng loại")],
"""a) 1. Không lập 20 đến dưới 50 số: 30–50 triệu đồng; trung bình 40; tăng 10%: 44.
2. Sai thời điểm 2 đến dưới 10 số: 2–5; mức 3,5.
3. Chuyển dữ liệu chậm 6–10 ngày làm việc: 5–8; mức 6,5.
4. Không lập hóa đơn hàng biếu tặng, 1 số: cảnh cáo.
5. Cho, bán hóa đơn: 20–50; mức 35, chưa kể trách nhiệm hình sự nếu đủ yếu tố cấu thành.
6. Không lập 10 đến dưới 20 số: tổ chức 10–30; hộ bằng một nửa: 5–15; mức 10.
b) 44 + 3,5 + 6,5 + 35 = 89.
c) Thời hiệu xử phạt về hóa đơn là 02 năm, hết ngày 15/11/2026. Phát hiện ngày 20/12/2026 nên không phạt.
d) Cho, biếu, tặng hàng hóa phải lập hóa đơn như bán hàng. Giá tính thuế GTGT là giá của hàng hóa cùng loại tại thời điểm tặng, trừ trường hợp khuyến mại đúng pháp luật thương mại có giá tính thuế bằng 0.""",PH+"; "+HD)

eq((500-380)*.2,24); eq(74+14.8+20+2.22,111.02)
E("hoadon","Bán hàng không lập hóa đơn: hậu quả về thuế",35,"""
Năm 2026 Công ty E bán hàng 10 lần không lập hóa đơn (10 số), tổng giá chưa thuế 500, thuế suất GTGT 10%. Giá vốn của số hàng này 380, có hóa đơn đầu vào hợp lệ, đã khấu trừ GTGT nhưng chưa tính vào chi phí. Thuế suất TNDN 20%, Công ty có lãi. Cơ quan thuế kết luận hành vi khai sai dẫn đến thiếu thuế; số ngày chậm nộp bình quân 100.""",
["Tính thuế GTGT, TNDN thiếu.","Tính tiền phạt khai sai, phạt về hóa đơn và tiền chậm nộp.","Tổng số tiền phải nộp, so sánh với số thuế ban đầu.","Nếu bị kết luận trốn thuế, phạt 2 lần thì tổng số là bao nhiêu (vẫn phạt về hóa đơn như trên)?"],
[(0,"GTGT 50",.4,50),(0,"TNDN (500 − 380) × 20% = 24; tổng 74",.6,24,74),(1,"Phạt khai sai 74 × 20% = 14,8",.4,14.8),(1,"Không lập 10 số: khung 10–30, mức 20",.5,20),(1,"Chậm nộp 74 × 0,03% × 100 = 2,22",.4,2.22),(2,"Tổng 111,02, gấp 1,5 lần số thuế",.5,111.02),(3,"74 + 148 + 20 + 2,22 = 244,22",.5,148,244.22)],
"""a) GTGT đầu ra thiếu = 500 × 10% = 50 (đầu vào đã khấu trừ).
TNDN thiếu = (500 − 380) × 20% = 24. Tổng 74.
b) Phạt khai sai = 74 × 20% = 14,8.
Không lập hóa đơn 10 đến dưới 20 số: 10–30 triệu đồng, mức trung bình 20.
Tiền chậm nộp = 74 × 0,03% × 100 = 2,22.
c) Tổng = 74 + 14,8 + 20 + 2,22 = 111,02, bằng khoảng 1,5 lần số thuế đáng lẽ phải nộp.
d) Trốn thuế phạt 2 lần: 74 × 2 = 148. Tổng = 74 + 148 + 20 + 2,22 = 244,22.
Tiền phạt và tiền chậm nộp không được tính vào chi phí được trừ.""",PH)

eq(4+.3,4.3); eq(40+20+3+33,96)
E("hoadon","Kiểm tra sáu hóa đơn đầu vào trước khi kê khai",40,"""
Kế toán đại lý thuế nhận hóa đơn đầu vào của Công ty F (khấu trừ, thuế suất 10%), số tiền đã gồm thuế nếu là hóa đơn GTGT:
1. Ký hiệu 1C26TAB, 44, chuyển khoản, mua vật tư cho hoạt động chịu thuế.
2. Ký hiệu 2C26TBC, 20, chuyển khoản, mua dịch vụ sửa chữa.
3. Ký hiệu 1C26MDD, 3,3, trả tiền mặt, mua văn phòng phẩm.
4. Hai hóa đơn 1C26TEE cùng ngày, cùng người bán, 3,3 và 2,75, đều trả tiền mặt.
5. Ký hiệu 1C26TGG, 22, chuyển khoản, ghi sai mã số thuế của Công ty F.
6. Ký hiệu 1K26THH, 33, chuyển khoản, dùng riêng cho hoạt động không chịu thuế GTGT.""",
["Đọc loại hóa đơn theo ký hiệu của khoản 1, 2, 3 và 6.","Khoản nào được khấu trừ GTGT? Tính tổng thuế được khấu trừ.","Khoản 5 phải làm gì?","Tính chi phí ghi nhận của khoản 1, 2, 3 và 6."],
[(0,"1C…T: hóa đơn GTGT có mã; 2C…T: hóa đơn bán hàng có mã",.5,"hóa đơn bán hàng"),(0,"1C…M: từ máy tính tiền; 1K: GTGT không mã",.5,"máy tính tiền","không mã"),(1,"Khoản 1 khấu trừ 4; khoản 3 khấu trừ 0,3 vì dưới 5 triệu",.5,4,"0,3"),(1,"Khoản 2: hóa đơn bán hàng không có thuế để khấu trừ",.4,"không có"),(1,"Khoản 4: cộng 6,05 từ 5 triệu trả tiền mặt, không khấu trừ",.6,6.05),(1,"Khoản 6: dùng cho hoạt động không chịu thuế, không khấu trừ; tổng 4,3",.5,4.3),(2,"Yêu cầu người bán lập hóa đơn điều chỉnh hoặc thay thế rồi mới khấu trừ",.4,"điều chỉnh|thay thế"),(3,"40 + 20 + 3 + 33 = 96",.5,96)],
"""a) 1C26TAB: hóa đơn GTGT, có mã, năm 2026, doanh nghiệp đăng ký sử dụng. 2C26TBC: hóa đơn bán hàng, có mã. 1C26MDD: hóa đơn GTGT có mã, khởi tạo từ máy tính tiền. 1K26THH: hóa đơn GTGT không mã.
b) 1. Được khấu trừ: 44 / 1,1 × 10% = 4.
2. Hóa đơn bán hàng không có dòng thuế GTGT nên không có thuế để khấu trừ.
3. Hóa đơn từ máy tính tiền vẫn hợp lệ; 3,3 dưới 5 triệu đồng nên trả tiền mặt được: khấu trừ 0,3.
4. Mua cùng ngày, cùng người bán thì cộng lại: 3,3 + 2,75 = 6,05, từ 5 triệu đồng mà trả tiền mặt: không được khấu trừ 0,55.
5. Sai mã số thuế người mua: chưa được khấu trừ.
6. Dùng riêng cho hoạt động không chịu thuế: không được khấu trừ 3.
Tổng được khấu trừ = 4 + 0,3 = 4,3.
c) Yêu cầu người bán lập hóa đơn điều chỉnh hoặc thay thế, sau đó kê khai theo hóa đơn đúng.
d) Khoản 1: 40; khoản 2: 20; khoản 3: 3; khoản 6: 33 (gồm thuế không được khấu trừ). Tổng 96.""",HD+"; Luật Thuế GTGT (VBHN 114)")

eq(20+10+.5,30.5)
E("hoadon","Bán qua đại lý, điều chuyển kho, bán lẻ và thu hộ",35,"""
Tháng 11/2026 Công ty G (khấu trừ, thuế suất 10%) có:
1. Xuất 300 sản phẩm cho đại lý bán đúng giá; trong tháng đại lý bán được 200, giá chưa thuế 1/sản phẩm. Hoa hồng 5% trên giá chưa thuế, đại lý là doanh nghiệp khấu trừ.
2. Điều chuyển 100 sản phẩm từ kho Hải Phòng sang kho Hà Nội.
3. Cửa hàng bán lẻ dùng máy tính tiền, tổng thu trong tháng 110 đã gồm thuế.
4. Tặng khách hàng 5 sản phẩm, không thuộc chương trình khuyến mại đăng ký.
5. Thu hộ tiền điện 12 cho đơn vị thuê chung tòa nhà, chuyển trả đủ.
6. Xuất 10 sản phẩm làm nguyên liệu cho phân xưởng khác của Công ty.""",
["Mỗi nghiệp vụ dùng hóa đơn hoặc chứng từ gì? Nêu mẫu số, ký tự liên quan nếu có.","Tính thuế GTGT đầu ra của Công ty G.","Ai lập hóa đơn hoa hồng? Tính giá trị hoa hồng và thuế GTGT ghi trên hóa đơn đó."],
[(0,"Hàng gửi đại lý: phiếu xuất kho hàng gửi bán đại lý, mẫu số 6, ký tự B",.5,"gửi bán đại lý"),(0,"Khi đại lý bán được: Công ty lập hóa đơn GTGT cho 200 sản phẩm",.4,200),(0,"Điều chuyển kho: phiếu xuất kho kiêm vận chuyển nội bộ, ký tự N",.5,"vận chuyển nội bộ"),(0,"Bán lẻ: hóa đơn từ máy tính tiền, ký tự M; quà tặng: hóa đơn GTGT",.5,"máy tính tiền"),(0,"Thu hộ và luân chuyển nội bộ để sản xuất: không lập hóa đơn",.5,"thu hộ"),(1,"20 + 10 + 0,5 = 30,5",.6,20,30.5),(2,"Đại lý lập; hoa hồng 10, thuế 1",.6,"đại lý lập",10,1)],
"""a) 1. Khi giao hàng: phiếu xuất kho hàng gửi bán đại lý điện tử (mẫu số 6, ký tự thứ tư là B). Khi hàng bán được: Công ty lập hóa đơn GTGT giao đại lý cho 200 sản phẩm đã bán.
2. Phiếu xuất kho kiêm vận chuyển nội bộ điện tử (mẫu số 6, ký tự N).
3. Hóa đơn GTGT khởi tạo từ máy tính tiền (ký tự M), lập từng lần bán.
4. Hóa đơn GTGT, giá theo hàng cùng loại.
5. Thu hộ: không lập hóa đơn, dùng chứng từ thu, chi.
6. Luân chuyển nội bộ để tiếp tục sản xuất: không lập hóa đơn, dùng phiếu xuất kho nội bộ.
b) Bán qua đại lý: 200 × 10% = 20. Bán lẻ: 110 / 1,1 × 10% = 10. Quà tặng: 5 × 1 × 10% = 0,5. Tổng 30,5.
c) Hóa đơn hoa hồng do đại lý lập giao Công ty G: 200 × 5% = 10; thuế GTGT 1. Công ty được khấu trừ 1 nếu đủ điều kiện.""",HD)
