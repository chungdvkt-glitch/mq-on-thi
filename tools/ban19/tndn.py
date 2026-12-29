ND="NĐ 320/2025/NĐ-CP (VBHN 19/VBHN-BTC)"; L67="Luật Thuế TNDN 67/2025/QH15 (VBHN 113)"; N441="NĐ 441/2026/NĐ-CP"

eq(36000/150000,.24); eq(18600*36000/186000,3600); eq((20000-3600)*.2,3280); eq(3600*.2*.5,360)
E("Đầu tư mở rộng khi dự án cũ đã hết ưu đãi",45,"""
Công ty A sản xuất vật liệu composit (ngành, nghề ưu đãi; dự án mới cùng ngành được miễn thuế 4 năm, giảm 50% trong 9 năm), nhà máy không thuộc địa bàn ưu đãi. Dự án ban đầu đã hết toàn bộ ưu đãi từ năm 2024. Tổng doanh thu mỗi năm trên 50 tỷ đồng.
Tháng 02/2026 Công ty được phép đầu tư mở rộng, đăng ký vốn 36.000. Nguyên giá tài sản cố định trước khi mở rộng là 150.000; công suất thiết kế tăng từ 10.000 lên 11.500 tấn/năm. Năm 2026 mới giải ngân được một phần, năm 2027 hoàn thành giải ngân đủ 36.000 và có thu nhập ngay trong năm.
Năm 2028: tổng thu nhập chịu thuế 20.000, trong đó lãi tiền gửi ngân hàng 1.400. Công ty không hạch toán riêng được thu nhập tăng thêm. Tổng nguyên giá tài sản cố định đang dùng cho sản xuất, kinh doanh cuối năm là 186.000. Không có lỗ, không trích Quỹ.""",
["Dự án mở rộng có đủ tiêu chí hưởng ưu đãi không? Xét cả ba tiêu chí.","Xác định thời gian miễn, giảm thuế của phần mở rộng. Năm 2026 có được ưu đãi không?","Tính thuế TNDN phải nộp năm 2028.","Giả sử số liệu năm 2031 giống năm 2028, tính thuế TNDN năm 2031. Phần mở rộng có được thuế suất 10% không?","Công ty phải thông báo số vốn đăng ký cho cơ quan thuế khi nào?"],
[(0,"Nguyên giá tăng 36 tỷ, chưa đạt 40 tỷ (theo ngành, nghề)",.4,"40 tỷ|40.000"),(0,"Tỷ trọng tăng 36.000 / 150.000 = 24%, đạt mức 20%",.5,24),(0,"Công suất tăng 15%, không đạt; chỉ cần một tiêu chí nên đủ điều kiện",.4,15,"một trong|1 trong|một tiêu chí|1 tiêu chí"),
 (1,"Miễn 2027–2030, giảm 50% 2031–2039",.6,2030,2039),(1,"Năm 2026 chưa hoàn thành giải ngân nên không được ưu đãi",.3,"giải ngân"),
 (2,"Loại lãi tiền gửi: 20.000 − 1.400 = 18.600",.4,18600),(2,"Thu nhập mở rộng 18.600 × 36.000 / 186.000 = 3.600, được miễn",.6,3600),(2,"Thuế (20.000 − 3.600) × 20% = 3.280",.5,3280),
 (3,"Không được ưu đãi thuế suất: 3.600 × 20% × 50% = 360",.5,360),(3,"Tổng 3.280 + 360 = 3.640",.3,3640),(4,"Chậm nhất khi nộp tờ khai quyết toán của năm thực hiện dự án mở rộng",.3,"quyết toán")],
"""a) Dự án cũ đã hết ưu đãi nên phần mở rộng phải đạt MỘT trong ba tiêu chí:
– Nguyên giá tăng thêm từ 40 tỷ đồng (theo ngành, nghề) hoặc 20 tỷ đồng (theo địa bàn): chỉ có 36 tỷ và không thuộc địa bàn ưu đãi, không đạt.
– Tỷ trọng nguyên giá tăng thêm từ 20%: 36.000 / 150.000 = 24%, đạt.
– Công suất tăng thêm từ 20%: 1.500 / 10.000 = 15%, không đạt.
Đạt một tiêu chí nên đủ điều kiện.
b) Thời gian tính từ năm hoàn thành số vốn đã đăng ký và có thu nhập: 2027. Miễn 4 năm: 2027–2030. Giảm 50% trong 9 năm: 2031–2039. Năm 2026 chưa hoàn thành giải ngân nên không được ưu đãi.
c) Không hạch toán riêng được thì phân bổ theo nguyên giá, sau khi loại thu nhập khác không được ưu đãi:
20.000 − 1.400 = 18.600.
Thu nhập tăng thêm = 18.600 × 36.000 / 186.000 = 3.600, được miễn.
Thuế = (20.000 − 3.600) × 20% = 3.280.
d) Mở rộng khi dự án cũ đã hết ưu đãi chỉ được miễn, giảm thuế, KHÔNG được ưu đãi thuế suất, nên dùng 20%.
Phần mở rộng: 3.600 × 20% × 50% = 360. Phần còn lại 3.280. Tổng = 3.640.
e) Gửi văn bản cho cơ quan thuế chậm nhất cùng thời điểm nộp tờ khai quyết toán thuế TNDN của năm thực hiện dự án mở rộng; đổi số vốn thì thông báo lại.""",
f"Khoản 5, 6 Điều 20 {ND}; Điều 14 {L67}; Điều 8 TT 20/2026/TT-BTC")

