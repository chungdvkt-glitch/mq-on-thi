P="NĐ 125/2020/NĐ-CP (VBHN 27/2026)"; Q="Luật QLT 108/2025/QH15; NĐ 252/2026/NĐ-CP"
eq(380*.0003*200,22.8); eq(380+36+300+22.8,738.8)
E("qlt","Phân biệt khai sai và trốn thuế khi có quyết định kiểm tra",40,"""
Kiểm tra tại Công ty A, cơ quan thuế kết luận:
1. Áp sai thuế suất, hóa đơn và sổ sách đầy đủ: thiếu thuế GTGT 120.
2. Tính khấu hao vượt mức quy định: thiếu thuế TNDN 60.
3. Bán hàng không ghi sổ, không khai thuế: thiếu thuế 200; bị kết luận trốn thuế, quyết định phạt 1,5 lần.
Tất cả đã chậm nộp 200 ngày tính đến ngày Công ty nộp đủ.""",
["Phân loại từng hành vi, nêu căn cứ phân biệt.","Tính tiền phạt từng hành vi.","Tính tiền chậm nộp và tổng số phải nộp.","Nếu Công ty tự khai bổ sung khoản 1 và 2, nộp đủ trước khi công bố quyết định kiểm tra thì khác gì?"],
[(0,"Khoản 1, 2: khai sai dẫn đến thiếu thuế, đã phản ánh đủ trên sổ sách, hóa đơn",.5,"khai sai"),(0,"Khoản 3: trốn thuế, bỏ ngoài sổ sách",.4,"trốn thuế"),(1,"Phạt 20% × 180 = 36",.5,180,36),(1,"Phạt trốn thuế 200 × 1,5 = 300",.5,300),(2,"Chậm nộp 380 × 0,03% × 200 = 22,8",.5,380,22.8),(2,"Tổng 380 + 36 + 300 + 22,8 = 738,8",.5,738.8),(3,"Không bị phạt khai sai, chỉ nộp đủ thuế và tiền chậm nộp",.5,"không bị phạt")],
"""a) Khoản 1 và 2: nghiệp vụ đã phản ánh đầy đủ trên hóa đơn, sổ sách, chỉ áp dụng sai quy định: hành vi khai sai dẫn đến thiếu thuế.
Khoản 3: bỏ ngoài sổ sách, không khai doanh thu: hành vi trốn thuế.
b) Khai sai: 20% × (120 + 60) = 20% × 180 = 36. Trốn thuế (khung 1–3 lần), quyết định 1,5 lần: 200 × 1,5 = 300.
c) Thuế truy thu = 120 + 60 + 200 = 380. Tiền chậm nộp = 380 × 0,03% × 200 = 22,8.
Tổng = 380 + 36 + 300 + 22,8 = 738,8.
d) Tự khai bổ sung và nộp đủ trước khi công bố quyết định kiểm tra thì không bị phạt khai sai; vẫn phải nộp thuế thiếu 180 và tiền chậm nộp.""",Q+"; "+P)

