# Bản 15: thêm 12 bài tự luận TNDN. Chạy: python3 tools/ban15/build.py (chạy lại nhiều lần cho cùng kết quả).
# Mỗi dòng barem: (số thứ tự câu hỏi, nội dung, điểm, từ khóa hoặc số để app gợi ý tích)
import json, os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","data","dai-ly-thue","tu-luan-thue.json")
ES=[]
L="Luật Thuế TNDN 67/2025/QH15; NĐ 320/2025/NĐ-CP (VBHN 74/2026)"
def E(n,title,minutes,prompt,asks,rub,sol,ref=L):
    ES.append(dict(id=f"tv15-tndn-{n:02d}",topic="tndn",title=title,minutes=minutes,unit="triệu đồng",prompt=prompt.strip(),asks=asks,
      rubric=[dict(a=a,t=t,pts=p,key=list(k)) for a,t,p,*k in rub],points=round(sum(r[2] for r in rub),2),solution=sol.strip(),ref=ref))
def eq(a,b): assert abs(a-b)<.006,(a,b)

eq(5200+600+800+120+150,6870); eq(6870+240,7110)
E(1,"Xác định doanh thu tính thuế TNDN",35,"""
Công ty A nộp thuế GTGT theo phương pháp khấu trừ. Năm 2026 có các nghiệp vụ (giá chưa thuế GTGT, trừ khi ghi khác):
1. Bán hàng đã giao trong năm, doanh thu 5.200, thuế GTGT 520.
2. Lô hàng 600 đã giao cho khách ngày 28/12/2026, khách trả tiền tháng 02/2027. Kế toán chưa ghi doanh thu.
3. Bán trả góp một dây chuyền, đã giao trong năm: giá trả một lần 800, tổng tiền khách trả góp 920.
4. Cho thuê kho từ 01/01/2026, thu trước tiền thuê 3 năm là 360.
5. Nhận đặt cọc 200 của một hợp đồng bán hàng, chưa giao hàng.
6. Dịch vụ sửa chữa hoàn thành ngày 20/12/2026, giá 150; tháng 01/2027 khách mới trả tiền.""",
["a) Xác định doanh thu tính thuế TNDN năm 2026, biết Công ty chọn phân bổ tiền thuê kho theo số năm trả trước. Giải thích từng khoản.","b) Nếu Công ty chọn ghi một lần tiền thuê kho thì doanh thu năm 2026 là bao nhiêu?","c) Vì sao không cộng thuế GTGT 520 vào doanh thu? Trường hợp nào thì phải cộng?"],
[(0,"Bán hàng 5.200, không gồm thuế GTGT",.4,5200),(0,"Lô 600 đã giao trong năm: tính vào 2026 dù chưa thu tiền",.5,600),(0,"Trả góp: tính theo giá trả một lần 800, không gồm lãi 120",.5,800),(0,"Cho thuê trả trước, phân bổ: 360 / 3 = 120",.4,120),(0,"Đặt cọc 200: chưa phải doanh thu",.3,"đặt cọc"),(0,"Dịch vụ hoàn thành 150: tính vào 2026",.4,150),(0,"Tổng doanh thu 6.870",.4,6870),(1,"Ghi một lần: 6.870 − 120 + 360 = 7.110",.5,7110),(2,"Phương pháp khấu trừ: doanh thu không gồm thuế GTGT",.3,"khấu trừ"),(2,"Phương pháp trực tiếp: doanh thu gồm cả thuế GTGT",.3,"trực tiếp")],
"""a) 1. Doanh thu bán hàng: 5.200 (giá chưa thuế GTGT).
2. Thời điểm xác định doanh thu bán hàng là khi chuyển giao quyền sở hữu, quyền sử dụng hàng hóa, không phụ thuộc đã thu tiền: cộng 600.
3. Bán trả góp: tính theo giá bán trả tiền một lần 800, không gồm tiền lãi trả góp 120.
4. Cho thuê thu tiền trước nhiều năm, chọn phân bổ theo số năm trả trước: 360 / 3 = 120.
5. Tiền đặt cọc bảo đảm thực hiện hợp đồng, chưa giao hàng: chưa phải doanh thu.
6. Dịch vụ: thời điểm hoàn thành việc cung ứng, tháng 12/2026: 150.
Tổng = 5.200 + 600 + 800 + 120 + 150 = 6.870.
b) Ghi một lần toàn bộ 360: 6.870 − 120 + 360 = 7.110.
c) Doanh nghiệp nộp GTGT theo phương pháp khấu trừ thì doanh thu tính thuế TNDN không gồm thuế GTGT vì đó là khoản thu hộ ngân sách. Doanh nghiệp nộp GTGT theo phương pháp trực tiếp thì doanh thu gồm cả thuế GTGT.""")