eq(11000*.1*.5+2000*.2,950); eq(11000*.1+400,1500); eq(11000*.2+400,2600)
E("Đầu tư mở rộng khi dự án cũ còn ưu đãi; mua lại nhà máy đang hoạt động",35,"""
Công ty B có dự án sản xuất được ưu đãi (đề cho): thuế suất 10% trong 15 năm, miễn 4 năm, giảm 50% trong 9 năm tiếp theo. Dự án có doanh thu và thu nhập chịu thuế lần đầu năm 2020. Tổng doanh thu mỗi năm trên 50 tỷ đồng.
Tháng 01/2026 Công ty được phép đầu tư mở rộng dự án này, nguyên giá tài sản cố định tăng 8 tỷ đồng (tăng 6%). Nhờ mở rộng, thu nhập tính thuế của dự án tăng từ 8.000 lên 11.000/năm, Công ty không hạch toán riêng phần tăng thêm.
Cũng năm 2026 Công ty mua lại một nhà máy đang hoạt động của doanh nghiệp khác. Nhà máy này cùng ngành nghề, chưa từng được hưởng ưu đãi và không đủ điều kiện hưởng ưu đãi; thu nhập tính thuế 2.000/năm, hạch toán riêng.""",
["Phần thu nhập tăng thêm 3.000 có được ưu đãi không? Có phải xét tiêu chí 40 tỷ, 20% và hạch toán riêng không?","Nhà máy mua lại có được ưu đãi theo diện đầu tư mở rộng hoặc dự án đầu tư mới không?","Xác định các mốc ưu đãi của dự án và tính tổng thuế TNDN các năm 2026, 2033, 2035 (thu nhập không đổi)."],
[(0,"Dự án còn ưu đãi: phần tăng thêm hưởng theo dự án đang hoạt động cho thời gian còn lại",.6,"thời gian còn lại"),(0,"Không phải hạch toán riêng, không xét ba tiêu chí",.5,"không phải hạch toán riêng|không cần hạch toán riêng"),(1,"Không: mua lại dự án đang hoạt động không phải đầu tư mở rộng, cũng không phải dự án đầu tư mới; nộp 20%",.6,"mua lại",20),
 (2,"Thuế suất 10%: 2020–2034; miễn 2020–2023; giảm 2024–2032",.6,2034,2023,2032),(2,"Năm 2026: 11.000 × 10% × 50% + 2.000 × 20% = 950",.5,950),(2,"Năm 2033: 11.000 × 10% + 400 = 1.500",.4,1500),(2,"Năm 2035: 11.000 × 20% + 400 = 2.600",.4,2600)],
"""a) Dự án đang hoạt động còn trong thời gian ưu đãi thì thu nhập tăng thêm từ mở rộng được hưởng ưu đãi theo dự án đó cho thời gian còn lại, không phải hạch toán riêng. Ba tiêu chí (40 hoặc 20 tỷ đồng, 20% nguyên giá, 20% công suất) chỉ xét khi dự án cũ đã HẾT ưu đãi. Vì vậy cả 11.000 đều được ưu đãi.
b) Không. Ưu đãi đầu tư mở rộng không áp dụng cho mua lại doanh nghiệp hoặc dự án đang hoạt động; dự án có được do mua lại cũng không phải dự án đầu tư mới. Bên mua chỉ kế thừa ưu đãi còn lại nếu có, ở đây không có. Nộp 2.000 × 20% = 400/năm.
c) Thuế suất 10%: 2020–2034. Miễn thuế: 2020–2023. Giảm 50%: 2024–2032.
Năm 2026: 11.000 × 10% × 50% = 550; cộng 400 = 950.
Năm 2033 (hết giảm, còn 10%): 1.100 + 400 = 1.500.
Năm 2035 (hết ưu đãi): 2.200 + 400 = 2.600.""",
f"Điểm a, c khoản 5 Điều 20; khoản 7, điểm b khoản 8 Điều 23 {ND}")

eq(5000*.17*.5,425); eq(6000*.17*.5,510); eq(425+510-(60+510),365)
E("Dự án ưu đãi 17%: chọn năm bắt đầu khi năm đầu dưới 12 tháng",40,"""
Công ty C đang hoạt động, tổng doanh thu mỗi năm trên 50 tỷ đồng. Công ty thực hiện dự án đầu tư mới sản xuất máy phục vụ nông nghiệp, không thuộc địa bàn ưu đãi, hạch toán riêng. Dự án có doanh thu và thu nhập từ tháng 9/2026.
Thu nhập tính thuế của dự án: năm 2026 (4 tháng): 300; năm 2027: 4.000; năm 2028: 5.000; năm 2029: 6.000.""",
["Dự án được hưởng mức ưu đãi nào (thuế suất, miễn, giảm)?","Phương án 1: hưởng ưu đãi ngay từ năm 2026. Nêu các mốc và tính thuế từng năm 2026–2029.","Phương án 2: đăng ký hưởng từ năm 2027. Nêu các mốc và tính thuế từng năm 2026–2029.","Phương án nào có lợi hơn trong 4 năm này, chênh lệch bao nhiêu? Đến năm 2032 còn khác nhau gì?"],
[(0,"17% trong 10 năm, miễn 2 năm, giảm 50% trong 4 năm tiếp theo",.6,17,10),(1,"Mốc: 17% 2026–2035; miễn 2026–2027; giảm 2028–2031",.5,2035,2031),(1,"2026: 0; 2027: 0; 2028: 5.000 × 17% × 50% = 425; 2029: 510",.6,425,510),(1,"Tổng 935",.2,935),
 (2,"Mốc: 17% 2027–2036; miễn 2027–2028; giảm 2029–2032",.5,2036,2028,2032),(2,"2026 phải nộp 300 × 20% = 60",.5,60),(2,"2027, 2028: 0; 2029: 510; tổng 570",.4,510,570),(3,"Phương án 2 lợi hơn 365",.4,365),(3,"Năm 2032: phương án 2 còn giảm 50%, phương án 1 nộp đủ 17%",.3,2032)],
"""a) Sản xuất máy móc phục vụ nông nghiệp thuộc nhóm thuế suất 17% trong 10 năm; miễn thuế 2 năm, giảm 50% số thuế phải nộp trong 4 năm tiếp theo.
b) Phương án 1: thuế suất 17% 2026–2035; miễn 2026–2027; giảm 50% 2028–2031.
2026: 0. 2027: 0. 2028: 5.000 × 17% × 50% = 425. 2029: 6.000 × 17% × 50% = 510. Tổng 935.
Bốn tháng năm 2026 vẫn tính trọn một năm miễn thuế.
c) Năm đầu có thời gian được ưu đãi dưới 12 tháng nên được đăng ký với cơ quan thuế để hưởng từ kỳ sau. Khi đó phải nộp thuế của năm đầu theo mức không ưu đãi: 300 × 20% = 60.
Thuế suất 17% 2027–2036; miễn 2027–2028; giảm 50% 2029–2032.
2026: 60. 2027: 0. 2028: 0. 2029: 510. Tổng 570.
d) Phương án 2 có lợi hơn 935 − 570 = 365 trong 4 năm. Năm 2032 phương án 2 vẫn được giảm 50%, phương án 1 đã hết giảm, nộp đủ 17%.""",
f"Điểm m khoản 2 Điều 18; khoản 4, 7 Điều 19; khoản 2, 4 Điều 20; khoản 6 Điều 23 {ND}")

