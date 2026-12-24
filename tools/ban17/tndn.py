L="Luật Thuế TNDN 67/2025/QH15 (VBHN 113); NĐ 320/2025/NĐ-CP (VBHN 74/2026)"
eq(140500-125560,14940); eq(12940*.2+500,3088); eq(3088-2600,488); eq(3088*.8,2470.4)
E("tndn","Dạng đề thi: quyết toán có lãi tỷ giá, thu nhập nước ngoài, lỗ hết hạn",50,"""
Công ty A kinh doanh thương mại (khấu trừ GTGT, không ưu đãi), tổng doanh thu năm 2025 là 120.000. Số liệu năm 2026:
– Doanh thu bán hàng 140.000.
– Doanh thu tài chính 650, gồm: lãi tỷ giá phát sinh khi trả nợ trong năm 300; lãi do đánh giá lại nợ phải trả ngoại tệ cuối năm 200; lãi do đánh giá lại tiền gửi ngoại tệ cuối năm 150.
– Thu nhập khác: lợi nhuận được chia từ liên doanh trong nước đã nộp thuế TNDN 4.000; lợi nhuận nhận về từ dự án ở nước ngoài 8.500 (sau khi nộp thuế thu nhập ở nước đó 15%, có chứng từ).
– Chi phí 128.000, trong đó:
  a. Mua hàng của Công ty B 2.200, cuối năm chưa trả tiền, có hóa đơn.
  b. Mua hàng của một cá nhân 900, trả tiền mặt, hàng đã bán hết.
  c. Sửa chữa, cải tạo mặt bằng kho 1.500, cuối năm chưa hoàn thành.
  d. Phạt vi phạm hành chính 40.
– Lỗ chưa chuyển: năm 2020 là 2.000; năm 2022 là 1.200; năm 2024 là 800.
– Đã tạm nộp 4 quý 2.600.""",
["Xử lý từng khoản doanh thu tài chính và chi phí a, b, c, d.","Số lỗ nào được chuyển vào năm 2026? Tính thu nhập tính thuế của hoạt động trong nước.","Tính thuế đối với thu nhập nước ngoài và tổng thuế phải nộp.","Còn phải nộp bao nhiêu? Có bị tính chậm nộp do tạm nộp thiếu không? Hạn quyết toán?"],
[(0,"Lãi đánh giá lại tiền gửi 150: không tính vào thu nhập chịu thuế",.4,150),(0,"Lãi tỷ giá phát sinh 300 và đánh giá lại nợ phải trả 200: tính",.3,300,200),(0,"Chưa trả tiền vẫn được trừ 2.200",.3,"được trừ"),(0,"Loại 900 trả tiền mặt, 1.500 chưa hoàn thành, 40 tiền phạt",.6,900,1500,40),(1,"Lỗ 2020 đã hết 5 năm (hạn cuối 2025); chuyển 1.200 + 800 = 2.000",.5,2025,2000),(1,"140.500 − 125.560 = 14.940; trừ lỗ còn 12.940",.6,125560,12940),(2,"Quy về trước thuế 8.500 / 85% = 10.000; thuế Việt Nam 2.000; trừ 1.500; nộp thêm 500",.7,10000,1500,500),(2,"Trong nước 12.940 × 20% = 2.588; tổng 3.088",.4,2588,3088),(3,"Còn nộp 488; 80% là 2.470,4 nhỏ hơn 2.600 nên không bị chậm nộp",.5,488,2470.4),(3,"Hạn 31/3/2027",.2,"31/3/2027|31/03/2027")],
"""a) Lãi tỷ giá phát sinh trong kỳ 300 và lãi đánh giá lại nợ phải trả cuối kỳ 200: tính vào thu nhập. Lãi đánh giá lại tiền gửi, nợ phải thu cuối năm: không tính, loại 150.
a. Mua hàng chưa trả tiền: được trừ; sau này trả tiền mặt thì giảm chi phí ở kỳ trả.
b. Từ 5 triệu đồng trả tiền mặt: loại 900.
c. Chưa hoàn thành, còn là chi phí xây dựng cơ bản: loại 1.500.
d. Phạt vi phạm hành chính: loại 40.
b) Lỗ được chuyển liên tục không quá 5 năm kể từ năm sau năm lỗ. Lỗ 2020 chỉ chuyển đến 2025: hết hạn. Lỗ 2022 và 2024: 1.200 + 800 = 2.000.
Doanh thu tính thuế trong nước = 140.000 + 300 + 200 = 140.500.
Chi phí được trừ = 128.000 − 900 − 1.500 − 40 = 125.560.
Thu nhập = 14.940. Lợi nhuận liên doanh 4.000 được miễn thuế nên không cộng vào. Trừ lỗ 2.000 còn 12.940.
c) Thu nhập nước ngoài trước thuế = 8.500 / (1 − 15%) = 10.000. Thuế tính theo Việt Nam 10.000 × 20% = 2.000. Đã nộp ở nước ngoài 1.500, không vượt 2.000 nên trừ hết. Nộp thêm 500.
Trong nước: doanh thu năm trước trên 50 tỷ nên 12.940 × 20% = 2.588.
Tổng = 2.588 + 500 = 3.088.
d) Còn phải nộp = 3.088 − 2.600 = 488. 80% × 3.088 = 2.470,4; đã tạm nộp 2.600 nên không bị tính chậm nộp phần tạm nộp. Hạn 31/3/2027.
BẪY: tính thuế trên 8.500 thay vì 10.000; cộng cả cổ tức 4.000; chuyển cả lỗ 2020.""","Khoản 3 Điều 3, Điều 4, 7, 9, 10 NĐ 320/2025/NĐ-CP (VBHN 74/2026); Luật Thuế TNDN 67/2025/QH15; NĐ 252/2026/NĐ-CP")