eq(600-100-150,350); eq(350*.17,59.5); eq(600-300-150,150); eq(150*.17,25.5)
E(2,"Chuyển lỗ qua nhiều năm",45,"""
Công ty B có kết quả từng năm (số âm là lỗ; số dương là thu nhập chịu thuế trừ thu nhập miễn thuế, trước khi chuyển lỗ):
2020: −500; 2021: −300; 2022: 200; 2023: 100; 2024: −150; 2025: 400; 2026: 600.
Tổng doanh thu năm 2025 là 20 tỷ đồng, năm 2026 là 22 tỷ đồng. Công ty không có quan hệ liên kết, không được ưu đãi, không trích Quỹ KH&CN. Lỗ được chuyển theo thứ tự năm phát sinh trước chuyển trước.""",
["a) Lập bảng theo dõi chuyển lỗ từ năm 2022 đến năm 2026.","b) Tính thu nhập tính thuế và thuế TNDN phải nộp năm 2026.","c) Giả sử năm 2025 thu nhập chỉ là 150 (không phải 400). Tính lại số lỗ hết hạn không được chuyển và thuế TNDN năm 2026."],
[(0,"Năm 2022 chuyển 200, năm 2023 chuyển 100 của lỗ 2020; lỗ 2020 còn 200",.5,200,100),(0,"Năm 2025: chuyển 200 lỗ 2020 và 200 lỗ 2021; thu nhập tính thuế bằng 0",.6,"2025",200),(0,"Lỗ 2021 còn 100, được chuyển đến hết năm 2026",.4,100,"2026"),(1,"Lỗ chuyển năm 2026: 100 (của 2021) + 150 (của 2024) = 250",.5,100,150),(1,"Thu nhập tính thuế 600 − 250 = 350",.4,350),(1,"Thuế suất 17% theo doanh thu 2025; thuế 59,5",.5,59.5),(1,"Không giảm 30% vì doanh thu 2026 trên 10 tỷ",.2,"10 tỷ"),(2,"Lỗ 2020 còn 50 hết hạn sau năm 2025",.5,50),(2,"Năm 2026 chuyển 300 + 150 = 450; thu nhập tính thuế 150",.4,450,150),(2,"Thuế 150 × 17% = 25,5",.4,25.5)],
"""Nguyên tắc: chuyển toàn bộ và liên tục, không quá 05 năm kể từ năm sau năm phát sinh lỗ. Lỗ 2020 chuyển đến hết 2025; lỗ 2021 đến hết 2026; lỗ 2024 đến hết 2029.
a) Năm 2022: thu nhập 200, chuyển 200 lỗ 2020; lỗ 2020 còn 300.
Năm 2023: thu nhập 100, chuyển 100 lỗ 2020; lỗ 2020 còn 200.
Năm 2024: lỗ thêm 150.
Năm 2025: thu nhập 400, chuyển 200 lỗ 2020 (hết) và 200 lỗ 2021; lỗ 2021 còn 100. Thu nhập tính thuế = 0.
Năm 2026: chuyển 100 lỗ 2021 và 150 lỗ 2024.
b) Thu nhập tính thuế = 600 − 100 − 150 = 350. Doanh thu năm trước 20 tỷ nên thuế suất 17%: 350 × 17% = 59,5. Doanh thu năm 2026 trên 10 tỷ nên không được giảm 30%.
c) Năm 2025 thu nhập 150: chuyển 150 lỗ 2020, còn 50 hết hạn 05 năm nên không được chuyển tiếp. Lỗ 2021 còn nguyên 300.
Năm 2026: chuyển 300 + 150 = 450. Thu nhập tính thuế = 600 − 450 = 150. Thuế = 150 × 17% = 25,5.""")

eq(3000+2200+1200,6400); eq(2200-6400*.3,280); eq((3000+280+50)*.2,666); eq(3050*.2,610)
E(3,"Giao dịch liên kết và khống chế lãi vay 30% EBITDA",45,"""
Công ty C có công ty mẹ ở Việt Nam nắm 60% vốn góp, trong năm 2026 có giao dịch mua bán và vay vốn với công ty mẹ. Tổng doanh thu năm 2025 là 55 tỷ đồng, năm 2026 là 60 tỷ đồng. Số liệu năm 2026:
– Lợi nhuận thuần từ hoạt động kinh doanh: 3.000, bằng lợi nhuận kế toán trước thuế (không có thu nhập, chi phí khác).
– Trong đó: chi phí lãi vay 2.400; lãi tiền gửi, lãi cho vay 200; khấu hao tài sản cố định 1.200.
– Chi phí có 50 tiền phạt vi phạm hành chính.
– Các giao dịch liên kết khác đã đúng giá giao dịch độc lập.""",
["a) Vì sao Công ty C và công ty mẹ có quan hệ liên kết? Nêu ngưỡng vốn góp.","b) Tính lãi vay thuần, EBITDA, mức lãi vay tối đa được trừ và phần không được trừ.","c) Tính thuế TNDN phải nộp năm 2026. So sánh với trường hợp không có quan hệ liên kết.","d) Nêu thời hạn cung cấp Hồ sơ xác định giá giao dịch liên kết khi cơ quan thuế yêu cầu."],
[(0,"Một bên nắm trực tiếp hoặc gián tiếp ít nhất 25% vốn góp của bên kia; công ty mẹ nắm 60%",.5,"25"),(1,"Lãi vay thuần 2.400 − 200 = 2.200",.4,2200),(1,"EBITDA = 3.000 + 2.200 + 1.200 = 6.400",.5,6400),(1,"Tối đa 30% × 6.400 = 1.920",.4,1920),(1,"Không được trừ 2.200 − 1.920 = 280",.4,280),(2,"Thu nhập tính thuế 3.000 + 280 + 50 = 3.330",.4,3330),(2,"Thuế 3.330 × 20% = 666",.4,666),(2,"Không liên kết: 3.050 × 20% = 610, chênh 56",.4,610,56),(3,"30 ngày làm việc, gia hạn một lần 15 ngày làm việc",.4,"30 ngày","15 ngày")],
"""a) Hai bên có quan hệ liên kết khi một bên nắm giữ trực tiếp hoặc gián tiếp ít nhất 25% vốn góp của bên kia. Công ty mẹ nắm 60% nên thuộc trường hợp này.
b) Lãi vay thuần = 2.400 − 200 = 2.200.
EBITDA = lợi nhuận thuần từ hoạt động kinh doanh + lãi vay thuần + khấu hao = 3.000 + 2.200 + 1.200 = 6.400.
Lãi vay tối đa được trừ = 6.400 × 30% = 1.920. Không được trừ = 2.200 − 1.920 = 280.
c) Thu nhập tính thuế = 3.000 + 280 (lãi vay vượt) + 50 (tiền phạt) = 3.330. Doanh thu năm trước trên 50 tỷ nên thuế suất 20%. Thuế = 666.
Nếu không có quan hệ liên kết thì không bị khống chế 30% EBITDA: thu nhập tính thuế = 3.050, thuế = 610. Chênh lệch 56 = 280 × 20%.
d) Trong 30 ngày làm việc kể từ khi có yêu cầu của cơ quan thuế khi kiểm tra; có lý do chính đáng được gia hạn một lần không quá 15 ngày làm việc.""","NĐ 255/2026/NĐ-CP; "+L)