eq(10000*.17*.5,850); eq(10000*.1*.5,500)
E("Chuyển sang mức ưu đãi có lợi hơn; một năm không đủ điều kiện",45,"""
Công ty D có dự án đầu tư mới tại địa bàn có điều kiện kinh tế - xã hội khó khăn, đang hưởng ưu đãi: thuế suất 17% trong 10 năm, miễn 2 năm, giảm 50% trong 4 năm tiếp theo; năm đầu tiên có doanh thu và thu nhập chịu thuế là 2023. Tổng doanh thu mỗi năm trên 50 tỷ đồng.
Tháng 8/2026 Công ty được cấp lần đầu văn bản xác nhận doanh nghiệp công nghệ cao nhóm 2 (mức ưu đãi: 10% trong 15 năm, miễn 4 năm, giảm 50% trong 9 năm tiếp theo) và chọn chuyển sang mức này từ kỳ tính thuế 2026. Toàn bộ thu nhập đều từ hoạt động công nghệ cao, mỗi năm 10.000.""",
["Xác định thời gian ưu đãi còn lại sau khi chuyển (thuế suất, miễn, giảm).","Tính thuế TNDN các năm 2026, 2028, 2036, 2038 sau khi chuyển.","Nếu không chuyển thì thuế năm 2026, 2028, 2036 là bao nhiêu?","Năm 2030 Công ty không đáp ứng một điều kiện ưu đãi. Thuế năm 2030 là bao nhiêu? Thời gian giảm thuế có được kéo thêm một năm không? Sau này Công ty có được chọn lại tiêu chí ưu đãi khác không?"],
[(0,"Đã hưởng: thuế suất 3 năm, miễn 2 năm (2023–2024), giảm 1 năm (2025)",.5,"3 năm|03 năm","2 năm|02 năm"),(0,"Thuế suất 10% còn 12 năm: 2026–2037",.4,12,2037),(0,"Miễn còn 2 năm: 2026–2027; giảm còn 8 năm: 2028–2035",.5,2027,2035),
 (1,"2026: 0; 2028: 10.000 × 10% × 50% = 500",.4,500),(1,"2036: 1.000; 2038: 2.000",.4,1000,2000),(2,"2026 và 2028: 10.000 × 17% × 50% = 850; 2036: 2.000",.5,850,2000),
 (3,"Năm 2030 nộp 20%: 2.000",.4,2000),(3,"Năm đó vẫn tính vào thời gian ưu đãi, không kéo thêm; giảm vẫn hết 2035",.4,"vẫn tính|không được kéo|không kéo"),(3,"Đã chọn thì không được chuyển sang tiêu chí khác",.3,"không được chuyển|không được chọn lại")],
"""a) Đang hưởng ưu đãi mà chuyển sang tiêu chí có lợi hơn thì trừ số năm đã hưởng của từng loại ưu đãi. Đã hưởng: thuế suất 3 năm (2023–2025), miễn 2 năm (2023–2024), giảm 1 năm (2025).
Thuế suất 10%: 15 − 3 = 12 năm: 2026–2037.
Miễn: 4 − 2 = 2 năm: 2026–2027. Giảm 50%: 9 − 1 = 8 năm: 2028–2035.
b) 2026: miễn, 0. 2028: 10.000 × 10% × 50% = 500. 2036: hết giảm: 10.000 × 10% = 1.000. 2038: hết ưu đãi: 10.000 × 20% = 2.000.
c) Mức cũ: 17% 2023–2032; miễn 2023–2024; giảm 2025–2028.
2026 và 2028: 10.000 × 17% × 50% = 850. 2036: 2.000.
d) Kỳ không đủ điều kiện phải nộp theo thuế suất 20%: 2.000. Năm đó vẫn tính vào thời gian ưu đãi nên không được kéo thêm, thời gian giảm vẫn hết vào 2035. Sau khi đã lựa chọn, Công ty áp dụng mức đó cho toàn bộ thời gian còn lại, không được chuyển sang tiêu chí khác.""",
f"Khoản 2, khoản 10 Điều 23; Điều 19, 20 {ND}; Điều 2, 3, 4 {N441}")

eq(5000+1500+700+400+100+300,8000); eq((1200+900+150+600)*.2,570)
E("Phân loại thu nhập được miễn thuế và bẫy loại trừ",45,"""
Công ty E (không phải hợp tác xã) có tổng doanh thu mỗi năm trên 50 tỷ đồng, nhà máy ở địa bàn có điều kiện kinh tế - xã hội đặc biệt khó khăn. Thu nhập năm 2026, đều hạch toán riêng, đủ hồ sơ:
1. Chế biến trái cây sấy: 5.000; nguyên liệu nông sản chiếm 45% giá thành.
2. Sản xuất rượu vang từ trái cây: 1.200; nguyên liệu nông sản chiếm 50% giá thành.
3. Thực hiện hợp đồng nghiên cứu khoa học: 900; hợp đồng có thu nhập lần đầu năm 2023.
4. Bán sản phẩm làm ra từ công nghệ mới lần đầu áp dụng ở Việt Nam, có xác nhận: 1.500; có thu nhập lần đầu năm 2025.
5. Cổ tức từ công ty cổ phần trong nước đang được hưởng ưu đãi thuế: 700.
6. Chuyển nhượng tín chỉ các-bon do chính Công ty được cấp, chuyển nhượng lần đầu: 400; bán lại tín chỉ các-bon mua của đơn vị khác: lãi 150.
7. Lãi trái phiếu xanh: 100.
8. Tài trợ cho nghiên cứu khoa học nhận từ công ty mẹ (có quan hệ liên kết): 600.
9. Dịch vụ tưới, tiêu nước phục vụ sản xuất nông nghiệp: 300.""",
["Xét từng khoản 1 đến 9: miễn thuế hay chịu thuế, vì sao?","Tính tổng thu nhập được miễn, tổng thu nhập chịu thuế và thuế TNDN phải nộp.","Nếu nguyên liệu nông sản của trái cây sấy chỉ chiếm 25% giá thành thì khoản 1 có được miễn không?"],
[(0,"Khoản 1 miễn: nông sản từ 30% giá thành, không chịu TTĐB, địa bàn đặc biệt khó khăn",.5,30),(0,"Khoản 2 chịu thuế 20%: rượu chịu thuế TTĐB",.5,"tiêu thụ đặc biệt|TTĐB"),(0,"Khoản 3 chịu thuế: hết 3 năm (2023–2025)",.5,2025),(0,"Khoản 4 miễn: năm thứ 2 trong 3 năm",.3,2027),(0,"Khoản 5 miễn dù bên chia đang hưởng ưu đãi",.3,"cổ tức|khoản 5|5."),
 (0,"Khoản 6: miễn 400; 150 mua đi bán lại chịu thuế",.4,400,150),(0,"Khoản 7, 9 miễn",.3,100,300),(0,"Khoản 8 chịu thuế: bên tài trợ có quan hệ liên kết",.4,"liên kết"),(1,"Miễn 8.000; chịu thuế 2.850",.5,8000,2850),(1,"Thuế 2.850 × 20% = 570",.4,570),(2,"Không được miễn vì dưới 30%",.3,30)],
"""a) 1. Miễn: doanh nghiệp chế biến nông sản ở địa bàn đặc biệt khó khăn, nông sản chiếm từ 30% giá thành, sản phẩm không chịu thuế TTĐB.
2. Chịu thuế: rượu chịu thuế tiêu thụ đặc biệt nên không được miễn và cũng không được thuế suất ưu đãi.
3. Chịu thuế: chỉ miễn trong thời gian thực hiện hợp đồng, tối đa 3 năm kể từ khi có thu nhập (2023, 2024, 2025).
4. Miễn 3 năm từ khi có thu nhập: 2025–2027.
5. Miễn: thu nhập được chia sau khi bên nhận góp vốn đã nộp thuế, kể cả khi bên đó được ưu đãi thuế.
6. Miễn 400 (doanh nghiệp được cấp tín chỉ, chuyển nhượng lần đầu); 150 mua đi bán lại phải chịu thuế.
7. Miễn lãi trái phiếu xanh.
8. Chịu thuế: tài trợ cho nghiên cứu khoa học chỉ được miễn khi bên tài trợ KHÔNG có quan hệ liên kết.
9. Miễn: dịch vụ kỹ thuật trực tiếp phục vụ nông nghiệp.
b) Miễn: 5.000 + 1.500 + 700 + 400 + 100 + 300 = 8.000.
Chịu thuế: 1.200 + 900 + 150 + 600 = 2.850.
Thuế = 2.850 × 20% = 570.
c) Không được miễn, vì tỷ lệ nông sản dưới 30% giá thành.""",
f"Khoản 1, 3, 4, 7, 8, 10 Điều 4; khoản 9 Điều 23 {ND}; Điều 4 {L67}")

