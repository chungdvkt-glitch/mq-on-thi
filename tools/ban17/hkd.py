L="NĐ 68/2026/NĐ-CP (sđ NĐ 141/2026/NĐ-CP); Luật Thuế TNCN 109/2025/QH15; NĐ 398/2026/NĐ-CP"
eq(22+15,37); eq(1500*.005*.7,5.25); eq(15*.7+12.5*.7,19.25)
E("hkd","Bẫy tìm lỗi: bảng tính thuế của hộ sai ở đâu",35,"""
Hộ ông Tâm năm 2026 bán vật liệu xây dựng 2.200 và nhận sửa chữa nhà không bao thầu vật liệu 300. Tỷ lệ GTGT | TNCN: hàng hóa 1% | 0,5%; dịch vụ 5% | 2%. Hộ chọn nộp TNCN theo tỷ lệ % doanh thu. Con trai ông tính như sau:
– GTGT = (2.500 − 1.000) × 1% = 15, giảm 30% còn 10,5.
– TNCN = 2.500 × 0,5% = 12,5, giảm 30% còn 8,75.
– Tổng 19,25.""",
["Chỉ ra các lỗi sai trong bảng tính.","Tính lại cho đúng theo cách trừ 01 tỷ có lợi nhất.","Hộ khai theo bảng sai thì thiếu bao nhiêu thuế GTGT, thừa hay thiếu bao nhiêu TNCN?"],
[(0,"GTGT phải tính trên toàn bộ doanh thu, không trừ 1 tỷ",.5,"toàn bộ"),(0,"Mỗi ngành áp tỷ lệ riêng, không áp 1% cho cả dịch vụ",.4,"từng ngành|mỗi ngành|tỷ lệ riêng"),(0,"GTGT không được giảm 30%",.4,"không được giảm|không giảm"),(0,"TNCN phải trừ 1 tỷ, chỉ tính phần vượt",.4,"vượt"),(1,"GTGT 22 + 15 = 37",.5,22,15,37),(1,"Trừ hết dịch vụ 300, trừ tiếp 700 hàng hóa; TNCN 1.500 × 0,5% = 7,5, giảm còn 5,25",.7,1500,7.5,5.25),(1,"Tổng 42,25",.2,42.25),(2,"Thiếu GTGT 26,5; thừa TNCN 3,5",.5,26.5,3.5)],
"""a) Bốn lỗi:
1. GTGT tính trên toàn bộ doanh thu khi đã vượt 01 tỷ, không trừ 1.000.
2. Từng ngành có tỷ lệ riêng: dịch vụ 5% GTGT và 2% TNCN, không áp chung 1% và 0,5%.
3. Giảm 30% chỉ áp dụng cho TNCN; GTGT không được giảm.
4. TNCN chỉ tính trên phần doanh thu vượt 01 tỷ, bảng tính lại lấy toàn bộ 2.500.
b) GTGT = 2.200 × 1% + 300 × 5% = 22 + 15 = 37.
TNCN: được chọn ngành để trừ 1.000. Trừ hết dịch vụ 300 (tỷ lệ 2%), trừ tiếp 700 vào hàng hóa. Còn tính thuế: hàng hóa 1.500 × 0,5% = 7,5; giảm 30% còn 5,25.
Tổng = 42,25.
c) GTGT thiếu 37 − 10,5 = 26,5. TNCN thừa 8,75 − 5,25 = 3,5.
CÂU THẦN CHÚ: GTGT "toàn bộ, không giảm"; TNCN "phần vượt, giảm 30%".""",L)