eq(10000*.2,2000); eq(8000*.2,1600); eq(1100/2000,.55); eq(900*.2,180)
E(4,"Trích lập và sử dụng Quỹ phát triển khoa học và công nghệ",35,"""
Công ty D có tổng doanh thu mỗi năm trên 50 tỷ đồng, không được ưu đãi thuế, không có lỗ. Năm 2026 thu nhập tính thuế là 10.000, Công ty muốn trích Quỹ phát triển KH&CN mức tối đa.
Trong thời hạn 5 năm kể từ khi trích, xét hai trường hợp độc lập:
– Trường hợp 1: đã sử dụng 1.100 đúng mục đích.
– Trường hợp 2: đã sử dụng 1.500 đúng mục đích.""",
["a) Tính mức trích tối đa, thuế TNDN năm 2026 khi có trích và khi không trích Quỹ.","b) Với từng trường hợp, tính tỷ lệ sử dụng Quỹ và số thuế TNDN phải nộp lại (chưa kể tiền lãi).","c) Khoản chi nghiên cứu lấy từ nguồn Quỹ có được tính tiếp vào chi phí được trừ không? Vì sao?"],
[(0,"Mức trích tối đa 20% × 10.000 = 2.000",.5,2000),(0,"Có trích: (10.000 − 2.000) × 20% = 1.600",.5,1600),(0,"Không trích: 10.000 × 20% = 2.000; giảm nộp 400",.4,400),(1,"Trường hợp 1: 1.100 / 2.000 = 55%, dưới 70%",.5,55),(1,"Phần không dùng 900 × 20% = 180 phải nộp lại, cộng tiền lãi",.6,180),(1,"Trường hợp 2: 1.500 / 2.000 = 75%, đạt mức 70% nên không phải nộp lại",.5,75),(2,"Không, vì khoản trích Quỹ đã được trừ khi tính thuế; tính nữa là trừ hai lần",.5,"không")],
"""a) Mức trích tối đa = 20% thu nhập tính thuế = 2.000.
Có trích: thuế = (10.000 − 2.000) × 20% = 1.600. Không trích: 10.000 × 20% = 2.000. Số thuế nộp ít hơn trong năm: 400.
b) Trường hợp 1: tỷ lệ sử dụng = 1.100 / 2.000 = 55%, dưới 70%. Phải nộp ngân sách phần thuế TNDN tính trên số tiền đã trích mà không sử dụng: (2.000 − 1.100) × 20% = 180, và tiền lãi phát sinh từ số thuế này.
Trường hợp 2: 1.500 / 2.000 = 75%, không dưới 70% nên không phải nộp lại thuế theo quy định này.
c) Không. Khoản trích Quỹ đã được trừ khỏi thu nhập tính thuế, nên khoản chi lấy từ Quỹ không được tính vào chi phí được trừ nữa. Khoản chi nghiên cứu lấy từ nguồn khác của doanh nghiệp, đủ điều kiện, thì được tính vào chi phí được trừ.""")

eq(300*.15*.7,31.5); eq(700*.17+500*.2,219); eq(200*.2,40)
E(5,"Xác định thuế suất, miễn và giảm thuế của bốn công ty",40,"""
Số liệu năm 2026 của bốn công ty, không công ty nào được ưu đãi đầu tư:
– Công ty M (độc lập): doanh thu năm 2025 là 2.900, năm 2026 là 4.500; thu nhập tính thuế 300.
– Công ty N (độc lập): doanh thu năm 2025 là 3.200, năm 2026 là 10.500; thu nhập tính thuế từ kinh doanh 700 và từ chuyển nhượng bất động sản 500 (hạch toán riêng).
– Công ty P (độc lập): doanh thu năm 2025 là 800, năm 2026 là 1.900; thu nhập tính thuế 120.
– Công ty Q là công ty con của tập đoàn có doanh thu 500 tỷ đồng: doanh thu năm 2025 là 2.000, năm 2026 là 12.000; thu nhập tính thuế 200.""",
["a) Nêu các mức thuế suất theo tổng doanh thu và năm lấy doanh thu để xét.","b) Tính thuế TNDN phải nộp của từng công ty, giải thích thuế suất và việc giảm 30%.","c) Chỉ ra điểm khác nhau giữa năm lấy doanh thu để xác định thuế suất và năm lấy doanh thu để xét giảm 30%."],
[(0,"Đến 1 tỷ miễn; trên 1 đến 3 tỷ 15%; trên 3 đến 50 tỷ 17%; trên 50 tỷ 20%, theo doanh thu năm trước liền kề",.6,"15","17","20"),(1,"M: 300 × 15% = 45; giảm 30% còn 31,5",.6,31.5),(1,"N: kinh doanh 700 × 17% = 119",.4,119),(1,"N: bất động sản 500 × 20% = 100; tổng 219; không giảm vì doanh thu 2026 trên 10 tỷ",.6,219),(1,"P: miễn thuế vì doanh thu năm trước không quá 1 tỷ",.5,"miễn"),(1,"Q: công ty con của bên không đủ điều kiện nên 20%: 40",.5,40),(2,"Thuế suất: doanh thu năm trước liền kề (2025); giảm 30%: doanh thu của chính năm 2026 không quá 10 tỷ",.5,"2025","2026")],
"""a) Căn cứ tổng doanh thu của kỳ tính thuế năm trước liền kề: từ 1 tỷ trở xuống được miễn thuế; trên 1 đến 3 tỷ 15%; trên 3 đến 50 tỷ 17%; trên 50 tỷ 20%.
b) M: doanh thu 2025 là 2,9 tỷ, thuế suất 15%: 300 × 15% = 45. Doanh thu 2026 là 4,5 tỷ, không quá 10 tỷ, giảm 30%: còn 31,5.
N: doanh thu 2025 là 3,2 tỷ, thuế suất 17%: 700 × 17% = 119. Thu nhập chuyển nhượng bất động sản không áp dụng 17% mà 20%: 500 × 20% = 100. Tổng 219. Doanh thu 2026 là 10,5 tỷ, vượt 10 tỷ nên không giảm.
P: doanh thu 2025 là 0,8 tỷ, độc lập: được miễn thuế.
Q: là công ty con, bên liên kết không đáp ứng điều kiện doanh thu nên không áp dụng 15%, 17%: 200 × 20% = 40. Doanh thu 2026 là 12 tỷ nên không giảm.
c) Thuế suất 15%, 17% và diện miễn xét theo doanh thu năm trước liền kề (2025). Giảm 30% theo NĐ 398/2026 xét theo doanh thu của chính kỳ tính thuế (2026), không quá 10 tỷ đồng.""",L+"; NĐ 398/2026/NĐ-CP")