d=dt.date; assert d(2026,8,20)+dt.timedelta(30)==d(2026,9,19) and d(2026,8,20)+dt.timedelta(90)==d(2026,11,18) and d(2026,8,20)+dt.timedelta(120)==d(2026,12,18)
eq((d(2026,9,30)-d(2026,8,21)).days,40); eq((d(2026,12,20)-d(2026,8,21)).days,121); eq(200*.0003*40,2.4); eq(420*.0003*121,15.246)
E("qlt","Dòng thời gian một khoản nợ thuế",40,"""
Công ty B có số thuế 620, hạn nộp 20/8/2026. Ngày 30/9/2026 Công ty nộp 200, ngày 20/12/2026 nộp nốt 420. Ông C là người đại diện theo pháp luật. Cùng thời gian, hộ kinh doanh D nợ thuế 60, hạn nộp cũng 20/8/2026, đến 20/12/2026 chưa nộp.""",
["Xác định ngày khoản nợ quá hạn 30, 90 và 120 ngày; nêu việc cơ quan thuế làm ở mỗi mốc.","Tính tiền chậm nộp của Công ty B.","Ngày 19/12/2026, ông C và chủ hộ D có thuộc diện tạm hoãn xuất cảnh theo ngưỡng nợ không?","Trước khi hoãn xuất cảnh cơ quan thuế phải làm gì?"],
[(0,"30 ngày: 19/9/2026, thông báo nợ",.4,"19/9"),(0,"90 ngày: 18/11/2026; quá 90 ngày thì cưỡng chế",.5,"18/11","cưỡng chế"),(0,"120 ngày: 18/12/2026, xét hoãn xuất cảnh",.4,"18/12"),(1,"200 × 0,03% × 40 ngày = 2,4",.5,"40",2.4),(1,"420 × 0,03% × 121 ngày = 15,246",.5,"121",15.246),(1,"Tổng 17,646",.3,17.646),(2,"Ông C: chưa, vì nợ còn 420, dưới 500",.5,"500"),(2,"Chủ hộ D: thuộc diện, nợ 60 từ 50 trở lên và quá 120 ngày",.5,"50"),(3,"Thông báo trước 30 ngày",.3,"trước 30 ngày|30 ngày trước")],
"""a) Quá hạn 30 ngày: 19/9/2026, cơ quan thuế thông báo tiền thuế nợ.
Quá hạn 90 ngày: 18/11/2026; quá mốc này bị cưỡng chế và công khai thông tin.
Quá hạn 120 ngày: 18/12/2026, xét tạm hoãn xuất cảnh nếu đủ ngưỡng nợ.
b) Khoản 200: từ 21/8 đến 29/9 là 40 ngày: 200 × 0,03% × 40 = 2,4.
Khoản 420: từ 21/8 đến 19/12 là 121 ngày: 420 × 0,03% × 121 = 15,246.
Tổng 17,646.
c) Ông C: người đại diện doanh nghiệp bị xét khi nợ từ 500 triệu đồng và quá hạn từ 120 ngày. Công ty còn nợ 420 nên chưa thuộc diện.
Chủ hộ D: nợ 60, từ 50 triệu đồng trở lên, đã quá hạn 121 ngày: thuộc diện.
d) Cơ quan thuế thông báo cho người nộp thuế trước 30 ngày. Hết thời hạn này mà chưa nộp thì mới ra văn bản tạm hoãn xuất cảnh.""",Q)

assert d(2026,11,2)+dt.timedelta(30)==d(2026,12,2) and d(2027,3,31)+dt.timedelta(60)==d(2027,5,30) and d(2027,5,30).weekday()==6
E("qlt","Gia hạn nộp hồ sơ, gia hạn nộp thuế khi hỏa hoạn",35,"""
Xưởng của Công ty E cháy ngày 25/10/2026, hồ sơ kế toán hư hỏng một phần, thiệt hại lớn. Công ty khai GTGT theo quý, năm tài chính trùng năm dương lịch. Hạn nộp tờ khai quý 3/2026 là 02/11/2026 (31/10 là thứ Bảy). Hạn quyết toán TNDN năm 2026 là 31/3/2027.""",
["Công ty được gia hạn nộp tờ khai quý 3 và hồ sơ quyết toán tối đa đến ngày nào?","Phân biệt gia hạn nộp hồ sơ khai thuế với gia hạn nộp thuế. Thời gian gia hạn nộp thuế tối đa?","Công ty F phải ngừng hoạt động để di dời nhà máy theo yêu cầu của cơ quan có thẩm quyền được gia hạn nộp thuế bao lâu?","Hộ kinh doanh G tạm ngừng kinh doanh trọn quý 1/2027 có phải nộp tờ khai quý 1 không? Thông báo tạm ngừng khi nào?"],
[(0,"Tờ khai: tối đa 30 ngày, đến 02/12/2026",.5,"30 ngày","02/12/2026|2/12/2026"),(0,"Quyết toán: tối đa 60 ngày, 30/5/2027 là Chủ nhật nên lùi 31/5/2027",.6,"60 ngày","31/5/2027"),(1,"Gia hạn hồ sơ tính bằng ngày, không làm lùi hạn nộp tiền; muốn chậm nộp tiền phải xin gia hạn nộp thuế",.5,"gia hạn nộp thuế"),(1,"Bất khả kháng: tối đa 02 năm",.5,"02 năm|2 năm"),(2,"Di dời: tối đa 01 năm",.4,"01 năm|1 năm"),(3,"Ngừng trọn kỳ: không phải nộp tờ khai kỳ đó",.4,"không phải nộp"),(3,"Thông báo chậm nhất 01 ngày làm việc trước khi tạm ngừng",.4,"01 ngày làm việc|1 ngày làm việc")],
"""a) Tờ khai tháng, quý được gia hạn không quá 30 ngày: từ 02/11/2026 đến 02/12/2026.
Hồ sơ quyết toán không quá 60 ngày: từ 31/3/2027 đến 30/5/2027; ngày này là Chủ nhật nên lùi sang 31/5/2027.
b) Gia hạn nộp hồ sơ khai thuế cho phép nộp tờ khai muộn, tính bằng ngày. Gia hạn nộp thuế cho phép nộp tiền muộn mà không bị tính tiền chậm nộp trong thời gian gia hạn; người nộp thuế phải có hồ sơ đề nghị riêng. Trường hợp bất khả kháng: tối đa 02 năm kể từ ngày hết hạn nộp thuế.
c) Tối đa 01 năm.
d) Tạm ngừng trọn kỳ tính thuế thì không phải nộp hồ sơ khai thuế của kỳ đó. Thông báo tạm ngừng chậm nhất 01 ngày làm việc trước khi tạm ngừng.""",Q)

