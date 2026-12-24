L="Luật Thuế TNCN 109/2025/QH15 (VBHN 112); NĐ 253/2026/NĐ-CP"
eq(45*13-54-186-148.8-10,186.2); eq(6+66.2*.1,12.62); eq(12.62+3+10+50,75.62)
E("tncn","Dạng đề thi: tổng thuế TNCN cả năm của một cá nhân nhiều nguồn thu",45,"""
Ông Khải là cá nhân cư trú. Năm 2026 (áp dụng quy định của Luật Thuế TNCN 2025 cho mọi khoản):
1. Lương 45/tháng, thưởng Tết 45; bảo hiểm bắt buộc 4,5/tháng.
2. Cổ tức bằng tiền 60 (trước thuế).
3. Lãi tiết kiệm ngân hàng 35.
4. Trúng xổ số một vé, số tiền thực nhận sau khi đã khấu trừ thuế là 110.
5. Bán thửa đất ở giá 2.500; ông còn sở hữu một căn nhà khác.
6. Ủng hộ Quỹ Vì người nghèo 10, có chứng từ.
Gia đình: con 10 tuổi; con 20 tuổi học đại học, làm thêm 2,5/tháng; vợ 40 tuổi khỏe mạnh, nội trợ, không thu nhập; mẹ 70 tuổi có lương hưu 5/tháng. Người đủ điều kiện đã đăng ký cả năm. Công ty đã khấu trừ thuế tiền lương 15.""",
["Ai được tính là người phụ thuộc? Vì sao?","Tính thuế tiền lương khi quyết toán và số được hoàn hoặc nộp thêm.","Tính thuế các khoản 2 đến 5.","Tính tổng nghĩa vụ thuế năm. Ông Khải có được ủy quyền quyết toán không?"],
[(0,"Hai con được tính",.4,"con"),(0,"Vợ trong độ tuổi, có khả năng lao động: không; mẹ thu nhập trên 3 triệu: không",.5,"vợ","mẹ"),(1,"Giảm trừ gia cảnh 186 + 148,8",.4,186,148.8),(1,"Thu nhập tính thuế 585 − 54 − 334,8 − 10 = 186,2",.5,186.2),(1,"Thuế 6 + 6,62 = 12,62; hoàn 2,38",.5,12.62,2.38),(2,"Cổ tức 60 × 5% = 3; lãi tiết kiệm miễn",.4,3,"miễn"),(2,"Xổ số: giải thưởng trước thuế 120, thuế 10",.6,120,10),(2,"Đất: 2.500 × 2% = 50, không được miễn vì còn nhà khác",.4,50),(3,"Tổng 75,62",.3,75.62),(3,"Không, vì muốn trừ khoản từ thiện phải tự quyết toán",.3,"tự quyết toán")],
"""a) Con 10 tuổi: được. Con 20 tuổi đang học đại học, thu nhập bình quân không quá 3 triệu đồng/tháng: được.
Vợ trong độ tuổi lao động, có khả năng lao động: không, dù không có thu nhập. Mẹ hết tuổi lao động nhưng thu nhập 5 triệu đồng/tháng, vượt 3 triệu: không.
b) Thu nhập chịu thuế = 45 × 12 + 45 = 585. Bảo hiểm 54. Giảm trừ bản thân 186; hai con 2 × 74,4 = 148,8. Từ thiện 10.
Thu nhập tính thuế = 585 − 54 − 186 − 148,8 − 10 = 186,2.
Thuế = 120 × 5% + 66,2 × 10% = 6 + 6,62 = 12,62. Đã khấu trừ 15: được hoàn 2,38.
c) 2. 60 × 5% = 3.
3. Miễn thuế.
4. Gọi X là giải thưởng: X − (X − 20) × 10% = 110, nên 0,9X = 108, X = 120. Thuế = (120 − 20) × 10% = 10.
5. Không phải đất ở duy nhất: 2.500 × 2% = 50.
d) Tổng = 12,62 + 3 + 10 + 50 = 75,62.
Muốn giảm trừ khoản từ thiện thì cá nhân phải tự quyết toán, không ủy quyền cho Công ty.
BẪY: khoản 4 cho số thực nhận, phải quy ngược; lấy 110 − 20 là sai.""",L)