eq(1800-9600*.17,168); eq(1000-800,200); eq(80*6-400,80); eq(10*7*12-600,240); eq(168+200+80+240+120,808); eq((2200+808)*.2,601.6); eq(1632-1500,132)
E(6,"Chi phí cho người lao động bị khống chế",50,"""
Công ty E có doanh thu năm 2025 là 70 tỷ đồng, năm 2026 là 75 tỷ đồng, 80 lao động làm đủ 12 tháng. Lợi nhuận kế toán trước thuế năm 2026 là 2.200. Quỹ tiền lương thực hiện trong năm 9.600. Kế toán đã hạch toán vào chi phí:
1. Trích dự phòng tiền lương năm sau: 1.800.
2. Chi phúc lợi (hiếu hỉ, nghỉ mát, hỗ trợ học tập): 1.000, đủ chứng từ.
3. Trang phục: chi bằng tiền 6/người/năm và mua đồng phục 240 có hóa đơn, chuyển khoản.
4. Mua bảo hiểm nhân thọ cho 10 quản lý, mỗi người 7/tháng, có ghi trong quy chế tài chính.
5. Thù lao thành viên góp vốn sáng lập không tham gia điều hành: 120.
6. Thưởng Tết đã gồm trong quỹ lương, có ghi trong quy chế thưởng, đã chi.""",
["a) Xác định phần không được trừ của từng khoản, giải thích mức khống chế.","b) Tính thuế TNDN phải nộp năm 2026.","c) Đến hết 30/6/2027 Công ty mới dùng 1.500 của số dự phòng tiền lương được trừ. Xử lý phần còn lại thế nào?"],
[(0,"Dự phòng lương tối đa 17% × 9.600 = 1.632; vượt 168",.5,1632,168),(0,"Phúc lợi tối đa 1 tháng lương bình quân 800; vượt 200",.5,800,200),(0,"Trang phục bằng tiền tối đa 5/người: vượt 80; hiện vật 240 được trừ hết",.5,80),(0,"Bảo hiểm nhân thọ tối đa 5/người/tháng: vượt 2 × 10 × 12 = 240",.5,240),(0,"Thù lao sáng lập viên không điều hành 120: không được trừ",.4,120),(0,"Thưởng ghi trong quy chế: được trừ",.2,"quy chế"),(1,"Tổng không được trừ 808; thu nhập tính thuế 3.008",.5,808,3008),(1,"Thuế 3.008 × 20% = 601,6",.4,601.6),(2,"Còn 1.632 − 1.500 = 132, giảm chi phí tiền lương năm 2027",.5,132,"2027")],
"""a) 1. Dự phòng tiền lương được trích tối đa 17% quỹ lương thực hiện: 1.632. Không được trừ 1.800 − 1.632 = 168.
2. Phúc lợi tối đa 1 tháng lương bình quân thực hiện: 9.600 / 12 = 800. Không được trừ 200.
3. Trang phục bằng tiền tối đa 5 triệu đồng/người/năm: 80 × 5 = 400; đã chi 480; không được trừ 80. Trang phục bằng hiện vật có hóa đơn không bị khống chế: 240 được trừ.
4. Bảo hiểm nhân thọ tối đa 5 triệu đồng/người/tháng: 10 × 5 × 12 = 600; đã chi 840; không được trừ 240.
5. Thù lao của sáng lập viên không trực tiếp điều hành: không được trừ 120.
6. Tiền thưởng có ghi trong quy chế và đã chi: được trừ.
b) Tổng không được trừ = 168 + 200 + 80 + 240 + 120 = 808. Thu nhập tính thuế = 2.200 + 808 = 3.008. Doanh thu năm trước trên 50 tỷ nên thuế suất 20%: 601,6. Doanh thu năm 2026 trên 10 tỷ nên không giảm.
c) Sau 06 tháng kể từ khi kết thúc kỳ tính thuế, số dự phòng chưa dùng hết 1.632 − 1.500 = 132 phải tính giảm chi phí tiền lương của năm 2027.""")