assert d(2026,10,5).weekday()==0 and d(2026,10,16).weekday()==4; eq(100*.0003*120,3.6); eq(900-250-15,635)
E("qlt","Thời hạn giải quyết hoàn thuế và thu hồi hoàn sai",40,"""
Công ty H thuộc diện hoàn trước, kiểm tra sau, nộp hồ sơ đề nghị hoàn 900 vào thứ Hai 05/10/2026. Công ty còn nợ thuế 250 và tiền chậm nộp 15. Cơ quan thuế làm việc từ thứ Hai đến thứ Sáu. Kiểm tra sau hoàn xác định 100 không đủ điều kiện hoàn, thời gian tính tiền chậm nộp là 120 ngày, xử phạt theo hành vi khai sai.""",
["Xác định ngày chậm nhất cơ quan thuế thông báo tiếp nhận và ra quyết định hoàn (nếu thông báo tiếp nhận đúng ngày cuối).","Số tiền Công ty thực nhận sau khi bù trừ nợ.","Tính số tiền Công ty phải nộp lại sau kiểm tra.","Hoàn trước và kiểm tra trước khác nhau thế nào? Thời hạn kiểm tra sau hoàn?"],
[(0,"Tiếp nhận: 03 ngày làm việc, 08/10/2026",.5,"08/10|8/10"),(0,"Hoàn trước: 06 ngày làm việc từ thông báo tiếp nhận, 16/10/2026",.6,"16/10"),(1,"900 − 250 − 15 = 635",.5,635),(2,"Thu hồi 100, phạt 20, chậm nộp 3,6",.6,20,3.6),(2,"Tổng 123,6",.3,123.6),(3,"Kiểm tra trước: 10 ngày làm việc từ khi có kết luận kiểm tra hoặc quyết định xử lý",.5,"10 ngày làm việc"),(3,"Kiểm tra sau hoàn trong 05 năm",.4,"05 năm|5 năm")],
"""a) Thông báo tiếp nhận trong 03 ngày làm việc: chậm nhất 08/10/2026 (thứ Năm).
Hoàn trước trong 06 ngày làm việc kể từ ngày thông báo tiếp nhận: 09, 12, 13, 14, 15, 16/10, tức chậm nhất 16/10/2026.
b) Số hoàn được bù trừ với nợ thuế và tiền chậm nộp: 900 − 250 − 15 = 635.
c) Thu hồi 100; phạt khai sai 20% × 100 = 20; tiền chậm nộp 100 × 0,03% × 120 = 3,6. Tổng 123,6.
d) Hoàn trước, kiểm tra sau: áp dụng cho hồ sơ rủi ro thấp, giải quyết 06 ngày làm việc. Kiểm tra trước, hoàn sau: hồ sơ rủi ro hoặc thuộc diện phải kiểm tra, giải quyết 10 ngày làm việc từ khi có kết luận kiểm tra hoặc quyết định xử lý. Kiểm tra sau hoàn thực hiện trong 05 năm kể từ ngày ban hành quyết định hoàn.""",Q+"; "+P)