eq(60000-41000-6000,13000); eq(13000*.1*.5+2000*.2,1050); eq(840-700,140)
E("tndn","Dạng đề thi: hoạt động ưu đãi và không ưu đãi, phân bổ chi phí chung",50,"""
Công ty Bệnh viện B có hoạt động khám chữa bệnh hưởng ưu đãi (đề cho): thuế suất 10%, miễn 4 năm, giảm 50% trong 5 năm tiếp theo, năm đầu có thu nhập chịu thuế là 2022. Hoạt động bán thuốc cho khách ngoài không được ưu đãi. Tổng doanh thu năm 2025 là 95.000. Năm 2026:
– Doanh thu khám chữa bệnh 60.000; bán thuốc 40.000.
– Chi phí trực tiếp: khám chữa bệnh 42.000; bán thuốc 34.000. Chi phí quản lý chung 10.000 không tách riêng được.
– Trong chi phí khám chữa bệnh có 400 tiền vận chuyển, lắp đặt máy X-quang mua cuối năm, đến 2027 mới dùng.
– Năm 2026 trả bằng tiền mặt 600 nợ mua vật tư khám chữa bệnh của năm 2024 (năm 2024 đã tính vào chi phí được trừ; giả định điều chỉnh vào hoạt động khám chữa bệnh).
– Nhận tài trợ 2.000 để chữa bệnh nhân đạo, đã dùng đúng mục đích, chưa ghi vào doanh thu ở trên.
– Đã tạm nộp 4 quý 700.""",
["Phân bổ chi phí chung cho từng hoạt động.","Xử lý khoản 400, 600 và 2.000.","Năm 2026 là năm thứ mấy của ưu đãi? Tính thuế từng hoạt động và tổng số.","Tính số còn phải nộp và phần tạm nộp thiếu so với 80%."],
[(0,"Theo doanh thu 60:40: khám 6.000, thuốc 4.000",.5,6000,4000),(1,"400 tính vào nguyên giá, không phải chi phí năm 2026",.4,"nguyên giá"),(1,"600 trả tiền mặt: giảm chi phí của năm 2026, không sửa năm 2024",.5,2026),(1,"Tài trợ dùng đúng mục đích: miễn thuế",.3,"miễn"),(2,"Khám: 60.000 − 41.000 − 6.000 = 13.000",.5,13000),(2,"Năm thứ 5, bắt đầu giảm 50%: 13.000 × 10% × 50% = 650",.6,650),(2,"Thuốc: 2.000 × 20% = 400; tổng 1.050",.5,400,1050),(3,"Còn nộp 350; 80% là 840, thiếu 140",.5,350,840,140)],
"""a) Không tách riêng được chi phí chung thì phân bổ theo doanh thu: khám chữa bệnh 10.000 × 60% = 6.000; bán thuốc 10.000 × 40% = 4.000.
b) 400 là chi phí đưa tài sản vào sử dụng, tính vào nguyên giá máy, khấu hao từ khi đưa vào dùng: loại khỏi chi phí 2026.
600: khoản đã tính chi phí khi chưa trả tiền, nay trả tiền mặt thì điều chỉnh giảm chi phí vào kỳ trả tiền là năm 2026.
2.000: tài trợ nhận được dùng cho hoạt động từ thiện, nhân đạo đúng mục đích là thu nhập miễn thuế.
c) Miễn thuế 2022, 2023, 2024, 2025. Năm 2026 là năm thứ 5, năm đầu tiên giảm 50%.
Khám chữa bệnh: chi phí trực tiếp được trừ = 42.000 − 400 − 600 = 41.000. Thu nhập = 60.000 − 41.000 − 6.000 = 13.000. Thuế = 13.000 × 10% × 50% = 650.
Bán thuốc: 40.000 − 34.000 − 4.000 = 2.000. Doanh thu năm trước trên 50 tỷ nên thuế suất 20%: 400.
Tổng = 1.050.
d) Còn phải nộp = 1.050 − 700 = 350. Mức tạm nộp tối thiểu = 80% × 1.050 = 840; thiếu 840 − 700 = 140, phần này bị tính chậm nộp từ sau hạn tạm nộp quý 4.
BẪY: đếm năm ưu đãi từ năm thành lập; áp 10% cho cả tiền bán thuốc.""",L+"; NĐ 252/2026/NĐ-CP")