eq(6000*.01*.05,3); eq(6000*.025*.001,.15); eq(4000*.008*.05,1.6); eq((700-500-20)*.2,36); eq(3+.15+1.6+.032+40+16+36,96.782)
E("tncn","Bẫy cổ tức bằng cổ phiếu, nhà chung vợ chồng, vé số chung",40,"""
Từ tháng 7/2026, ông Long (cư trú) có:
1. Nhận cổ tức bằng 10.000 cổ phiếu, mệnh giá 10.000 đồng/cổ phiếu.
2. Tháng 9 bán 6.000 cổ phiếu này, giá 25.000 đồng/cổ phiếu.
3. Tháng 11 bán nốt 4.000 cổ phiếu, giá 8.000 đồng/cổ phiếu.
4. Ông Long và vợ bán căn nhà chung (mỗi người 50%), giá 4.000, đã có Giấy chứng nhận 3 năm. Ông Long còn đứng tên riêng một căn nhà khác; vợ không có nhà đất nào khác.
5. Ông Long và bạn mua chung một vé số, có giấy tờ chứng minh, trúng 200, chia đôi.
6. Chuyển nhượng phần vốn góp tại công ty TNHH: giá bán 700, giá vốn 500, chi phí hợp lý 20.""",
["Khi nhận cổ phiếu ở khoản 1 ông Long có phải nộp thuế ngay không?","Tính các loại thuế khi bán cổ phiếu ở khoản 2 và khoản 3.","Tính thuế khoản 4 của từng người, giải thích.","Tính thuế khoản 5 (cả hai người) và khoản 6. Nếu khoản 5 không có giấy tờ chứng minh mua chung thì sao?"],
[(0,"Chưa nộp khi nhận; nộp khi chuyển nhượng",.4,"chưa"),(1,"Bán 6.000: đầu tư vốn 6.000 × 10.000 đồng = 60, thuế 3",.6,60,3),(1,"Chuyển nhượng chứng khoán 150 × 0,1% = 0,15",.4,150,.15),(1,"Bán 4.000 dưới mệnh giá: tính theo giá thị trường 32, thuế 1,6 và 0,032",.6,32,1.6),(2,"Vợ được miễn vì chỉ có nhà này",.4,"miễn"),(2,"Ông Long: 2.000 × 2% = 40",.4,2000,40),(3,"Mỗi người (100 − 20) × 10% = 8",.4,8),(3,"Không chứng minh được: tính cho một người (200 − 20) × 10% = 18",.4,18),(3,"Vốn góp: (700 − 500 − 20) × 20% = 36",.4,36)],
"""a) Không. Nhận cổ tức bằng cổ phiếu chưa phải nộp thuế; khi chuyển nhượng mới nộp thuế đầu tư vốn cùng với thuế chuyển nhượng chứng khoán.
b) Bán 6.000 cổ phiếu:
– Đầu tư vốn: 6.000 × 10.000 đồng (mệnh giá) = 60; thuế 5% = 3.
– Chuyển nhượng: 6.000 × 25.000 đồng = 150; thuế 0,1% = 0,15.
Bán 4.000 cổ phiếu giá thấp hơn mệnh giá: đầu tư vốn tính theo giá thị trường 4.000 × 8.000 đồng = 32; thuế 5% = 1,6. Chuyển nhượng: 32 × 0,1% = 0,032.
c) Nhà chung sở hữu: chỉ người chưa có nhà, đất ở nơi khác được miễn. Vợ được miễn phần 2.000. Ông Long còn nhà khác: 2.000 × 2% = 40.
d) Vé số chung có căn cứ pháp lý: chia cho từng người, mỗi người (100 − 20) × 10% = 8, hai người 16. Không chứng minh được thì tính cho một người: (200 − 20) × 10% = 18.
Phần vốn góp: (700 − 500 − 20) × 20% = 36. Tính trên lãi, khác chứng khoán tính 0,1% trên giá bán.""","Điều 19, 52, 58 NĐ 253/2026/NĐ-CP; Luật Thuế TNCN 109/2025/QH15 (VBHN 112)")