eq(350-290-10+90+60-25+70+45,290); eq(2090*.17,355.3); eq((2500-1700-40)*.2,152); eq(355.3+152,507.3)
E(7,"Thu nhập khác và chuyển nhượng vốn",45,"""
Công ty F (độc lập) có doanh thu năm 2025 là 30 tỷ đồng, năm 2026 là 35 tỷ đồng. Năm 2026 thu nhập từ sản xuất, kinh doanh đã xác định đúng quy định là 1.800, chưa gồm các khoản:
1. Thanh lý máy móc: thu 350 (chưa thuế GTGT), giá trị còn lại 290, chi phí thanh lý 10.
2. Chuyển nhượng phần vốn góp tại công ty khác: giá bán 2.500, giá mua 1.700, chi phí chuyển nhượng 40.
3. Lãi tiền gửi ngân hàng 90.
4. Thu tiền phạt do khách vi phạm hợp đồng 60; Công ty bị khách khác phạt vi phạm hợp đồng 25.
5. Khoản phải trả 70 không xác định được chủ nợ.
6. Cổ tức 300 từ công ty trong nước đã nộp thuế TNDN.
7. Thu được 45 nợ khó đòi đã xóa sổ.""",
["a) Xác định khoản nào là thu nhập khác, thu nhập miễn thuế; tính từng khoản.","b) Tính thuế TNDN phải nộp năm 2026.","c) Vì sao thu nhập chuyển nhượng vốn phải tính riêng?"],
[(0,"Thanh lý máy: 350 − 290 − 10 = 50",.4,50),(0,"Chuyển nhượng vốn: 2.500 − 1.700 − 40 = 760",.5,760),(0,"Phạt hợp đồng: bù trừ 60 − 25 = 35",.4,35),(0,"Lãi tiền gửi 90, nợ không có chủ 70, nợ khó đòi thu được 45 đều là thu nhập khác",.5,90,70,45),(0,"Cổ tức 300: thu nhập miễn thuế",.4,"miễn"),(1,"Thu nhập áp dụng 17%: 1.800 + 290 = 2.090; thuế 355,3",.6,355.3),(1,"Chuyển nhượng vốn: 760 × 20% = 152",.4,152),(1,"Tổng thuế 507,3",.4,507.3),(2,"Mức 15%, 17% không áp dụng cho thu nhập chuyển nhượng vốn, bất động sản",.4,"không áp dụng|không được áp dụng")],
"""a) 1. Thanh lý tài sản: 350 − 290 − 10 = 50, thu nhập khác.
2. Chuyển nhượng vốn: 2.500 − 1.700 − 40 = 760.
3. Lãi tiền gửi 90, thu nhập khác.
4. Tiền phạt hợp đồng thu được sau khi trừ tiền bị phạt: 60 − 25 = 35.
5. Nợ phải trả không xác định được chủ nợ: 70, thu nhập khác.
6. Cổ tức 300: thu nhập miễn thuế vì bên chia đã nộp thuế TNDN.
7. Nợ khó đòi đã xóa nay thu được: 45, thu nhập khác.
Thu nhập khác (chưa kể chuyển nhượng vốn) = 50 + 90 + 35 + 70 + 45 = 290.
b) Doanh thu năm trước 30 tỷ nên thuế suất 17%: (1.800 + 290) × 17% = 355,3.
Chuyển nhượng vốn: 760 × 20% = 152. Tổng thuế = 507,3. Doanh thu 2026 trên 10 tỷ nên không giảm 30%.
c) Các mức thuế suất 15%, 17% không áp dụng cho thu nhập chuyển nhượng vốn, chuyển nhượng bất động sản. Phần này chịu thuế suất phổ thông 20% nên phải xác định riêng.""")

eq((600-50)*.15,82.5); eq((400-100)*.15*.7,31.5)
E(8,"Hộ kinh doanh chuyển lên doanh nghiệp: miễn thuế 02 năm",40,"""
Hộ kinh doanh của bà H hoạt động liên tục 5 năm, ngày 01/7/2026 chuyển đổi thành Công ty TNHH H (độc lập, thuộc diện doanh nghiệp nhỏ). Số liệu của Công ty:
– Doanh thu: năm 2026 là 1.500; năm 2027 là 2.600; năm 2028 là 2.800; năm 2029 là 3.500.
– Kết quả (thu nhập chịu thuế, số âm là lỗ): năm 2026: −100; năm 2027: 400; năm 2028: −50; năm 2029: 600.
Công ty chọn tính thuế theo thu nhập và hưởng ưu đãi miễn thuế của hộ kinh doanh chuyển đổi.""",
["a) Nêu điều kiện và xác định các năm được miễn thuế.","b) Tính thuế TNDN phải nộp từng năm 2026 đến 2029.","c) Số thuế năm 2027 Công ty được lợi nhờ miễn là bao nhiêu (đã xét giảm 30% theo NĐ 398/2026)?","d) Nếu hộ kinh doanh mới hoạt động 8 tháng trước khi chuyển đổi thì sao?"],
[(0,"Hộ hoạt động liên tục ít nhất 12 tháng trước khi chuyển đổi",.4,"12 tháng"),(0,"Miễn 02 năm liên tục từ khi có thu nhập chịu thuế: 2027 và 2028",.6,"2027","2028"),(1,"2026 lỗ: không phải nộp; 2027 miễn; 2028 lỗ, vẫn tính là năm miễn thứ hai",.5,"miễn"),(1,"2029: chuyển lỗ 2028: 600 − 50 = 550",.4,550),(1,"Thuế 2029: 550 × 15% = 82,5 (doanh thu 2028 là 2,8 tỷ)",.5,82.5),(2,"2027: (400 − 100) × 15% = 45",.4,45),(2,"Giảm 30% còn 31,5: số thuế được miễn",.4,31.5),(3,"Không đủ điều kiện miễn 02 năm này vì chưa đủ 12 tháng",.4,"12 tháng|không đủ")],
"""a) Doanh nghiệp thành lập từ hộ kinh doanh, thuộc diện áp dụng thuế suất 15%, 17%, được miễn thuế 02 năm liên tục kể từ khi có thu nhập chịu thuế; hộ phải hoạt động liên tục ít nhất 12 tháng trước khi chuyển đổi. Bà H hoạt động 5 năm nên đủ. Năm đầu tiên có thu nhập chịu thuế là 2027, vậy miễn 2027 và 2028.
b) 2026: lỗ 100, không phải nộp.
2027: được miễn thuế.
2028: lỗ 50, không phải nộp; thời gian miễn tính liên tục nên năm này vẫn là năm miễn thứ hai.
2029: hết miễn. Lỗ 2026 (100) đã bù vào thu nhập 2027; lỗ 2028 chuyển 50. Thu nhập tính thuế = 550. Doanh thu năm 2028 là 2,8 tỷ nên thuế suất 15%. Thuế = 82,5. Giảm 30% chỉ áp dụng cho năm 2026, 2027.
c) Nếu không được miễn, năm 2027: thu nhập tính thuế = 400 − 100 = 300; doanh thu năm 2026 là 1,5 tỷ nên thuế suất 15%: 45. Doanh thu 2027 không quá 10 tỷ nên giảm 30%, còn 31,5. Đây là số thuế được lợi.
d) Hộ hoạt động chưa đủ 12 tháng liên tục nên Công ty không được miễn thuế 02 năm theo diện này.""",L+"; NĐ 398/2026/NĐ-CP")