eq(20/60*100,33.3333333); eq(22/80*100,27.5); eq(3200*.2,640); eq(1600*150/400,600)
E("Miễn thuế: doanh nghiệp dùng lao động khuyết tật, cơ sở dạy nghề",35,"""
Số liệu năm 2026 của bốn đơn vị độc lập, tổng doanh thu mỗi năm trên 50 tỷ đồng, đều có đủ xác nhận theo quy định và không thuộc diện ưu đãi khác:
– Công ty F1 (sản xuất): lao động bình quân 60 người, có 15 người khuyết tật và 5 người sau cai nghiện ma túy. Thu nhập từ sản xuất 3.000; thu nhập khác (thanh lý máy, lãi tiền gửi) 200.
– Công ty F2 (sản xuất): lao động bình quân 80 người, có 22 người khuyết tật. Thu nhập từ sản xuất 3.000; thu nhập khác 200.
– Công ty F3 (kinh doanh bất động sản): lao động bình quân 50 người, có 20 người khuyết tật. Thu nhập từ kinh doanh bất động sản 2.500.
– Trung tâm F4 (cơ sở đào tạo nghề được thành lập đúng quy định): 400 học viên, trong đó 150 người là dân tộc thiểu số, người khuyết tật. Thu nhập từ đào tạo nghề 1.600.""",
["Nêu điều kiện miễn thuế của doanh nghiệp sử dụng lao động là người khuyết tật, sau cai nghiện, nhiễm HIV/AIDS.","Tính thuế TNDN của F1, F2, F3.","Tính thu nhập được miễn và thuế TNDN của F4."],
[(0,"Từ 30% lao động bình quân trong năm và từ 20 lao động bình quân trở lên",.6,30,20),(0,"Không áp dụng cho tài chính, kinh doanh bất động sản; không gồm thu nhập khác",.5,"bất động sản","thu nhập khác"),
 (1,"F1: 20/60 = 33,3%, miễn 3.000; thu nhập khác 200 × 20% = 40",.7,33.3,40),(1,"F2: 22/80 = 27,5%, không đủ; 3.200 × 20% = 640",.6,27.5,640),(1,"F3: 40% nhưng kinh doanh bất động sản; 2.500 × 20% = 500",.5,500),(2,"Miễn 1.600 × 150/400 = 600",.5,600),(2,"Thuế 1.000 × 20% = 200",.4,200)],
"""a) Lao động khuyết tật, sau cai nghiện, nhiễm HIV/AIDS chiếm từ 30% số lao động bình quân trong năm trở lên; doanh nghiệp có số lao động bình quân từ 20 người trở lên; không hoạt động trong lĩnh vực tài chính, kinh doanh bất động sản; có xác nhận của cơ quan có thẩm quyền. Chỉ miễn thu nhập từ sản xuất, kinh doanh, không miễn thu nhập khác.
b) F1: (15 + 5) / 60 = 33,3%, đủ điều kiện. Miễn 3.000. Thu nhập khác 200 × 20% = 40.
F2: 22 / 80 = 27,5%, dưới 30%, không được miễn: 3.200 × 20% = 640.
F3: 20 / 50 = 40% nhưng kinh doanh bất động sản bị loại trừ: 2.500 × 20% = 500.
c) Cơ sở dạy nghề cho cả đối tượng khác thì phần miễn tính theo tỷ lệ học viên thuộc diện: 1.600 × 150 / 400 = 600.
Thuế = (1.600 − 600) × 20% = 200.""",
f"Khoản 5, 6 Điều 4 {ND}; Điều 4 {L67}")

eq(120+180+40+30,370); eq(6000*.2-470,730)
E("Giảm thuế theo số chi thêm cho lao động nữ, lao động dân tộc thiểu số",40,"""
Công ty G may công nghiệp, tổng doanh thu mỗi năm trên 50 tỷ đồng, có 400 lao động thường xuyên, trong đó 140 lao động nữ và một số lao động dân tộc thiểu số. Thu nhập tính thuế năm 2026 đã xác định đúng là 6.000 (đã trừ các khoản chi hợp lệ dưới đây), không có ưu đãi khác.
Các khoản chi trong năm, có hóa đơn, chứng từ, chuyển khoản trừ khi ghi khác:
1. Đào tạo lại nghề cho lao động nữ: 120.
2. Lương, phụ cấp giáo viên nhà trẻ do Công ty tổ chức: 180.
3. Khám sức khỏe thêm cho lao động nữ: 60, trong đó một hóa đơn 20 trả bằng tiền mặt.
4. Bồi dưỡng lao động nữ sau sinh theo đúng mức quy định: 30.
5. Quà ngày 8/3: 50; đồng phục cho lao động nữ: 90.
6. Đào tạo nghề cho lao động dân tộc thiểu số: 40; hỗ trợ nhà ở cho họ (Nhà nước chưa hỗ trợ): 60.""",
["Công ty có thuộc diện giảm thuế do sử dụng nhiều lao động nữ không?","Khoản nào được tính giảm thuế, khoản nào không? Tính thuế TNDN phải nộp.","Xét điều kiện về lao động nữ của: (i) công ty thương mại 100 lao động, 80 nữ; (ii) công ty xây dựng 200 lao động, 90 nữ; (iii) công ty vận tải 18 lao động, 10 nữ."],
[(0,"Trên 100 lao động nữ và 140/400 = 35%, trên 30%: thuộc diện",.6,35,30),(1,"Lao động nữ: 120 + 180 + 40 + 30 = 370",.7,370),(1,"Loại 20 trả tiền mặt",.3,"tiền mặt"),(1,"Quà 8/3 và đồng phục không thuộc danh mục",.4,"không thuộc|không có trong|không được giảm"),(1,"Dân tộc thiểu số: 40 + 60 = 100; tổng giảm 470",.4,100,470),(1,"Phải nộp 6.000 × 20% − 470 = 730",.5,1200,730),
 (2,"(i) Không: thương mại không thuộc sản xuất, xây dựng, vận tải",.3,"thương mại"),(2,"(ii) Không: 90 nữ (10–100) phải trên 50%, chỉ có 45%",.4,45,50),(2,"(iii) Có: 10 nữ, 55,6%",.4,55.6)],
"""a) Công ty sản xuất, có trên 100 lao động nữ và 140/400 = 35%, lớn hơn 30%: thuộc diện giảm thuế bằng số chi thêm cho lao động nữ.
b) Được tính giảm: đào tạo lại nghề 120; lương, phụ cấp giáo viên nhà trẻ 180; khám sức khỏe thêm 60 − 20 = 40 (loại hóa đơn 20 trả tiền mặt vì không đủ điều kiện thanh toán); bồi dưỡng sau sinh 30. Cộng 370.
Không được: quà 8/3 và đồng phục, vì không thuộc danh mục chi thêm.
Lao động dân tộc thiểu số: 40 + 60 = 100.
Tổng giảm = 470. Đây là giảm trực tiếp vào SỐ THUẾ, không phải giảm thu nhập.
Thuế = 6.000 × 20% − 470 = 1.200 − 470 = 730.
c) (i) Không: thương mại không thuộc lĩnh vực sản xuất, xây dựng, vận tải.
(ii) Không: từ 10 đến 100 lao động nữ thì phải chiếm trên 50%; 90/200 = 45%.
(iii) Có: 10 lao động nữ, 10/18 = 55,6%, trên 50%.""",
f"Khoản 1, 2 Điều 21; khoản 1 Điều 9 {ND}; Điều 15 {L67}")