eq(80*.0003*2000,48)
E("qlt","Quyền của người nộp thuế khi kiểm tra; thời hiệu xử phạt",35,"""
Các tình huống độc lập:
1. Tháng 3/2026 Công ty I đã bị kiểm tra tại trụ sở theo kế hoạch về thuế GTGT. Tháng 9/2026 cơ quan thuế lại đưa vào kế hoạch kiểm tra cùng nội dung.
2. Công ty K có giao dịch liên kết, đoàn kiểm tra tại trụ sở đã làm việc 35 ngày và muốn kéo dài.
3. Năm 2027 cơ quan thuế phát hiện Công ty L khai sai thiếu 80 của kỳ thuế năm 2021, đã quá 5 năm kể từ ngày vi phạm; số ngày chậm nộp 2.000.
4. Công ty M khai theo đúng văn bản trả lời của cơ quan thuế, sau đó văn bản bị kết luận là hướng dẫn sai, thiếu thuế 50.
5. Hộ N chưa bao giờ đăng ký thuế, bị phát hiện trốn thuế từ 12 năm trước.""",
["Tình huống 1: việc kiểm tra lại có đúng không?","Tình huống 2: thời hạn kiểm tra tối đa? So với công ty không có giao dịch liên kết?","Tình huống 3: Công ty L bị xử lý thế nào? Tính số phải nộp.","Tình huống 4 và 5: xử lý thế nào?"],
[(0,"Không: tối đa 01 lần trong năm cùng nội dung theo kế hoạch",.5,"01 lần|1 lần|một lần"),(1,"Giao dịch liên kết: 40 ngày, gia hạn 40 ngày",.5,"40 ngày"),(1,"Không liên kết: 20 ngày, gia hạn 20 ngày",.4,"20 ngày"),(2,"Quá thời hiệu 05 năm: không phạt",.5,"thời hiệu"),(2,"Vẫn nộp thuế 80 và chậm nộp 48, tổng 128",.6,48,128),(3,"Công ty M: không bị phạt, không tính tiền chậm nộp, vẫn nộp đủ thuế 50",.5,"không tính tiền chậm nộp|không tính chậm nộp"),(3,"Hộ N: chưa đăng ký thuế nên truy thu toàn bộ thời gian trước đó",.5,"toàn bộ")],
"""a) Không đúng. Kiểm tra tại trụ sở theo kế hoạch cùng một nội dung không quá 01 lần trong 01 năm. Trường hợp kiểm tra đột xuất khi có dấu hiệu vi phạm thì không thuộc giới hạn này.
b) Có giao dịch liên kết: 40 ngày, gia hạn một lần không quá 40 ngày, nên còn được làm việc đến ngày thứ 40 và có thể gia hạn. Không có giao dịch liên kết: 20 ngày, gia hạn một lần 20 ngày.
c) Thời hiệu xử phạt khai sai, trốn thuế là 05 năm: đã hết, không bị phạt. Công ty L vẫn nộp đủ thuế thiếu và tiền chậm nộp trong thời hạn truy thu 10 năm: 80 + 80 × 0,03% × 2.000 = 80 + 48 = 128.
d) Công ty M làm theo văn bản hướng dẫn của cơ quan thuế: không bị phạt, không tính tiền chậm nộp; phải nộp số thuế 50 theo quy định đúng.
Hộ N không đăng ký thuế: truy thu toàn bộ thời gian trước đó, không giới hạn 10 năm.""",Q+"; "+P)

eq(6.5*1.1,7.15); eq(5.75*.9,5.175); eq(7.15+5.175+20+4.5,36.825)
E("qlt","Mức phạt chậm nộp hồ sơ với tình tiết tăng nặng, giảm nhẹ",35,"""
Các trường hợp độc lập (mức phạt trung bình khung, mỗi tình tiết tăng hoặc giảm 10% mức trung bình):
1. Công ty O nộp tờ khai chậm 4 ngày, có một tình tiết giảm nhẹ.
2. Công ty P nộp tờ khai chậm 45 ngày, có một tình tiết tăng nặng.
3. Hộ kinh doanh Q nộp tờ khai chậm 70 ngày, có một tình tiết giảm nhẹ.
4. Công ty R nộp tờ khai chậm 120 ngày, có số thuế phải nộp, đã tự nộp đủ thuế và tiền chậm nộp trước khi bị lập biên bản.
5. Công ty S chậm đăng ký thuế 50 ngày.""",
["Xác định hình thức, khung và mức phạt của từng trường hợp.","Tổng tiền phạt của các trường hợp bị phạt tiền.","Công ty R nếu chưa nộp thuế khi bị phát hiện thì xử lý thế nào?"],
[(0,"O: cảnh cáo",.4,"cảnh cáo"),(0,"P: khung 5–8, trung bình 6,5, tăng 10% thành 7,15",.6,6.5,7.15),(0,"Q: khung hộ 4–7,5, trung bình 5,75, giảm còn 5,175",.7,5.75,5.175),(0,"R: khung 15–25, mức 20",.6,20),(0,"S: khung 3–6, mức 4,5",.5,4.5),(1,"Tổng 36,825",.3,36.825),(2,"Xử lý như trốn thuế: phạt 1–3 lần số thuế",.5,"trốn thuế")],
"""a) 1. Chậm 1–5 ngày và có tình tiết giảm nhẹ: cảnh cáo.
2. Chậm 31–60 ngày: 5–8 triệu đồng; trung bình 6,5; tăng 10%: 6,5 × 1,1 = 7,15.
3. Chậm 61–90 ngày: tổ chức 8–15, hộ bằng một nửa 4–7,5; trung bình 5,75; giảm 10%: 5,175.
4. Chậm từ 91 ngày, có phát sinh thuế và đã tự nộp đủ trước khi lập biên bản: khung 15–25, mức trung bình 20.
5. Chậm đăng ký thuế 31–90 ngày: 3–6; mức trung bình 4,5.
b) Tổng = 7,15 + 5,175 + 20 + 4,5 = 36,825.
c) Chậm trên 90 ngày, có thuế phải nộp mà chưa nộp: xử lý về hành vi trốn thuế, phạt 1–3 lần số thuế trốn, nộp đủ thuế và tiền chậm nộp.""","Điều 5, 10, 13, 17 "+P)

