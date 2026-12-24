import datetime as dt
D=dt.date
assert D(2026,6,20).weekday()==5 and D(2026,9,30).weekday()==2
eq((D(2026,9,30)-D(2026,6,23)).days,99); eq(50*.0003*99,1.485)
L="Luật QLT 108/2025/QH15; NĐ 252/2026/NĐ-CP; NĐ 125/2020/NĐ-CP (VBHN 27/2026)"
E("qlt","Dạng đề thi: khai bổ sung, lúc nào phát sinh tiền chậm nộp",35,"""
Công ty A khai GTGT theo tháng, ngày 30/9/2026 rà soát và nộp hồ sơ khai bổ sung (chưa có quyết định kiểm tra), nộp đủ tiền cùng ngày:
1. Tháng 3/2026: tờ khai cũ còn được khấu trừ 100; bỏ sót thuế đầu ra 60.
2. Tháng 4/2026: tờ khai cũ phải nộp 90, đã nộp; khai trùng thuế đầu ra 40.
3. Tháng 5/2026: tờ khai cũ phải nộp 80, đã nộp đúng hạn; bỏ sót thuế đầu ra 50. Ngày 20/6/2026 là thứ Bảy.""",
["Từng tháng, sau khi khai bổ sung thì kết quả thuế thay đổi thế nào?","Tháng nào phát sinh tiền chậm nộp? Tính số ngày và số tiền.","Khoản nộp thừa được xử lý ra sao?","Nếu cơ quan thuế công bố quyết định kiểm tra rồi mới phát hiện khoản 3 (kết luận khai sai) thì Công ty chịu thêm gì?"],
[(0,"Tháng 3: còn được khấu trừ 40, không phải nộp",.5,40),(0,"Tháng 4: phải nộp 50, nộp thừa 40",.4,50,40),(0,"Tháng 5: phải nộp 130, thiếu 50",.4,130,50),(1,"Chỉ tháng 5; hạn lùi sang 22/6/2026",.5,"22/6"),(1,"Từ 23/6 đến 29/9 là 99 ngày",.4,"99"),(1,"50 × 0,03% × 99 = 1,485",.4,1.485),(2,"Bù trừ nợ hoặc kỳ sau, đề nghị hoàn; thời hạn 10 năm",.4,"bù trừ","hoàn"),(3,"Phạt 20% × 50 = 10",.4,10)],
"""a) Tháng 3: còn được khấu trừ 100 − 60 = 40. Không phát sinh số phải nộp, chỉ giảm số chuyển kỳ sau.
Tháng 4: phải nộp đúng = 90 − 40 = 50; đã nộp 90 nên nộp thừa 40.
Tháng 5: phải nộp đúng = 80 + 50 = 130; thiếu 50.
b) Tháng 3 không phát sinh chậm nộp vì không thiếu thuế phải nộp ở kỳ đó (đề giả định các kỳ sau vẫn còn số được khấu trừ).
Tháng 5: hạn 20/6/2026 là thứ Bảy, lùi sang thứ Hai 22/6/2026. Số ngày chậm tính từ 23/6 đến ngày liền trước ngày nộp là 29/9: 8 + 31 + 31 + 29 = 99 ngày. Tiền chậm nộp = 50 × 0,03% × 99 = 1,485.
c) Nộp thừa 40: bù trừ với khoản còn nợ (có thể bù với phần thiếu tháng 5), bù trừ kỳ sau hoặc đề nghị hoàn; quá 10 năm không đề nghị thì không được hoàn.
d) Thêm tiền phạt 20% số thuế thiếu: 50 × 20% = 10, ngoài 50 tiền thuế và tiền chậm nộp.
BẪY: tính cả ngày nộp tiền vào số ngày chậm; tính từ 21/6 mà quên lùi hạn.""",L)