eq(5300*.1*.5,265); eq((2000-1000-600)*.2,80); eq(265+80+120,465); eq(4300*.05+1400*.2+120,615)
E("Thu nhập nào được ưu đãi; chọn cách bù trừ lỗ",45,"""
Công ty H có tổng doanh thu mỗi năm trên 50 tỷ đồng. Năm 2026 dự án sản xuất đang được thuế suất 10% và giảm 50% số thuế phải nộp. Kết quả năm 2026, hạch toán riêng (số âm là lỗ):
1. Bán sản phẩm của dự án ưu đãi: 5.000.
2. Bán phế liệu phát sinh từ sản xuất sản phẩm của dự án ưu đãi: 300.
3. Hoạt động dịch vụ không ưu đãi: 2.000.
4. Hoạt động thương mại không ưu đãi: −1.000.
5. Chuyển nhượng bất động sản: −600.
6. Lãi tiền gửi ngân hàng: 200.
7. Chuyển nhượng vốn góp: 400.
Công ty không có lỗ năm trước chuyển sang.""",
["Khoản nào được hưởng ưu đãi, khoản nào không? Giải thích khoản 2, 6, 7.","Nêu nguyên tắc bù trừ lỗ của hoạt động thương mại và của chuyển nhượng bất động sản.","Tính thuế TNDN theo cách bù trừ có lợi nhất.","Nếu Công ty bù lỗ thương mại vào thu nhập ưu đãi thì thuế là bao nhiêu, thiệt bao nhiêu?"],
[(0,"Ưu đãi: 5.000 + 300 = 5.300 (phế liệu của dự án ưu đãi)",.5,5300),(0,"Lãi tiền gửi, chuyển nhượng vốn không được ưu đãi: 600 × 20%",.5,600,20),(1,"Lỗ thương mại: được chọn bù vào hoạt động có thu nhập",.4,"lựa chọn|tự chọn|được chọn"),(1,"Lỗ bất động sản không được bù vào thu nhập đang hưởng ưu đãi",.4,"không được bù|không bù"),
 (2,"Dịch vụ còn 2.000 − 1.000 − 600 = 400, thuế 80",.5,400,80),(2,"Ưu đãi 5.300 × 10% × 50% = 265",.5,265),(2,"Thu nhập khác 120; tổng 465",.4,120,465),(3,"4.300 × 5% + 1.400 × 20% + 120 = 615",.5,615),(3,"Thiệt 150",.3,150)],
"""a) Được ưu đãi: khoản 1 và khoản 2. Phế liệu tạo ra từ sản xuất sản phẩm đang được ưu đãi cũng được ưu đãi. Tổng 5.300.
Không được ưu đãi: khoản 6 (thu nhập khác không liên quan hoạt động ưu đãi) và khoản 7 (chuyển nhượng vốn luôn bị loại trừ). Tổng 600, thuế suất 20%.
b) Lỗ thương mại được bù vào thu nhập của hoạt động có lãi do Công ty TỰ CHỌN; phần còn lại nộp theo thuế suất của hoạt động còn thu nhập. Lỗ chuyển nhượng bất động sản KHÔNG được bù vào hoạt động đang hưởng ưu đãi, chỉ bù vào hoạt động không ưu đãi.
c) Bù cả hai khoản lỗ vào dịch vụ (thuế suất 20%): 2.000 − 1.000 − 600 = 400; thuế 80.
Dự án ưu đãi: 5.300 × 10% × 50% = 265.
Thu nhập khác: 600 × 20% = 120.
Tổng = 465.
d) Dự án ưu đãi: (5.300 − 1.000) × 5% = 215. Dịch vụ: (2.000 − 600) × 20% = 280. Thu nhập khác 120. Tổng = 615, thiệt 150, vì đã dùng lỗ để giảm phần chỉ chịu mức thực tế 5%.""",
f"Điểm r khoản 3 Điều 3; Điều 6; khoản 9 Điều 23 {ND}")

eq(2700/.9,3000); eq(10000*.1,1000); eq(600-300+400-360,340)
E("Thu nhập từ nhiều dự án ở nước ngoài: mức trừ tối đa, thuế được miễn giảm, lỗ",45,"""
Công ty I (doanh nghiệp Việt Nam) có thu nhập tính thuế trong nước năm 2026 là 10.000, toàn bộ đang hưởng thuế suất ưu đãi 10%, đã hết thời gian miễn, giảm. Công ty có bốn dự án ở bốn nước chưa ký Hiệp định tránh đánh thuế hai lần với Việt Nam, có đủ chứng từ, nghĩa vụ thuế ở nước ngoài đều phát sinh và đã nộp trong năm 2026:
– Dự án X: thu nhập trước thuế 4.000, đã nộp thuế thu nhập ở nước ngoài 1.000 (thuế suất 25%).
– Dự án Y: lợi nhuận nhận về sau thuế 2.700, thuế suất ở nước ngoài 10%.
– Dự án Z: thu nhập trước thuế 2.000, thuế suất ở nước ngoài 18%, đang được nước đó giảm 50% nên thực nộp 180.
– Dự án W: lỗ 1.500.
Số thuế được trừ xác định theo từng khoản thu nhập.""",
["Thuế suất nào áp dụng cho thu nhập từ nước ngoài? Công ty có được dùng mức ưu đãi 10% không?","Tính thuế còn phải nộp tại Việt Nam của từng dự án X, Y, Z.","Lỗ 1.500 của dự án W xử lý thế nào? Phần thuế dự án X nộp vượt có được trừ sang dự án Y không?","Tính tổng thuế TNDN phải nộp tại Việt Nam năm 2026."],
[(0,"Luôn 20%, không áp dụng thuế suất ưu đãi",.5,20,"không áp dụng|không được"),(1,"X: thuế Việt Nam 800; được trừ tối đa 800; nộp thêm 0",.6,800),(1,"Y: quy về trước thuế 2.700 / 90% = 3.000; thuế 600; trừ 300; nộp 300",.7,3000,600,300),(1,"Z: thuế 400; trừ 180 đã nộp và 180 được giảm = 360; nộp 40",.7,400,360,40),
 (2,"Lỗ nước ngoài không được trừ vào thu nhập trong nước",.4,"không được"),(2,"Phần vượt 200 của X không được trừ tiếp",.3,200),(3,"Trong nước 10.000 × 10% = 1.000",.3,1000),(3,"Tổng 1.000 + 0 + 300 + 40 = 1.340",.5,1340)],
"""a) Thu nhập từ nước ngoài luôn tính theo thuế suất 20%, không áp dụng mức ưu đãi Công ty đang hưởng trong nước.
b) Dự án X: thuế theo luật Việt Nam 4.000 × 20% = 800. Đã nộp 1.000 nhưng chỉ được trừ tối đa 800. Nộp thêm 0.
Dự án Y: thu nhập phải quy về trước thuế: 2.700 / (1 − 10%) = 3.000. Thuế đã nộp 300. Thuế Việt Nam 600. Nộp thêm 300.
Dự án Z: thuế Việt Nam 2.000 × 20% = 400. Số thuế được nước ngoài giảm cũng được trừ: 180 + 180 = 360. Nộp thêm 40.
c) Lỗ của dự án ở nước ngoài không được trừ vào thu nhập trong nước. Phần 200 nộp vượt của X (1.000 − 800) không được hoàn, không trừ sang khoản thu nhập khác.
d) Trong nước: 10.000 × 10% = 1.000. Nước ngoài: 0 + 300 + 40 = 340. Tổng = 1.340.""",
f"Điểm b khoản 2 Điều 12; điểm q khoản 3 Điều 3; điểm a khoản 9 Điều 23 {ND}; khoản 4 Điều 3 {L67}")