eq(1500*.003+700*.015+200*.04,23); eq(23*.7,16.1); eq(90*.15*.7,9.45); eq(200*.15*.7,21); eq(23/.15,153.333)
E(9,"Nộp thuế TNDN theo tỷ lệ % doanh thu",35,"""
Công ty G (độc lập) có tổng doanh thu năm 2025 là 2.200. Năm 2026 doanh thu 2.400, gồm: bán hàng hóa 1.500; dịch vụ 700; cho thuê tài sản 200. Tỷ lệ % trên doanh thu: hàng hóa 0,3%; dịch vụ 1,5%; cho thuê tài sản 4%.""",
["a) Công ty hạch toán được doanh thu nhưng không xác định được chi phí. Tính thuế TNDN phải nộp năm 2026 sau khi giảm theo NĐ 398/2026.","b) Nếu Công ty tổ chức sổ sách tốt và xác định được chi phí được trừ là 2.310 thì thuế phải nộp là bao nhiêu? Nếu chi phí là 2.200 thì sao?","c) Thu nhập tính thuế ở mức nào thì hai cách tính cho cùng số thuế? Rút ra nhận xét."],
[(0,"Hàng hóa 1.500 × 0,3% = 4,5",.3,4.5),(0,"Dịch vụ 700 × 1,5% = 10,5",.3,10.5),(0,"Cho thuê tài sản 200 × 4% = 8",.3,8),(0,"Tổng 23; giảm 30% còn 16,1",.6,23,16.1),(1,"Chi phí 2.310: thu nhập 90 × 15% = 13,5; giảm còn 9,45",.6,9.45),(1,"Chi phí 2.200: thu nhập 200 × 15% = 30; giảm còn 21",.5,21),(2,"Mức bằng nhau: 23 / 15% ≈ 153,33",.5,153.33),(2,"Thu nhập thấp hơn mức này thì tính theo thu nhập có lợi hơn và ngược lại",.4,"lợi")],
"""a) Thuế theo tỷ lệ % doanh thu: hàng hóa 1.500 × 0,3% = 4,5; dịch vụ 700 × 1,5% = 10,5; cho thuê tài sản 200 × 4% = 8. Tổng = 23.
Doanh thu năm 2026 không quá 10 tỷ nên giảm 30%: 23 × 70% = 16,1.
b) Doanh thu năm trước 2,2 tỷ nên thuế suất 15%.
Chi phí 2.310: thu nhập 90; thuế 13,5; sau giảm 9,45.
Chi phí 2.200: thu nhập 200; thuế 30; sau giảm 21.
c) Hai cách bằng nhau khi thu nhập × 15% = 23, tức thu nhập ≈ 153,33 (cả hai cùng giảm 30% nên không đổi điểm bằng nhau). Thu nhập thấp hơn 153,33 thì tính theo thu nhập có lợi hơn; cao hơn thì tính theo % doanh thu có lợi hơn.
Lưu ý: năm 2026 cách tính % doanh thu dùng cho trường hợp không xác định được chi phí. Từ kỳ tính thuế 2027, doanh nghiệp doanh thu không quá 10 tỷ được lựa chọn cách tính theo Luật 33/2026/QH16.""",L+"; NĐ 398/2026/NĐ-CP; Luật 33/2026/QH16")