eq(600*.17*.7,71.4); eq(5000*.015*.7,52.5); eq(75/.17,441.1764705882); eq(300*.17*.7,35.7)
E("hkd","Cùng một hộ, năm 2026 và năm 2027 tính khác nhau",40,"""
Hộ bà Mai sản xuất đồ gỗ (GTGT 3%, TNCN 1,5%), doanh thu mỗi năm 6.000, chi phí hợp lệ mỗi năm 5.400. Giả định năm 2027 các quy định khác giữ nguyên, việc giảm 30% TNCN áp dụng cho cả 2026 và 2027 theo NĐ 398/2026.""",
["Năm 2026 hộ phải tính TNCN theo cách nào? Tính GTGT và TNCN.","Năm 2027 hộ có thêm lựa chọn gì? Tính và chọn cách có lợi.","Thu nhập (doanh thu trừ chi phí) bằng bao nhiêu thì hai cách bằng nhau? Nếu chi phí là 5.700 thì chọn cách nào?","Đã chọn phương pháp theo thu nhập thì phải ổn định bao lâu? Nêu một rủi ro khi chi phí thiếu hóa đơn."],
[(0,"Trên 3 tỷ: bắt buộc theo thu nhập, thuế suất 17%",.5,17),(0,"GTGT 6.000 × 3% = 180",.4,180),(0,"TNCN 600 × 17% = 102, giảm còn 71,4",.5,102,71.4),(1,"Từ 2027 doanh thu đến 10 tỷ được chọn tỷ lệ %",.5,"10 tỷ"),(1,"5.000 × 1,5% = 75, giảm còn 52,5; chọn tỷ lệ %",.6,75,52.5),(2,"75 / 17% = 441,176",.5,441.176),(2,"Chi phí 5.700: thu nhập 300, thuế 35,7, chọn theo thu nhập",.5,35.7),(3,"Ổn định 02 năm; chi phí thiếu hóa đơn bị loại, thuế tăng",.4,"02 năm|2 năm","hóa đơn")],
"""a) Doanh thu trên 3 đến 50 tỷ: năm 2026 bắt buộc tính theo thu nhập, thuế suất 17%.
GTGT = 6.000 × 3% = 180. TNCN = (6.000 − 5.400) × 17% = 102; doanh thu không quá 10 tỷ nên giảm 30%, còn 71,4.
b) Từ kỳ tính thuế 2027, hộ doanh thu đến 10 tỷ được chọn tính theo tỷ lệ % trên phần vượt 01 tỷ: (6.000 − 1.000) × 1,5% = 75; giảm 30% còn 52,5.
Theo thu nhập vẫn là 71,4. Chọn tỷ lệ %, tiết kiệm 18,9. GTGT không đổi: 180.
c) Bằng nhau khi thu nhập × 17% = 75, tức thu nhập = 441,176. Thu nhập thấp hơn mức này thì cách theo thu nhập có lợi.
Chi phí 5.700: thu nhập 300 × 17% = 51; giảm còn 35,7, thấp hơn 52,5 nên chọn theo thu nhập.
d) Phương pháp theo thu nhập ổn định 02 năm liên tục. Chi phí thiếu hóa đơn, chứng từ hoặc trả tiền mặt từ 5 triệu đồng bị loại, thu nhập và thuế tăng.""",L+"; Luật 33/2026/QH16")

eq(40+60+4.5,104.5); eq(34*.17,5.78)
E("hkd","Công ty mua hàng của hộ, cá nhân: lúc nào dùng bảng kê, lúc nào phải có hóa đơn",35,"""
Công ty X (khấu trừ GTGT, thuế suất TNDN 17%, có lãi) trong tháng 12/2026 mua:
1. Hàng của hộ An (doanh thu năm 800, dưới ngưỡng chịu thuế GTGT) 40: lập bảng kê, chuyển khoản.
2. Hàng của hộ Bình (doanh thu năm 3.000) 60: có hóa đơn bán hàng, chuyển khoản.
3. Hàng của hộ Bình 22: không có hóa đơn, Công ty tự lập bảng kê, chuyển khoản.
4. Hàng của hộ An 12 trong một ngày: lập bảng kê, trả tiền mặt; hộ An ở phường nội thành.
5. Rau của nông dân tự trồng 4,5 trong một ngày: lập bảng kê, trả tiền mặt.""",
["Xét từng khoản có được tính vào chi phí được trừ không.","Tính tổng được trừ, tổng bị loại và số thuế TNDN tăng thêm.","Công ty có được khấu trừ thuế GTGT đầu vào ở các khoản này không?","Hộ Bình có nghĩa vụ gì về hóa đơn? Không lập hóa đơn cho khoản 3 thì hộ bị xử lý thế nào (1 số)?"],
[(0,"Khoản 1: hộ dưới ngưỡng được lập bảng kê, được trừ 40",.4,40),(0,"Khoản 2: có hóa đơn bán hàng, được trừ 60",.3,60),(0,"Khoản 3: hộ trên 1 tỷ phải có hóa đơn, bảng kê không thay được: loại 22",.6,22),(0,"Khoản 4: từ 5 triệu trong ngày trả tiền mặt: loại 12",.4,12),(0,"Khoản 5: được trừ 4,5",.3,4.5),(1,"Được trừ 104,5; loại 34; thuế tăng 5,78",.5,104.5,34,5.78),(2,"Không: hóa đơn bán hàng và bảng kê không có thuế GTGT",.4,"không"),(3,"Doanh thu trên 1 tỷ: hóa đơn điện tử có mã hoặc từ máy tính tiền",.3,"máy tính tiền|có mã"),(3,"Không lập 1 số: tổ chức 1–2 triệu, hộ bằng một nửa, mức trung bình 0,75",.4,.75)],
"""a) 1. Hộ kinh doanh có doanh thu dưới ngưỡng chịu thuế GTGT: Công ty được lập bảng kê thu mua thay hóa đơn (NĐ 441/2026); đã chuyển khoản: được trừ 40.
2. Có hóa đơn bán hàng, chuyển khoản: được trừ 60.
3. Hộ Bình doanh thu trên 01 tỷ, bắt buộc lập hóa đơn điện tử. Bảng kê không thay được hóa đơn: loại 22.
4. Được lập bảng kê, nhưng giá trị mua trong ngày của một người từ 5 triệu đồng mà trả tiền mặt, người bán không ở địa bàn khó khăn: loại 12.
5. Nông sản của người trực tiếp sản xuất, dưới 5 triệu đồng/ngày: được trừ 4,5.
b) Được trừ = 40 + 60 + 4,5 = 104,5. Bị loại = 22 + 12 = 34. Thuế TNDN tăng = 34 × 17% = 5,78.
c) Không. Hộ nộp GTGT theo tỷ lệ % dùng hóa đơn bán hàng, không ghi thuế GTGT; bảng kê cũng không có thuế để khấu trừ.
d) Hộ Bình phải dùng hóa đơn điện tử có mã hoặc khởi tạo từ máy tính tiền. Không lập 1 số hóa đơn: khung của tổ chức 1–2 triệu đồng, hộ bằng một nửa là 0,5–1 triệu đồng, mức trung bình 0,75.""","Điểm b, c khoản 1 Điều 9 NĐ 320/2025/NĐ-CP (sđ NĐ 441/2026); NĐ 254/2026/NĐ-CP; NĐ 125/2020/NĐ-CP (VBHN 27/2026)")