assert d(2026,11,10)+dt.timedelta(45)==d(2026,12,25) and d(2027,3,1).weekday()==0 and d(2027,2,26).weekday()==4
eq((d(2026,12,20)-d(2026,11,21)).days,29); eq(round(50*.0003*29,3),.435)
E("qlt","Tạm ngừng kinh doanh, giải thể và bù trừ nộp thừa",35,"""
1. Công ty T tạm ngừng kinh doanh từ thứ Hai 01/3/2027 đến hết 30/6/2027, khai GTGT theo quý.
2. Công ty U có quyết định giải thể ngày 10/11/2026. Khi quyết toán: thuế TNDN nộp thừa 80; thuế GTGT tháng 10/2026 còn phải nộp 50, hạn 20/11/2026, đến 20/12/2026 mới xử lý bù trừ (tính tiền chậm nộp đến hết 19/12/2026).""",
["Công ty T phải thông báo tạm ngừng chậm nhất ngày nào?","Công ty T có phải nộp tờ khai GTGT quý 1, quý 2/2027 không?","Công ty U nộp hồ sơ quyết toán thuế chậm nhất ngày nào? Trước khi đóng mã số thuế phải làm gì?","Tính số tiền Công ty U được hoàn sau bù trừ."],
[(0,"Trước ít nhất 01 ngày làm việc: chậm nhất 26/02/2027",.5,"26/02/2027|26/2/2027"),(1,"Quý 1: vẫn nộp, vì có hoạt động tháng 1, 2",.4,"quý 1"),(1,"Quý 2: không phải nộp, ngừng trọn kỳ",.4,"quý 2","trọn"),(2,"45 ngày: chậm nhất 25/12/2026",.5,"25/12/2026"),(2,"Hoàn thành nghĩa vụ thuế, hóa đơn; hồ sơ chấm dứt mã số thuế trong 10 ngày làm việc",.4,"10 ngày làm việc"),(3,"Chậm nộp 50 × 0,03% × 29 = 0,435",.5,"29",.435),(3,"80 − 50 − 0,435 = 29,565",.5,29.565)],
"""a) Thông báo trước ít nhất 01 ngày làm việc. Ngày 01/3/2027 là thứ Hai nên chậm nhất là thứ Sáu 26/02/2027.
b) Quý 1: Công ty có hoạt động tháng 1 và tháng 2, vẫn phải nộp tờ khai quý 1. Quý 2: ngừng trọn kỳ, không phải nộp.
c) Trong 45 ngày kể từ ngày có quyết định giải thể: chậm nhất 25/12/2026. Trước khi đóng mã số thuế phải nộp đủ hồ sơ khai còn thiếu, thuế, tiền phạt, tiền chậm nộp, xử lý hóa đơn; hồ sơ chấm dứt hiệu lực mã số thuế nộp trong 10 ngày làm việc.
d) Tiền chậm nộp GTGT: từ 21/11 đến 19/12/2026 là 29 ngày: 50 × 0,03% × 29 = 0,435.
Bù trừ: 80 − 50 − 0,435 = 29,565, được đề nghị hoàn.""",Q)