eq(200*.15*.7,21); eq(500*.2+100*.17,117); eq(1000*.17+600*.2,290); eq(300*.2*.7,42)
E("tndn","Bẫy thuế suất 15%, 17%, 20%: năm nào quyết định, khoản nào bị loại",35,"""
Năm 2026, năm công ty không hưởng ưu đãi đầu tư, có (doanh thu là tổng doanh thu cả năm):
– Công ty A (độc lập): doanh thu 2025 là 2.800; doanh thu 2026 là 4.000; thu nhập tính thuế 200.
– Công ty B: doanh thu 2025 là 2.800, 2026 là 12.000; do tập đoàn có doanh thu 500 tỷ nắm 100% vốn; thu nhập tính thuế 200.
– Công ty C (độc lập): kinh doanh karaoke và quán ăn, hạch toán riêng; doanh thu 2025 là 8.000, 2026 là 11.000; thu nhập tính thuế karaoke 500, quán ăn 100.
– Công ty D (độc lập): doanh thu 2025 là 30.000, 2026 là 35.000; thu nhập bán hàng 1.000, chuyển nhượng bất động sản 600.
– Công ty E (độc lập): doanh thu 2025 là 60.000, 2026 là 9.000; thu nhập tính thuế 300.""",
["Tính thuế TNDN năm 2026 của từng công ty.","Doanh thu năm nào dùng để xác định thuế suất, năm nào dùng để xét giảm 30%?","Nêu các khoản thu nhập, đối tượng không được áp dụng 15% và 17%."],
[(0,"A: 200 × 15% = 30, giảm 30% còn 21",.5,30,21),(0,"B: công ty con của bên không đủ điều kiện: 20%, thuế 40",.5,40),(0,"C: karaoke chịu TTĐB nên 20% là 100; quán ăn 17% là 17; tổng 117",.7,100,17,117),(0,"D: 170 + 120 = 290",.5,170,120,290),(0,"E: 300 × 20% = 60, giảm còn 42",.5,60,42),(1,"Thuế suất: doanh thu năm trước liền kề; giảm 30%: doanh thu chính năm đó không quá 10 tỷ",.6,"năm trước","10 tỷ"),(2,"Chuyển nhượng vốn, bất động sản; thu nhập ở nước ngoài; hàng hóa, dịch vụ chịu TTĐB; công ty con, liên kết không đủ điều kiện",.6,"bất động sản","tiêu thụ đặc biệt|TTĐB")],
"""a) A: doanh thu 2025 là 2.800, không quá 3 tỷ: 15%. Thuế 30. Doanh thu 2026 là 4.000, không quá 10 tỷ: giảm 30%, còn 21.
B: là công ty con của doanh nghiệp không đủ điều kiện nên không áp 15%, 17%: 200 × 20% = 40. Doanh thu 2026 trên 10 tỷ: không giảm.
C: doanh thu 2025 là 8.000, thuộc mức 17%. Nhưng thu nhập từ kinh doanh dịch vụ chịu thuế TTĐB (karaoke) không áp mức này: 500 × 20% = 100. Quán ăn 100 × 17% = 17. Tổng 117. Doanh thu 2026 trên 10 tỷ: không giảm.
D: bán hàng 1.000 × 17% = 170; bất động sản 600 × 20% = 120. Tổng 290.
E: doanh thu 2025 trên 50 tỷ: 20%, thuế 60. Doanh thu 2026 là 9.000, không quá 10 tỷ: giảm 30%, còn 42.
b) Thuế suất xét theo tổng doanh thu của năm trước liền kề (2025). Giảm 30% xét theo doanh thu của chính năm 2026, không quá 10 tỷ đồng.
c) Không áp dụng cho: thu nhập từ chuyển nhượng vốn, chuyển nhượng bất động sản (trừ nhà ở xã hội), chuyển nhượng dự án; thu nhập từ sản xuất, kinh doanh ở nước ngoài; dầu khí, khai thác khoáng sản; hàng hóa, dịch vụ chịu thuế TTĐB (trừ ngoại lệ); công ty con, công ty có quan hệ liên kết với bên không đủ điều kiện.
BẪY: E có doanh thu giảm mạnh vẫn chịu 20% nhưng lại được giảm 30%.""","Điều 11, khoản 9 Điều 23 NĐ 320/2025/NĐ-CP (VBHN 74/2026); Điều 3 NĐ 398/2026/NĐ-CP")