eq(14.3*.1-.5,.93); eq((40+15)*12+18-48-186-74.4,369.6); eq(6+24+9.6*.2,31.92); eq(.93*12+12+1.8,24.96)
E("tncn","Dạng đề thi: hai hợp đồng lao động và thu nhập vãng lai",40,"""
Bà Lan là cá nhân cư trú, có 1 con nhỏ đã đăng ký cả năm 2026:
– Công ty A: hợp đồng không xác định thời hạn, thu nhập chịu thuế 40/tháng, bảo hiểm bắt buộc 4/tháng; đăng ký giảm trừ gia cảnh tại đây.
– Công ty B: hợp đồng lao động 12 tháng, thu nhập chịu thuế 15/tháng, không đóng bảo hiểm.
– Trung tâm C: không hợp đồng lao động, 3 lần giảng bài, mỗi lần 6.
Các nơi trả đều khấu trừ đúng quy định.""",
["Tính số thuế từng nơi khấu trừ hằng tháng và cả năm.","Tính thuế cả năm khi quyết toán, số nộp thêm hoặc được hoàn.","Vì sao khấu trừ đúng mà cuối năm vẫn có chênh lệch? Bà Lan có được ủy quyền cho Công ty A quyết toán không?"],
[(0,"A: 40 − 4 − 15,5 − 6,2 = 14,3; thuế 0,93/tháng, 11,16/năm",.7,14.3,.93,11.16),(0,"B: hợp đồng từ 3 tháng nên theo biểu lũy tiến: 15 × 10% − 0,5 = 1/tháng, 12/năm",.7,1,12),(0,"C: 6 × 10% = 0,6/lần, tổng 1,8",.4,1.8),(1,"Thu nhập chịu thuế cả năm 678",.3,678),(1,"Thu nhập tính thuế 369,6",.5,369.6),(1,"Thuế 6 + 24 + 1,92 = 31,92",.4,31.92),(1,"Đã khấu trừ 24,96; nộp thêm 6,96",.4,24.96,6.96),(2,"Mỗi nơi tính lũy tiến riêng từ bậc thấp nhất, cộng cả năm lên bậc cao hơn",.4,"bậc"),(2,"Không được ủy quyền vì có hợp đồng từ 3 tháng ở hai nơi",.4,"hai nơi|2 nơi|hai hợp đồng")],
"""a) Công ty A: thu nhập tính thuế 40 − 4 − 15,5 − 6,2 = 14,3; thuế = 14,3 × 10% − 0,5 = 0,93; cả năm 11,16.
Công ty B: hợp đồng từ 3 tháng trở lên thì khấu trừ theo biểu lũy tiến, không phải 10%. Giảm trừ gia cảnh đã tính ở A nên B không tính nữa: 15 × 10% − 0,5 = 1; cả năm 12.
Trung tâm C: mỗi lần 6, từ 5 triệu đồng: 6 × 10% = 0,6; ba lần 1,8.
Tổng đã khấu trừ = 11,16 + 12 + 1,8 = 24,96.
b) Thu nhập chịu thuế = 40 × 12 + 15 × 12 + 18 = 678.
Thu nhập tính thuế = 678 − 48 − 186 − 74,4 = 369,6.
Thuế theo biểu năm: 120 × 5% + 240 × 10% + 9,6 × 20% = 6 + 24 + 1,92 = 31,92.
Nộp thêm = 31,92 − 24,96 = 6,96.
c) Mỗi nơi trả tính thuế từ bậc 5% trên phần thu nhập riêng; khi gộp cả năm, phần thu nhập đó rơi vào bậc cao hơn.
Bà Lan có hợp đồng từ 3 tháng ở hai nơi nên phải tự quyết toán, hạn cuối tháng thứ 4 năm sau (30/4/2027 là ngày nghỉ lễ, lùi sang ngày làm việc tiếp theo).
BẪY: Công ty B khấu trừ 10% × 15 = 1,5 là sai.""","Điều 48, 50, 51 NĐ 253/2026/NĐ-CP; Luật Thuế TNCN 109/2025/QH15 (VBHN 112)")