eq(8000*.2+1000,2600); eq(1000-750,250)
E("Thu nhập nước ngoài chưa nộp thuế khi quyết toán: kỳ kê khai, khai bổ sung",35,"""
Công ty K có thu nhập tính thuế trong nước năm 2026 là 8.000, thuế suất 20%. Dự án của Công ty tại nước M (chưa ký Hiệp định tránh đánh thuế hai lần) có thu nhập trước thuế 5.000, thuế thu nhập phải nộp tại nước M là 750, phát sinh trong năm 2026. Lợi nhuận được chuyển về Việt Nam tháng 5/2027.
Đến ngày 31/3/2027, khi nộp hồ sơ quyết toán thuế TNDN năm 2026, Công ty chưa nộp khoản 750 này. Ngày 15/6/2027 Công ty nộp đủ 750 tại nước M, có chứng từ.""",
["Thu nhập từ dự án ở nước M kê khai vào kỳ tính thuế 2026 hay 2027? Vì sao?","Tính thuế TNDN phải nộp khi quyết toán năm 2026 (chưa trừ số tạm nộp).","Sau ngày 15/6/2027 Công ty phải làm gì? Tính số thuế điều chỉnh và cách xử lý.","Nếu đối tác ở nước M trả thay toàn bộ 750 trước ngày quyết toán thì thuế nộp tại Việt Nam cho khoản này là bao nhiêu?","Nếu Công ty không kê khai thu nhập này thì sao?"],
[(0,"Kỳ 2026: kỳ phát sinh thuế phải nộp ở nước ngoài, không theo ngày chuyển tiền về",.6,2026,"phát sinh"),(1,"Nước ngoài 5.000 × 20% = 1.000, chưa được trừ",.5,1000),(1,"Tổng 1.600 + 1.000 = 2.600",.4,1600,2600),(2,"Khai bổ sung hồ sơ khai thuế năm 2026",.5,"khai bổ sung"),(2,"Được trừ 750; nộp thừa 750, được hoàn hoặc chuyển kỳ sau",.5,750,"hoàn"),(3,"Vẫn được trừ: 1.000 − 750 = 250",.5,250),(4,"Cơ quan thuế ấn định thu nhập chịu thuế",.3,"ấn định")],
"""a) Kê khai vào kỳ 2026, là kỳ phát sinh khoản thuế TNDN phải nộp ở nước ngoài, không phụ thuộc ngày tiền về Việt Nam.
b) Trong nước: 8.000 × 20% = 1.600. Nước ngoài: 5.000 × 20% = 1.000. Chưa nộp thuế ở nước ngoài nên chưa có số để trừ. Tổng = 2.600.
c) Sau khi nộp thuế ở nước ngoài, Công ty khai bổ sung hồ sơ khai thuế năm 2026. Số được trừ 750 (nhỏ hơn mức tối đa 1.000). Thuế của khoản này còn 250, tổng còn 1.850. Số đã nộp tại Việt Nam thừa 750, được hoàn hoặc chuyển sang kỳ sau theo pháp luật quản lý thuế.
d) Thuế do đối tác trả thay cũng được trừ: 1.000 − 750 = 250.
e) Cơ quan thuế ấn định thu nhập chịu thuế từ hoạt động ở nước ngoài theo pháp luật quản lý thuế.""",
f"Điểm b2, b3, b4, b5 khoản 2 Điều 12 {ND}; Điều 6 TT 20/2026/TT-BTC")

eq(160*.03*2,9.6); eq(20*.0003*1800,10.8); eq(20+10.8+160+9.6,200.4); eq(360/3/2,60); eq((4000+360-60)*.2,860)
E("Quỹ KH&CN: tiền lãi khi thu hồi; chuyển tài sản của Quỹ sang kinh doanh",45,"""
Công ty L (tổng doanh thu mỗi năm trên 50 tỷ đồng, không ưu đãi) trích Quỹ phát triển khoa học và công nghệ năm 2021 là 2.000, thuế suất thuế TNDN năm 2021 là 20%. Hết thời hạn 5 năm: đã dùng đúng mục đích 1.100, dùng sai mục đích 100, chưa dùng 800.
Đề cho: lãi suất trái phiếu kho bạc kỳ hạn 5 năm phát hành gần thời điểm thu hồi nhất là 3%/năm; mức tính tiền chậm nộp 0,03%/ngày; từ khi trích Quỹ đến khi thu hồi là 1.800 ngày.
Trong phần dùng đúng mục đích có một thiết bị nghiên cứu nguyên giá 600, đã hao mòn 240. Từ ngày 01/7/2026 Công ty chuyển thiết bị này sang sản xuất, thời gian sử dụng còn lại 3 năm, khấu hao đều.
Thu nhập tính thuế năm 2026 trước khi xử lý việc chuyển thiết bị là 4.000.""",
["Tính tỷ lệ sử dụng Quỹ. Công ty có phải nộp lại thuế không?","Tính thuế và tiền lãi phải nộp của phần chưa dùng 800.","Tính thuế và tiền lãi phải nộp của phần dùng sai mục đích 100.","Xử lý thiết bị chuyển sang sản xuất và tính thuế TNDN năm 2026 (chưa gồm số thu hồi)."],
[(0,"1.100 / 2.000 = 55%, dưới 70%: phải nộp lại",.5,55,70),(1,"Thuế 800 × 20% = 160",.4,160),(1,"Lãi 160 × 3% × 2 năm = 9,6",.6,9.6),(2,"Thuế 100 × 20% = 20",.3,20),(2,"Lãi theo mức chậm nộp từ khi trích đến khi thu hồi: 20 × 0,03% × 1.800 = 10,8",.6,10.8),
 (3,"Giá trị còn lại 360 tính vào thu nhập khác",.5,360),(3,"Khấu hao 6 tháng: 360 / 3 / 2 = 60, được trừ",.5,60),(3,"(4.000 + 360 − 60) × 20% = 860",.5,4300,860)],
"""a) Tỷ lệ dùng đúng mục đích 1.100 / 2.000 = 55%, dưới 70% nên phải nộp lại thuế và tiền lãi. Thuế suất dùng để thu hồi là thuế suất của thời gian trích Quỹ: 20%.
b) Phần chưa dùng: thuế 800 × 20% = 160. Lãi theo lãi suất trái phiếu kho bạc kỳ hạn 5 năm, thời gian tính lãi CỐ ĐỊNH 2 năm: 160 × 3% × 2 = 9,6.
c) Phần dùng sai mục đích: thuế 100 × 20% = 20. Lãi theo mức tính tiền chậm nộp, từ khi trích đến khi thu hồi: 20 × 0,03% × 1.800 = 10,8.
Tổng thu hồi: 160 + 9,6 + 20 + 10,8 = 200,4.
d) Tài sản hình thành từ Quỹ chưa hết hao mòn chuyển sang sản xuất, kinh doanh: giá trị còn lại 600 − 240 = 360 tính vào thu nhập khác, đồng thời được trích khấu hao vào chi phí được trừ.
Khấu hao 6 tháng năm 2026: 360 / 3 × 6/12 = 60.
Thuế = (4.000 + 360 − 60) × 20% = 4.300 × 20% = 860.""",
f"Điều 17 {L67}; Điều 22 {ND}; Điều 9 TT 20/2026/TT-BTC")