eq(12+360+40+100+20+100+150+80,862); eq(2862*.17,486.54)
E("tndn","Bẫy cặp đôi: khoản nào được trừ, khoản nào không",40,"""
Công ty TNHH một thành viên F do ông Phú (cá nhân) làm chủ sở hữu kiêm giám đốc. Tổng doanh thu năm 2025 là 40.000, năm 2026 là 45.000. Lợi nhuận kế toán trước thuế năm 2026 là 2.000, sau khi đã trừ các khoản sau (đều có hóa đơn, chứng từ, thanh toán đúng quy định):
1. Phạt giao hàng chậm theo hợp đồng 30; tiền chậm nộp thuế 12.
2. Lương ông Phú 360; lương trưởng phòng kinh doanh 240 theo hợp đồng lao động.
3. Lãi vay một cá nhân: gốc 1.000 cả năm, lãi suất 24%/năm. Vốn điều lệ đã góp đủ.
4. Khấu hao ô tô 5 chỗ dùng cho quản lý: nguyên giá 2.400, khấu hao năm 300.
5. Ủng hộ hội đồng hương 20; tài trợ trường học 50 đủ hồ sơ.
6. Phúc lợi (hiếu hỉ, nghỉ mát) 500; quỹ lương thực hiện năm 4.800.
7. Thưởng Tết 150 không ghi trong hợp đồng, thỏa ước, quy chế.
8. Mua thẻ hội viên sân golf tiếp khách 80.
Công ty không có quan hệ liên kết.""",
["Xét từng khoản, nêu phần được trừ và phần không được trừ.","Tính tổng chi phí không được trừ và thu nhập tính thuế.","Tính thuế TNDN phải nộp. Công ty có được giảm 30% không?"],
[(0,"Phạt hợp đồng 30 được trừ; chậm nộp thuế 12 không",.4,12),(0,"Lương chủ công ty TNHH MTV là cá nhân 360 không được trừ; trưởng phòng được trừ",.5,360),(0,"Lãi vay trần 20%: được trừ 200, loại 40",.5,200,40),(0,"Ô tô: 300 × 1.600 / 2.400 = 200; loại 100",.5,1600,100),(0,"Hội đồng hương 20 không; trường học 50 được",.3,20,50),(0,"Phúc lợi tối đa 4.800 / 12 = 400; loại 100",.4,400),(0,"Thưởng không có quy chế 150; thẻ golf 80: loại",.4,150,80),(1,"Tổng loại 862; thu nhập tính thuế 2.862",.5,862,2862),(2,"2.862 × 17% = 486,54",.4,486.54),(2,"Không giảm 30% vì doanh thu 2026 trên 10 tỷ",.2,"10 tỷ")],
"""a) 1. Phạt vi phạm hợp đồng: được trừ (bù trừ trong thu nhập khác). Tiền chậm nộp thuế: loại 12.
2. Lương của cá nhân là chủ sở hữu công ty TNHH một thành viên: loại 360, dù có trực tiếp điều hành. Lương trưởng phòng: được trừ.
3. Lãi vay cá nhân được trừ theo trần 20%/năm: 200; loại 240 − 200 = 40.
4. Ô tô đến 9 chỗ: khấu hao phần nguyên giá đến 1.600: 300 × 1.600 / 2.400 = 200; loại 100.
5. Ủng hộ hội đồng hương: loại 20. Tài trợ giáo dục đủ hồ sơ: được trừ 50.
6. Phúc lợi tối đa một tháng lương bình quân: 4.800 / 12 = 400; loại 100.
7. Thưởng không được quy định trong hồ sơ nào: loại 150.
8. Thẻ hội viên golf: loại 80, kể cả khi dùng để tiếp khách.
b) Tổng loại = 12 + 360 + 40 + 100 + 20 + 100 + 150 + 80 = 862.
Thu nhập tính thuế = 2.000 + 862 = 2.862.
c) Doanh thu 2025 là 40 tỷ: thuế suất 17%. Thuế = 2.862 × 17% = 486,54. Doanh thu 2026 là 45 tỷ, vượt 10 tỷ nên không được giảm 30%.""","Điều 9, 10, 11 NĐ 320/2025/NĐ-CP (VBHN 74/2026); NĐ 398/2026/NĐ-CP; khoản 1 Điều 468 Bộ luật Dân sự 2015")