import datetime as dt
d=dt.date
eq((d(2027,3,25)-d(2027,2,2)).days,51); eq((d(2027,4,12)-d(2027,2,2)).days,69); eq((d(2027,4,12)-d(2027,4,1)).days,11)
eq(1200*.8-780,180); eq(180*.0003*51,2.754); eq(180*.0003*69,3.726); eq(240*.0003*11,.792); eq(3.726+.792,4.518)
E(10,"Tạm nộp quý, quyết toán và tiền chậm nộp",45,"""
Công ty K có thuế TNDN phải nộp theo quyết toán năm 2026 là 1.200. Trong năm đã tạm nộp đúng hạn: quý 1: 200; quý 2: 250; quý 3: 180; quý 4: 150. Hạn tạm nộp quý 4/2026 là 01/02/2027 (ngày 31/01 là Chủ nhật). Hạn nộp hồ sơ quyết toán là 31/3/2027.
Xét hai trường hợp độc lập:
– Trường hợp 1: ngày 25/3/2027 nộp hồ sơ quyết toán và nộp đủ thuế còn thiếu.
– Trường hợp 2: ngày 12/4/2027 mới nộp hồ sơ quyết toán và nộp đủ thuế còn thiếu, không có tình tiết tăng nặng, giảm nhẹ.""",
["a) Tính số thuế còn phải nộp khi quyết toán và số tạm nộp thiếu so với mức tối thiểu.","b) Trường hợp 1: tính tiền chậm nộp.","c) Trường hợp 2: tính tiền chậm nộp và mức phạt chậm nộp hồ sơ khai thuế."],
[(0,"Đã tạm nộp 780; còn phải nộp 420",.4,780,420),(0,"Tối thiểu 80% × 1.200 = 960; thiếu 180",.5,960,180),(1,"Số ngày chậm: từ 02/02 đến 24/3/2027 là 51 ngày",.5,"51"),(1,"180 × 0,03% × 51 = 2,754",.5,2.754),(2,"Phần 180: từ 02/02 đến 11/4 là 69 ngày: 3,726",.5,3.726),(2,"Phần 240: từ 01/4 đến 11/4 là 11 ngày: 0,792",.5,.792),(2,"Tổng tiền chậm nộp 4,518",.4,4.518),(2,"Chậm nộp hồ sơ 12 ngày: khung 2–5 triệu, mức trung bình 3,5 triệu",.5,3.5)],
"""a) Đã tạm nộp = 200 + 250 + 180 + 150 = 780. Còn phải nộp = 1.200 − 780 = 420.
Mức tạm nộp tối thiểu 80% = 960. Thiếu 960 − 780 = 180. Phần còn lại 420 − 180 = 240 được nộp trong hạn quyết toán mà không bị tính chậm nộp.
b) Tiền chậm nộp tính trên 180, từ ngày tiếp theo hạn tạm nộp quý 4 (02/02/2027) đến ngày liền trước ngày nộp (24/3/2027): 27 + 24 = 51 ngày.
180 × 0,03% × 51 = 2,754.
c) Phần 180: từ 02/02 đến 11/4/2027: 27 + 31 + 11 = 69 ngày: 180 × 0,03% × 69 = 3,726.
Phần 240 quá hạn quyết toán: từ 01/4 đến 11/4/2027: 11 ngày: 240 × 0,03% × 11 = 0,792.
Tổng tiền chậm nộp = 4,518.
Chậm nộp hồ sơ khai thuế 12 ngày (01/4 đến 12/4): khung phạt 2–5 triệu đồng với tổ chức; không có tình tiết tăng nặng, giảm nhẹ nên phạt mức trung bình 3,5 triệu đồng.""","Điều 16 Luật QLT 108/2025/QH15; Điều 10, 24 NĐ 252/2026/NĐ-CP; Điều 13 NĐ 125/2020/NĐ-CP (VBHN 27/2026)")

eq(2400/8,300); eq(1600/8,200); eq(120+100+45+30,295); eq(1795*.17,305.15); eq(1695*.17,288.15)
E(11,"Khấu hao tài sản cố định được trừ và không được trừ",40,"""
Công ty L (thương mại, sản xuất; độc lập) có doanh thu năm 2025 là 18 tỷ đồng, năm 2026 là 20 tỷ đồng, lợi nhuận kế toán trước thuế năm 2026 là 1.500. Khấu hao đã hạch toán vào chi phí trong năm:
1. Dây chuyền sản xuất 360; trong năm dừng 4 tháng để bảo trì rồi chạy lại.
2. Máy không sử dụng cho sản xuất, kinh doanh cả năm: 120.
3. Ô tô 7 chỗ của ban giám đốc, nguyên giá 2.400, khấu hao đều 8 năm: 300.
4. Xe tải chở hàng, nguyên giá 1.900: 190.
5. Nhà nghỉ giữa ca của công nhân tại nhà máy: 60.
6. Phần khấu hao vượt mức quy định của nhà xưởng: 45.
7. Thiết bị đã khấu hao hết nhưng vẫn trích: 30.""",
["a) Khoản khấu hao nào được trừ, không được trừ? Giải thích.","b) Tính thu nhập tính thuế và thuế TNDN phải nộp năm 2026.","c) Nếu Công ty L kinh doanh vận tải hành khách và xe 7 chỗ dùng để chở khách thì thuế thay đổi thế nào?"],
[(0,"Dây chuyền dừng bảo trì dưới 12 tháng: 360 được trừ",.4,"12 tháng"),(0,"Máy không dùng cho kinh doanh: loại 120",.3,120),(0,"Ô tô 7 chỗ: chỉ tính trên 1.600: được trừ 200, loại 100",.6,200,100),(0,"Xe tải không bị khống chế 1,6 tỷ: 190 được trừ",.3,190),(0,"Nhà nghỉ giữa ca phục vụ người lao động: 60 được trừ",.3,60),(0,"Vượt mức 45 và đã khấu hao hết 30: loại",.4,45,30),(1,"Tổng loại 295; thu nhập tính thuế 1.795",.5,295,1795),(1,"Thuế 1.795 × 17% = 305,15",.4,305.15),(2,"Xe kinh doanh vận tải hành khách không bị khống chế: loại 195, thu nhập 1.695, thuế 288,15",.6,1695,288.15)],
"""a) 1. Tài sản tạm dừng để sửa chữa, bảo trì dưới 12 tháng rồi tiếp tục sử dụng: khấu hao trong thời gian dừng vẫn được trừ (360).
2. Tài sản không sử dụng cho sản xuất, kinh doanh: không được trừ 120.
3. Ô tô chở người từ 9 chỗ trở xuống: chỉ được trừ khấu hao ứng với nguyên giá đến 1.600: 1.600 / 8 = 200; không được trừ 100.
4. Xe tải không thuộc loại bị khống chế: được trừ 190.
5. Nhà nghỉ giữa ca phục vụ người lao động làm việc tại doanh nghiệp: được trừ 60.
6. Phần vượt mức quy định: không được trừ 45.
7. Tài sản đã khấu hao hết giá trị: không được trừ 30.
b) Tổng không được trừ = 120 + 100 + 45 + 30 = 295. Thu nhập tính thuế = 1.500 + 295 = 1.795. Doanh thu năm trước 18 tỷ nên thuế suất 17%: 305,15. Doanh thu 2026 trên 10 tỷ nên không giảm.
c) Xe dùng cho kinh doanh vận tải hành khách không bị khống chế 1,6 tỷ nên được trừ cả 300. Tổng không được trừ còn 195; thu nhập tính thuế 1.695; thuế = 288,15, giảm 17.""")