eq(120*.5+100+40,200); eq(1200/4000*100,30); eq(2800*.1,280)
E("Chuyển giao công nghệ và cơ sở xã hội hóa để lại thu nhập",40,"""
Hai đơn vị có tổng doanh thu mỗi năm trên 50 tỷ đồng, số liệu năm 2026:
– Công ty M chuyển giao công nghệ, hạch toán riêng từng hợp đồng:
  HĐ1. Công nghệ thuộc danh mục khuyến khích chuyển giao, cho doanh nghiệp ở địa bàn đặc biệt khó khăn: thu 900, chi phí 300.
  HĐ2. Công nghệ thuộc danh mục khuyến khích chuyển giao, cho hợp tác xã ở địa bàn khó khăn: thu 1.000, chi phí 400.
  HĐ3. Công nghệ thuộc danh mục khuyến khích chuyển giao, cho doanh nghiệp ở địa bàn không ưu đãi: thu 800, chi phí 300.
  HĐ4. Công nghệ không thuộc danh mục, cho doanh nghiệp ở địa bàn khó khăn: thu 350, chi phí 150.
– Trường N là cơ sở xã hội hóa giáo dục đủ điều kiện, thuế suất 10%, đã hết thời gian miễn, giảm. Thu nhập tính thuế 4.000, để lại không chia 1.200 để đầu tư phát triển trường.""",
["Xác định thu nhập và thuế TNDN của từng hợp đồng của Công ty M.","Trường N có được miễn thuế phần để lại không? Tính thuế phải nộp.","Nếu Trường N chỉ để lại 800 thì thuế là bao nhiêu?","Nếu sau đó Trường N đem phần 1.200 đã được miễn chia cho thành viên góp vốn thì xử lý thế nào?"],
[(0,"HĐ1: 600, miễn thuế",.5,600,"miễn"),(0,"HĐ2: 600 × 20% × 50% = 60",.5,60),(0,"HĐ3: 500 × 20% = 100; HĐ4: 200 × 20% = 40",.6,100,40),(0,"Tổng 200",.2,200),(1,"Tỷ lệ để lại 1.200 / 4.000 = 30%, đạt mức tối thiểu 25%",.5,30,25),(1,"Thuế (4.000 − 1.200) × 10% = 280",.4,280),(2,"800 / 4.000 = 20%, không đạt; thuế 4.000 × 10% = 400",.5,400),(3,"Bị truy thu thuế và xử phạt",.3,"truy thu")],
"""a) Thu nhập từ chuyển giao công nghệ = số tiền thu trừ chi phí.
HĐ1: 900 − 300 = 600, được miễn thuế (lĩnh vực ưu tiên, địa bàn ĐẶC BIỆT khó khăn).
HĐ2: 1.000 − 400 = 600; địa bàn khó khăn nên giảm 50%: 600 × 20% × 50% = 60.
HĐ3: 800 − 300 = 500; không thuộc hai địa bàn trên: 100.
HĐ4: 350 − 150 = 200; công nghệ không thuộc lĩnh vực ưu tiên: 40.
Tổng = 200.
b) Phần thu nhập không chia của cơ sở xã hội hóa được miễn nếu tỷ lệ để lại trên thu nhập tính thuế tối thiểu 25%. 1.200 / 4.000 = 30%, đạt.
Thuế = (4.000 − 1.200) × 10% = 280.
c) 800 / 4.000 = 20%, dưới 25% nên không được miễn: 4.000 × 10% = 400.
d) Chia hoặc chi sai mục đích thì bị truy thu thuế và xử phạt.""",
f"Khoản 12, 13 Điều 4; khoản 2 Điều 19; khoản 3 Điều 21 {ND}")

eq(270/3*12,1080); eq(200*.15*.7,21); eq(150*.15*.7,15.75); eq(300*.2,60)
E("Miễn thuế doanh thu từ 1 tỷ đồng trở xuống: quy đổi 12 tháng, doanh nghiệp mới",35,"""
Số liệu của bốn công ty, không công ty nào thuộc diện ưu đãi đầu tư hoặc chuyển lên từ hộ kinh doanh:
– Công ty P1 (độc lập) thành lập ngày 20/10/2025: doanh thu năm 2025 là 270; doanh thu năm 2026 là 1.800, thu nhập tính thuế 200.
– Công ty P2 (độc lập) thành lập tháng 02/2026, dự kiến doanh thu cả năm 900 nên không tạm nộp thuế. Thực tế doanh thu năm 2026 là 1.300, thu nhập tính thuế 150.
– Công ty P3 (độc lập) hoạt động nhiều năm: doanh thu năm 2025 là 700; năm 2026 là 5.000, thu nhập tính thuế 400.
– Công ty P4 là công ty con của tập đoàn có doanh thu 300 tỷ đồng: doanh thu năm 2025 là 800; năm 2026 là 12.000, thu nhập tính thuế 300.""",
["Nêu điều kiện miễn thuế theo mức doanh thu 1 tỷ đồng và cách quy đổi khi năm trước hoạt động dưới 12 tháng.","Tính thuế TNDN năm 2026 của P1 và P2. P2 có bị tính tiền chậm nộp do không tạm nộp không?","Tính thuế TNDN năm 2026 của P3 và P4."],
[(0,"Tổng doanh thu năm trước liền kề từ 1 tỷ đồng trở xuống; không áp dụng công ty con, liên kết không đủ điều kiện",.5,"liền kề|năm trước","liên kết|công ty con"),(0,"Quy đổi: doanh thu / số tháng × 12, tháng thành lập tính đủ tháng",.4,12),(1,"P1: 270 / 3 × 12 = 1.080, vượt 1 tỷ, không được miễn",.6,1080),(1,"P1: 200 × 15% = 30, giảm 30% còn 21",.5,30,21),
 (1,"P2: 150 × 15% = 22,5, giảm 30% còn 15,75",.5,22.5,15.75),(1,"P2 không bị tính tiền chậm nộp",.4,"không bị|không phải|không tính"),(2,"P3: miễn thuế, dù năm 2026 doanh thu 5 tỷ",.4,"miễn"),(2,"P4: không miễn, không 15%, 17%: 300 × 20% = 60",.5,60)],
"""a) Miễn thuế cho doanh nghiệp có tổng doanh thu (bán hàng, tài chính, thu nhập khác) của năm TRƯỚC LIỀN KỀ từ 1 tỷ đồng trở xuống. Năm trước hoạt động dưới 12 tháng thì lấy doanh thu thực tế chia số tháng hoạt động rồi nhân 12; tháng thành lập tính đủ tháng. Không áp dụng cho công ty con, công ty có quan hệ liên kết mà bên liên kết không đủ điều kiện miễn.
b) P1: thành lập ngày 20/10/2025, tính 3 tháng. Quy đổi 270 / 3 × 12 = 1.080, vượt 1 tỷ nên không được miễn; không quá 3 tỷ nên thuế suất 15%: 200 × 15% = 30. Doanh thu 2026 không quá 10 tỷ, giảm 30% còn 21.
P2: doanh thu thực tế 1.300, vượt 1 tỷ nên phải quyết toán: 150 × 15% = 22,5; giảm 30% còn 15,75. Doanh nghiệp mới dự kiến không quá 1 tỷ nên không phải tạm nộp và không bị tính tiền chậm nộp.
c) P3: doanh thu năm 2025 là 700, được miễn thuế năm 2026 dù doanh thu 2026 lên 5 tỷ.
P4: công ty con của tập đoàn lớn nên không được miễn, không áp dụng 15% hay 17%: 300 × 20% = 60. Doanh thu 2026 trên 10 tỷ nên không được giảm 30%.""",
f"Khoản 15 Điều 4 (bổ sung theo NĐ 141/2026/NĐ-CP), Điều 11 {ND}; Điều 3 NĐ 398/2026/NĐ-CP")