E("hkd","Bẫy đúng hay sai: tám nhận định về hộ kinh doanh",30,"""
Cho biết mỗi nhận định sau đúng hay sai trong năm 2026 và giải thích ngắn gọn:
1. Hộ có doanh thu 900 triệu đồng/năm không phải làm gì với cơ quan thuế.
2. Hộ có doanh thu 1,2 tỷ đồng chỉ nộp GTGT trên 200 triệu đồng.
3. Hộ có hai cửa hàng thì mỗi cửa hàng được trừ 01 tỷ đồng khi tính TNCN.
4. Cho thuê nhà được chọn tính TNCN theo doanh thu trừ chi phí nếu có đủ hóa đơn.
5. Hộ có doanh thu 5 tỷ đồng vẫn phải nộp lệ phí môn bài.
6. Bán qua sàn có chức năng thanh toán thì chủ sàn khấu trừ, nộp thay thuế.
7. Hộ vượt 01 tỷ đồng từ quý 3 thì khai thuế từ quý 3.
8. Hộ có doanh thu 12 tỷ đồng được giảm 30% thuế TNCN năm 2026.""",
["Nhận định 1 đến 4.","Nhận định 5 đến 8.","Viết ba câu ghi nhớ để không nhầm giữa GTGT và TNCN của hộ kinh doanh."],
[(0,"1 sai: vẫn phải thông báo doanh thu, chậm nhất 31/01 năm sau",.4,"thông báo"),(0,"2 sai: GTGT tính trên toàn bộ 1,2 tỷ",.4,"toàn bộ"),(0,"3 sai: chỉ trừ một lần cho mọi địa điểm",.4,"một lần"),(0,"4 sai: cho thuê bất động sản chỉ tính 5% trên phần vượt",.4,"5%"),(1,"5 sai: lệ phí môn bài đã bỏ từ 01/01/2026",.4,"đã bỏ|bỏ từ|bãi bỏ"),(1,"6 đúng; 7 đúng",.4,"đúng"),(1,"8 sai: chỉ giảm khi doanh thu không quá 10 tỷ",.4,"10 tỷ"),(2,"Nêu được: GTGT toàn bộ, TNCN phần vượt, chỉ TNCN được giảm",.6,"toàn bộ","vượt","giảm")],
"""a) 1. Sai. Không phải nộp thuế nhưng vẫn phải thông báo doanh thu, chậm nhất 31/01 năm sau.
2. Sai. Khi vượt 01 tỷ, GTGT tính trên toàn bộ 1,2 tỷ đồng; chỉ TNCN tính trên phần vượt 200 triệu.
3. Sai. Mức trừ 01 tỷ chỉ tính một lần trong năm cho mọi ngành nghề, địa điểm.
4. Sai. Cho thuê bất động sản tính TNCN 5% trên phần vượt 01 tỷ, không có cách tính theo thu nhập.
b) 5. Sai. Lệ phí môn bài bỏ từ 01/01/2026.
6. Đúng. Sàn có chức năng đặt hàng và thanh toán phải khấu trừ, nộp thay GTGT và TNCN.
7. Đúng. Khai, nộp thuế từ quý phát sinh doanh thu lũy kế vượt 01 tỷ.
8. Sai. Chỉ giảm khi doanh thu của năm không quá 10 tỷ đồng.
c) – GTGT: dưới ngưỡng thì không, vượt ngưỡng thì tính toàn bộ doanh thu.
– TNCN: tính trên phần vượt 01 tỷ hoặc trên thu nhập, tùy mức doanh thu.
– Giảm 30% chỉ dành cho TNCN, không dành cho GTGT.""",L+"; Luật QLT 108/2025/QH15")