eq(6.5*1.1,7.15)
E("qlt","Bẫy mức phạt: khi nào hộ kinh doanh bằng một nửa, khi nào không",30,"""
Công ty B và hộ kinh doanh Hòa cùng có các vi phạm giống nhau (phạt theo mức trung bình khung, không có tình tiết tăng nặng, giảm nhẹ):
1. Nộp hồ sơ khai thuế chậm 45 ngày.
2. Không lập hóa đơn khi bán hàng, 1 số.
3. Khai sai dẫn đến thiếu thuế 100.
4. Trốn thuế 40, quyết định áp dụng mức 1,5 lần.""",
["Tính tiền phạt của Công ty B.","Tính tiền phạt của hộ Hòa.","Vì sao khoản 3, 4 hai bên bị phạt như nhau?","Nếu ở khoản 1 Công ty B có một tình tiết tăng nặng thì phạt bao nhiêu? Ngoài tiền phạt còn phải nộp gì ở khoản 3?"],
[(0,"Chậm 45 ngày: khung 5–8, mức 6,5",.4,6.5),(0,"Không lập 1 số: khung 1–2, mức 1,5",.3,1.5),(0,"Khai sai 20; trốn thuế 60; tổng 88",.5,20,60,88),(1,"Hộ: 3,25 và 0,75",.5,3.25,.75),(1,"Khai sai 20, trốn thuế 60; tổng 84",.5,84),(2,"Phạt theo tỷ lệ % hoặc số lần thuế không chia đôi",.5,"không chia đôi|không giảm một nửa|như nhau"),(3,"6,5 + 10% = 7,15",.3,7.15),(3,"Nộp đủ thuế thiếu và tiền chậm nộp",.3,"chậm nộp")],
"""a) 1. Chậm 31–60 ngày: khung tổ chức 5–8 triệu đồng, trung bình 6,5.
2. Không lập hóa đơn 1 số: 1–2 triệu đồng, trung bình 1,5.
3. Khai sai: 20% × 100 = 20.
4. Trốn thuế: 40 × 1,5 = 60.
Tổng = 6,5 + 1,5 + 20 + 60 = 88.
b) Mức tiền phạt cố định của hộ, cá nhân bằng một nửa tổ chức: 3,25 và 0,75.
Khai sai 20 và trốn thuế 60 giữ nguyên. Tổng = 3,25 + 0,75 + 20 + 60 = 84.
c) Quy tắc một nửa chỉ áp dụng cho mức phạt bằng số tiền cố định theo khung. Phạt theo tỷ lệ % số thuế thiếu hoặc số lần số thuế trốn thì tổ chức, cá nhân như nhau.
d) Mỗi tình tiết tăng nặng cộng 10% mức trung bình: 6,5 × 1,1 = 7,15.
Khoản 3 còn phải nộp đủ 100 tiền thuế thiếu và tiền chậm nộp 0,03%/ngày.""",L)

eq(sum(range(100,1300,100)),7800); eq(7800*.0003*30,70.2); eq(500*.18,90)
E("qlt","Dạng tình huống: nộp dần nợ thuế và xin dùng hóa đơn từng lần",35,"""
Công ty C nợ thuế 1.200 đã quá hạn trên 90 ngày, đang bị cưỡng chế ngừng sử dụng hóa đơn. Công ty muốn:
– Nộp dần: chia đều 12 lần, mỗi lần 100, nộp vào cuối mỗi tháng (đề giả định mỗi tháng 30 ngày). Chỉ tính tiền chậm nộp trong 12 tháng nộp dần.
– Trong khi chờ, xin dùng hóa đơn từng lần cho lô hàng có giá trị thanh toán 500.""",
["Điều kiện và thời gian tối đa được nộp dần?","Trong thời gian nộp dần có phải tính tiền chậm nộp không? Tính tổng số.","Xin hóa đơn từng lần thì phải nộp ngay ít nhất bao nhiêu?","Người đại diện theo pháp luật có thể bị tạm hoãn xuất cảnh không? Nêu ngưỡng."],
[(0,"Có bảo lãnh của tổ chức tín dụng",.4,"bảo lãnh"),(0,"Tối đa 12 tháng",.3,"12 tháng"),(1,"Vẫn tính 0,03%/ngày trên số còn nợ",.4,"vẫn"),(1,"Tổng dư nợ các tháng 7.800",.5,7800),(1,"7.800 × 0,03% × 30 = 70,2",.5,70.2),(2,"500 × 18% = 90",.5,90),(3,"Nợ từ 500 triệu và quá hạn từ 120 ngày",.6,500,120)],
"""a) Phải có bảo lãnh thanh toán của tổ chức tín dụng cho số tiền nợ; thời gian nộp dần không quá 12 tháng.
b) Vẫn tính tiền chậm nộp 0,03%/ngày trên số còn nợ. Số nợ trong từng tháng lần lượt là 1.200; 1.100; …; 100. Tổng = (1.200 + 100) × 12 / 2 = 7.800.
Tiền chậm nộp = 7.800 × 0,03% × 30 = 70,2.
c) Đang bị cưỡng chế ngừng sử dụng hóa đơn mà xin dùng từng lần thì nộp ngay ít nhất 18% giá trị thanh toán trên hóa đơn: 500 × 18% = 90.
d) Có thể. Người đại diện theo pháp luật của doanh nghiệp bị tạm hoãn khi doanh nghiệp nợ từ 500 triệu đồng và quá hạn từ 120 ngày. Công ty nợ 1.200, nếu quá hạn đủ 120 ngày thì thuộc diện này.
BẪY: 90 ngày là mốc cưỡng chế, 120 ngày là mốc tạm hoãn xuất cảnh.""",L)