eq(360+18+5+48+5,436); eq(360+3.6+3+48+50,464.6); eq(464.6-36-186-36,206.6); eq(6+86.6*.1,14.66)
E("tncn","Bẫy hai sắc thuế: cùng một khoản chi, TNDN và TNCN tính khác nhau",40,"""
Năm 2026 Công ty D (khấu trừ GTGT) chi cho ông Hùng, trưởng phòng, cá nhân cư trú, không có người phụ thuộc (áp dụng quy định mới cho cả năm):
1. Lương theo hợp đồng 30/tháng.
2. Tiền ăn ca bằng tiền theo quy chế 1,5/tháng.
3. Trang phục bằng tiền 8/năm.
4. Đóng quỹ hưu trí tự nguyện cho ông Hùng 4/tháng, ghi trong hợp đồng lao động.
5. Thưởng đột xuất 50, không ghi trong hợp đồng hay quy chế nào.
6. Tiền mừng cưới 5 theo quy chế phúc lợi (tổng phúc lợi của Công ty chưa vượt mức).
Bảo hiểm bắt buộc trừ vào lương ông Hùng 36/năm.""",
["Phần nào được tính vào chi phí được trừ của Công ty? Tính tổng.","Phần nào tính vào thu nhập chịu thuế TNCN của ông Hùng? Tính tổng.","Tính thuế TNCN cả năm.","Khoản 5 Công ty không được trừ khi tính TNDN thì ông Hùng có phải chịu TNCN không?"],
[(0,"Lương 360; ăn ca theo quy chế 18",.3,360,18),(0,"Trang phục tối đa 5; hưu trí 48 (trong mức 5/tháng); mừng cưới 5",.5,48,5),(0,"Thưởng 50 không được trừ; tổng 436",.4,436),(1,"Ăn ca phần vượt 1,2: 0,3 × 12 = 3,6",.4,3.6),(1,"Trang phục vượt 5: 3; hưu trí 48; thưởng 50; mừng cưới không tính",.5,3,48,50),(1,"Tổng 464,6",.3,464.6),(2,"Giảm trừ hưu trí tối đa 3/tháng = 36",.4,36),(2,"Thu nhập tính thuế 206,6; thuế 14,66",.5,206.6,14.66),(3,"Vẫn chịu: hai sắc thuế độc lập",.4,"vẫn")],
"""a) TNDN: lương 360; ăn ca 18 (có quy chế); trang phục bằng tiền tối đa 5; hưu trí tự nguyện 48 (mức trần 5/tháng/người); mừng cưới 5 thuộc phúc lợi. Thưởng 50 không có trong hồ sơ nào: không được trừ.
Tổng được trừ = 360 + 18 + 5 + 48 + 5 = 436.
b) TNCN: lương 360; ăn ca phần vượt 1,2/tháng: 0,3 × 12 = 3,6; trang phục phần vượt 5: 3; hưu trí tự nguyện Công ty đóng: 48; thưởng 50; mừng cưới theo quy chế: không tính.
Tổng = 360 + 3,6 + 3 + 48 + 50 = 464,6.
c) Giảm trừ: bảo hiểm bắt buộc 36; bản thân 186; hưu trí tự nguyện tối đa 3/tháng: 36.
Thu nhập tính thuế = 464,6 − 36 − 186 − 36 = 206,6.
Thuế = 6 + 86,6 × 10% = 14,66.
d) Vẫn chịu. Khoản không được trừ ở Công ty vẫn là thu nhập ông Hùng nhận được.
GHI NHỚ CẶP SỐ: ăn ca – TNCN 1,2/tháng, TNDN theo quy chế; hưu trí – TNCN trừ 3/tháng, TNDN 5/tháng; trang phục bằng tiền – cả hai 5/năm.""","Điều 8, 49 NĐ 253/2026/NĐ-CP; Điều 9, 10 NĐ 320/2025/NĐ-CP (VBHN 74/2026)")