eq(80000-62000-6000,12000); eq(40000-35000-3000,2000); eq(1760/.88,2000); eq(600+240+60+160-100,960); eq(68*.0003*51,1.0404)
E("Tổng hợp dạng đề thi: ưu đãi, thu nhập nước ngoài, lỗ, giảm thuế lao động nữ, tạm nộp",60,"""
Công ty Q sản xuất và thương mại, tổng doanh thu mỗi năm trên 50 tỷ đồng, không có quan hệ liên kết.
Dự án sản xuất được ưu đãi (đề cho): thuế suất 10% trong 15 năm, miễn 4 năm, giảm 50% trong 9 năm tiếp theo; có doanh thu lần đầu năm 2021, có thu nhập chịu thuế lần đầu năm 2022.
Số liệu năm 2026:
– Dự án sản xuất: doanh thu 80.000; chi phí trực tiếp được trừ 62.000.
– Thương mại (không ưu đãi): doanh thu 40.000; chi phí trực tiếp được trừ 35.000.
– Chi phí quản lý chung 9.150, trong đó tiền phạt vi phạm hành chính về thuế 150; phân bổ theo doanh thu hai hoạt động.
– Cổ tức nhận từ công ty trong nước (sau thuế) 500; lãi tiền gửi 300.
– Lợi nhuận nhận từ dự án ở nước chưa ký Hiệp định: 1.760, sau khi nộp thuế thu nhập ở nước đó 12%.
– Lỗ của hoạt động thương mại chưa chuyển: năm 2020 là 500; năm 2023 là 800. Công ty chọn trừ lỗ vào thu nhập thương mại.
– Số thuế được giảm do chi thêm cho lao động nữ, đủ điều kiện: 100.
– Đã tạm nộp đúng hạn 4 quý: 700. Công ty nộp hồ sơ quyết toán và nộp đủ thuế ngày 25/3/2027. Hạn tạm nộp quý 4 là 01/02/2027.""",
["Tính thu nhập của từng hoạt động sau khi phân bổ chi phí chung.","Năm 2026 dự án sản xuất đang ở giai đoạn ưu đãi nào? Tính thuế của dự án.","Xử lý lỗ, cổ tức, lãi tiền gửi và tính thuế của các khoản không ưu đãi trong nước.","Tính thuế phải nộp thêm tại Việt Nam cho thu nhập từ nước ngoài.","Tính tổng thuế TNDN phải nộp, số còn phải nộp khi quyết toán và tiền chậm nộp do tạm nộp thiếu."],
[(0,"Loại tiền phạt 150; chi phí chung 9.000 chia 6.000 và 3.000",.6,9000,6000,3000),(0,"Sản xuất 12.000; thương mại 2.000",.5,12000,2000),(1,"Miễn 2022–2025; 2026 là năm đầu giảm 50%",.5,2025,"năm đầu|năm thứ nhất|năm thứ 5"),(1,"12.000 × 10% × 50% = 600",.4,600),
 (2,"Lỗ 2020 hết hạn từ 2025; chỉ chuyển 800",.4,2025,800),(2,"Thương mại 1.200 × 20% = 240",.4,1200,240),(2,"Cổ tức miễn; lãi tiền gửi 300 × 20% = 60",.4,60),(3,"1.760 / 88% = 2.000; thuế 400; trừ 240; nộp thêm 160",.7,2000,400,160),
 (4,"600 + 240 + 60 + 160 − 100 = 960",.5,960),(4,"Còn phải nộp 260",.3,260),(4,"80% là 768, thiếu 68",.4,768,68),(4,"68 × 0,03% × 51 ngày = 1,04",.4,51,1.04)],
"""a) Loại tiền phạt 150, chi phí chung được trừ còn 9.000. Tỷ lệ doanh thu 80.000 : 40.000 nên sản xuất chịu 6.000, thương mại chịu 3.000.
Sản xuất: 80.000 − 62.000 − 6.000 = 12.000. Thương mại: 40.000 − 35.000 − 3.000 = 2.000.
b) Thuế suất 10%: 2021–2035 (từ năm đầu có doanh thu). Miễn: 2022–2025 (từ năm đầu có thu nhập chịu thuế). Giảm 50%: 2026–2034. Năm 2026 là năm đầu giảm 50%.
Thuế = 12.000 × 10% × 50% = 600.
c) Lỗ năm 2020 chỉ được chuyển đến 2025, đã hết hạn. Chuyển lỗ năm 2023: 800.
Thương mại: (2.000 − 800) × 20% = 1.200 × 20% = 240.
Cổ tức 500 được miễn. Lãi tiền gửi không được ưu đãi: 300 × 20% = 60.
d) Thu nhập trước thuế 1.760 / (1 − 12%) = 2.000; đã nộp 240. Thuế theo luật Việt Nam 2.000 × 20% = 400. Nộp thêm 160.
e) Tổng = 600 + 240 + 60 + 160 = 1.060; giảm 100 do lao động nữ, còn 960.
Còn phải nộp khi quyết toán: 960 − 700 = 260.
Mức tạm nộp tối thiểu 80%: 768. Thiếu 768 − 700 = 68.
Tiền chậm nộp từ 02/02/2027 đến ngày liền trước ngày nộp 24/3/2027: 27 + 24 = 51 ngày: 68 × 0,03% × 51 = 1,04.""",
f"Điều 4, 7, 12, 19, 20, 21, 23 {ND}; {L67}; Điều 16 Luật QLT 108/2025/QH15; NĐ 252/2026/NĐ-CP")