E("qlt","Bẫy đúng hay sai: tám nhận định dễ nhầm về quản lý thuế",30,"""
Cho biết mỗi nhận định đúng hay sai và giải thích ngắn gọn:
1. Kỳ tính thuế không phát sinh thuế phải nộp thì không cần nộp tờ khai.
2. Đại lý thuế làm sai thì người nộp thuế không phải chịu trách nhiệm với cơ quan thuế về số thuế thiếu.
3. Hết thời hiệu xử phạt thì cũng không phải nộp số thuế thiếu.
4. Khai bổ sung sau khi công bố quyết định kiểm tra vẫn được miễn phạt.
5. Hạn quyết toán thuế TNDN và hạn cá nhân tự quyết toán TNCN là như nhau.
6. Nộp thừa thuế thì được bù trừ hoặc hoàn, nhưng quá 10 năm không đề nghị thì mất.
7. Tạm ngừng kinh doanh trọn quý thì không phải nộp hồ sơ khai thuế của quý đó.
8. Tiền chậm nộp là 0,03%/ngày và tính cả ngày nộp tiền.""",
["Nhận định 1 đến 4.","Nhận định 5 đến 8.","Phân biệt thời hiệu xử phạt và thời hạn truy thu thuế."],
[(0,"1 sai: vẫn phải nộp hồ sơ khai, trừ trường hợp được miễn nộp",.4,"vẫn"),(0,"2 sai: người nộp thuế vẫn chịu trách nhiệm nộp thuế thiếu, sau đó xử lý với đại lý theo hợp đồng",.4,"hợp đồng"),(0,"3 sai: hết thời hiệu phạt vẫn bị truy thu",.4,"truy thu"),(0,"4 sai: chỉ không bị phạt nếu khai trước khi công bố quyết định",.4,"trước khi"),(1,"5 sai: tháng thứ 3 và tháng thứ 4",.4,"tháng thứ 3","tháng thứ 4"),(1,"6 đúng; 7 đúng",.4,"đúng"),(1,"8 sai: tính đến ngày liền trước ngày nộp",.4,"liền trước"),(2,"Phạt: 02 năm thủ tục, hóa đơn; 05 năm khai sai, trốn thuế. Truy thu 10 năm",.6,"5 năm|05 năm","10 năm")],
"""a) 1. Sai. Không phát sinh thuế vẫn phải nộp hồ sơ khai đúng hạn, trừ trường hợp pháp luật quy định không phải nộp.
2. Sai. Người nộp thuế vẫn phải nộp đủ số thuế thiếu; đại lý thuế chịu trách nhiệm theo hợp đồng và quy định pháp luật.
3. Sai. Hết thời hiệu thì không phạt nhưng vẫn phải nộp thuế thiếu, tiền chậm nộp trong thời hạn truy thu.
4. Sai. Chỉ khi khai bổ sung và nộp đủ trước khi công bố quyết định thanh tra, kiểm tra mới không bị phạt khai sai.
b) 5. Sai. Quyết toán TNDN: cuối tháng thứ 3; cá nhân tự quyết toán TNCN: cuối tháng thứ 4.
6. Đúng.
7. Đúng. Tạm ngừng trọn kỳ (tháng, quý, năm) thì không phải nộp hồ sơ khai của kỳ đó; tạm ngừng không trọn kỳ thì vẫn phải nộp.
8. Sai. Tính từ ngày sau hạn nộp đến ngày liền trước ngày nộp tiền.
c) Thời hiệu xử phạt: thủ tục thuế, hóa đơn 02 năm; khai sai thiếu thuế, trốn thuế 05 năm. Truy thu thuế: 10 năm trở về trước kể từ ngày phát hiện; không đăng ký thuế thì truy thu toàn bộ thời gian.""",L)