eq(900+15+36+45-80-110,806); eq(806*.17,137.02); eq(137.02*.7,95.914); eq(95.914*.8,76.731); eq(95.914-60,35.914); eq(76.7312-60,16.731)
E(12,"Quyết toán tổng hợp công ty thương mại nhỏ năm 2026",55,"""
Công ty V (độc lập, nộp GTGT khấu trừ) có tổng doanh thu năm 2025 là 9.000, năm 2026 là 9.600; lợi nhuận kế toán trước thuế năm 2026 là 900. Trong chi phí đã hạch toán có:
1. Tiền phạt vi phạm hành chính về hóa đơn 15.
2. Mua hàng 36 (đã có thuế, không khấu trừ GTGT, ghi toàn bộ vào chi phí), có hóa đơn, trả tiền mặt một lần.
3. Mua rau của một nông dân tự trồng 3 trong một ngày, trả tiền mặt, có Bảng kê thu mua.
4. Lãi vay ngân hàng: vay 2.000 cả năm, lãi suất 9%/năm. Vốn điều lệ còn thiếu 500 suốt năm 2026 so với tiến độ góp.
5. Tài trợ xây lớp học cho trường công lập 50, đủ hồ sơ theo quy định.
Doanh thu tài chính có cổ tức 80 từ công ty trong nước đã nộp thuế TNDN. Lỗ năm 2025 được chuyển 110. Đã tạm nộp 4 quý 60.""",
["a) Xét từng khoản 1 đến 5: được trừ hay không, vì sao?","b) Tính thu nhập tính thuế năm 2026.","c) Tính thuế TNDN phải nộp sau khi giảm theo NĐ 398/2026, số còn phải nộp khi quyết toán.","d) Tính phần tạm nộp thiếu so với mức 80% (tính trên số thuế sau giảm)."],
[(0,"Phạt vi phạm hành chính 15: không được trừ",.3,15),(0,"Mua hàng 36 trả tiền mặt từ 5 triệu trở lên: không được trừ",.4,36),(0,"Rau 3 triệu/ngày có Bảng kê, dưới 5 triệu: được trừ",.4,"bảng kê"),(0,"Lãi vay ứng với vốn thiếu 500 × 9% = 45: không được trừ",.5,45),(0,"Tài trợ giáo dục đủ hồ sơ: được trừ",.3,"giáo dục|trường"),(1,"900 + 15 + 36 + 45 − 80 − 110 = 806",.6,806),(2,"Thuế suất 17% (doanh thu 2025 là 9 tỷ): 137,02",.4,137.02),(2,"Giảm 30% còn 95,914",.4,95.914),(2,"Còn phải nộp 35,914",.3,35.914),(3,"80% = 76,731; thiếu 16,731",.5,76.731,16.731)],
"""a) 1. Tiền phạt vi phạm hành chính: không được trừ 15.
2. Hóa đơn từ 5 triệu đồng trở lên trả tiền mặt: không được trừ 36.
3. Mua nông sản của người trực tiếp sản xuất, có Bảng kê, giá trị trong ngày 3 triệu (dưới 5 triệu): được trừ.
4. Lãi vay tương ứng vốn điều lệ còn thiếu: 500 × 9% = 45 không được trừ; phần còn lại 135 được trừ.
5. Tài trợ cho giáo dục đúng đối tượng, đủ hồ sơ: được trừ.
b) Thu nhập chịu thuế = 900 + 15 + 36 + 45 = 996. Trừ thu nhập miễn thuế (cổ tức) 80, trừ lỗ được chuyển 110. Thu nhập tính thuế = 806.
c) Doanh thu năm 2025 là 9 tỷ nên thuế suất 17%: 806 × 17% = 137,02. Doanh thu năm 2026 là 9,6 tỷ, không quá 10 tỷ nên giảm 30%: 137,02 × 70% = 95,914. Còn phải nộp = 95,914 − 60 = 35,914.
d) 80% × 95,914 = 76,731. Thiếu 76,731 − 60 = 16,731, bị tính tiền chậm nộp 0,03%/ngày từ sau hạn tạm nộp quý 4.""",L+"; NĐ 398/2026/NĐ-CP; NĐ 252/2026/NĐ-CP")

o=json.load(open(P,encoding="utf-8")); o["essays"]=[e for e in o["essays"] if not e["id"].startswith("tv15-tndn-")]+ES
json.dump(o,open(P,"w",encoding="utf-8"),ensure_ascii=False,indent=1); print(len(ES),[e["points"] for e in ES],"tổng TNDN",sum(e["topic"]=="tndn" for e in o["essays"]))
