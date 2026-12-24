L="Luật Thuế TTĐB 66/2025/QH15 (VBHN 111); NĐ 360/2025/NĐ-CP"
eq((400+200)*.35,210); eq(810*.1,81); eq(810/1.35*.35,210); eq(210-126,84); eq(81+50-81-36,14)
E("khac","Dạng đề thi: nhập khẩu rượu vang và bánh kẹo, bán một phần",45,"""
Tháng 11/2026 Công ty A (khấu trừ) có:
1. Nhập khẩu 1.000 chai rượu vang 12 độ, giá CIF 400; thuế nhập khẩu 50%, TTĐB 35%, GTGT 10%.
2. Nhập khẩu bánh kẹo, giá CIF 300; thuế nhập khẩu 20%, GTGT 10%.
3. Bán trong nước 600 chai rượu, giá chưa GTGT 1,35/chai; bán hết bánh kẹo, giá chưa GTGT 500.
Đã nộp đủ thuế ở khâu nhập khẩu. Đề cho GTGT bán ra 10%.""",
["Tính các loại thuế ở khâu nhập khẩu.","Tính TTĐB phải nộp ở khâu bán ra.","Tính GTGT phải nộp trong tháng.","Vì sao TTĐB chỉ khấu trừ theo 600 chai, còn GTGT khấu trừ cả 1.000 chai?"],
[(0,"Rượu: nhập khẩu 200; TTĐB 600 × 35% = 210; GTGT 810 × 10% = 81",.8,200,210,81),(0,"Bánh kẹo: nhập khẩu 60; GTGT 36",.4,60,36),(1,"Bán ra 810 / 1,35 = 600; TTĐB 210",.5,600,210),(1,"Khấu trừ 210 × 600 / 1.000 = 126; phải nộp 84",.6,126,84),(2,"Đầu ra 81 + 50 = 131; đầu vào 117; phải nộp 14",.6,131,117,14),(3,"TTĐB khấu trừ theo hàng đã bán; GTGT khấu trừ theo kỳ phát sinh, không phụ thuộc đã bán",.5,"đã bán","kỳ")],
"""a) Rượu vang: thuế nhập khẩu 400 × 50% = 200. TTĐB = (400 + 200) × 35% = 210. GTGT = (400 + 200 + 210) × 10% = 81.
Bánh kẹo: thuế nhập khẩu 60; GTGT = (300 + 60) × 10% = 36.
Tổng khâu nhập khẩu = 200 + 210 + 81 + 60 + 36 = 587.
b) Doanh thu rượu = 600 × 1,35 = 810. Giá tính TTĐB = 810 / (1 + 35%) = 600; TTĐB = 210.
TTĐB khâu nhập khẩu tương ứng 600 chai đã bán: 210 × 60% = 126. Phải nộp = 210 − 126 = 84. Phần 84 của 400 chai tồn chờ khấu trừ khi bán.
c) Đầu ra = 810 × 10% + 500 × 10% = 131. Đầu vào = 81 + 36 = 117. Phải nộp = 14.
d) TTĐB được khấu trừ tương ứng số hàng nhập khẩu đã bán ra và không vượt TTĐB tính ở khâu bán ra. GTGT đầu vào phát sinh kỳ nào thì khấu trừ kỳ đó, không phân biệt hàng đã bán hay còn tồn.""",L+"; Luật Thuế XNK 107/2016/QH13; Luật Thuế GTGT (VBHN 114)")

eq(100000*.0165/1.65*.65,650); eq(5000*.0033/1.65*.65,6.5); eq(3000*.0165/1.65*.65,19.5)
E("khac","Dạng đề thi: bia có cược vỏ chai, mua để xuất khẩu rồi bán trong nước",40,"""
Quý 4/2026 Nhà máy bia B và Công ty thương mại C (thuế suất TTĐB của bia 65%):
1. Nhà máy B bán trong nước 100.000 chai, giá chưa GTGT 16.500 đồng/chai (gồm cả vỏ).
2. B thu tiền cược vỏ 3.300 đồng/chai. Quyết toán cuối quý: 5.000 vỏ không thu hồi được, B giữ tiền cược (coi là khoản thu chưa GTGT, đã gồm TTĐB).
3. B trực tiếp xuất khẩu 20.000 chai.
4. Công ty C mua của B 10.000 chai theo hợp đồng để xuất khẩu (B chưa nộp TTĐB); thực tế xuất khẩu 7.000 chai, 3.000 chai bán trong nước giá chưa GTGT 16.500 đồng/chai.""",
["Tính TTĐB khoản 1. Có được trừ giá trị vỏ chai khỏi giá tính thuế không?","Tiền cược vỏ được xử lý thế nào? Tính TTĐB khoản 2.","Khoản 3 và phần 7.000 chai có chịu TTĐB không?","Ai nộp TTĐB cho 3.000 chai bán trong nước? Tính số thuế và tổng cộng."],
[(0,"16.500 / 1,65 = 10.000 đồng/chai; thuế 650 triệu đồng",.7,10000,650),(0,"Không được trừ giá trị vỏ chai",.4,"không"),(1,"Vỏ không thu hồi được phải đưa vào doanh thu tính TTĐB: 16,5; thuế 6,5",.7,16.5,6.5),(2,"Hàng xuất khẩu không chịu TTĐB",.4,"không chịu"),(3,"Công ty C nộp, vì mua để xuất khẩu nhưng bán trong nước",.5,"Công ty C"),(3,"3.000 × 10.000 × 65% = 19,5; tổng 676",.6,19.5,676)],
"""a) Giá tính TTĐB = 16.500 / (1 + 65%) = 10.000 đồng/chai. TTĐB = 100.000 × 10.000 × 65% = 650 triệu đồng. Giá tính thuế không loại trừ giá trị vỏ bao bì, vỏ chai.
b) Tiền cược của vỏ thu hồi được là khoản trả lại, không tính thuế. Tiền cược ứng với vỏ không thu hồi được phải đưa vào doanh thu tính TTĐB khi quyết toán quý: 5.000 × 3.300 = 16,5 triệu đồng; giá tính thuế 16,5 / 1,65 = 10; TTĐB = 6,5.
c) Hàng do cơ sở sản xuất trực tiếp xuất khẩu, và hàng bán cho cơ sở kinh doanh khác để xuất khẩu, thực tế đã xuất khẩu: không chịu TTĐB. Cả 20.000 chai và 7.000 chai không chịu thuế.
d) Cơ sở mua hàng để xuất khẩu nhưng tiêu thụ trong nước là người nộp thuế: Công ty C. TTĐB = 3.000 × 10.000 × 65% = 19,5 triệu đồng.
Tổng = 650 + 6,5 + 19,5 = 676 triệu đồng.
BẪY: cho rằng thương mại không bao giờ nộp TTĐB.""",L)

eq(22000*.93,20460); eq(20460/1.65,12400); eq(50000*.0124*.65,403); eq(50000*.012*.65,390); eq(10000*.012*.65,78)
E("khac","Bẫy giá tính TTĐB: bán cho công ty con và bán qua đại lý",35,"""
Nhà máy bia D (thuế suất TTĐB 65%, không có thuế BVMT), tháng 11/2026:
1. Bán 50.000 lon cho Công ty thương mại E là công ty con, giá chưa GTGT 19.800 đồng/lon. Cùng tháng, E bán ra bình quân 22.000 đồng/lon (chưa GTGT).
2. Giao 10.000 lon cho đại lý F bán đúng giá 19.800 đồng/lon (chưa GTGT), hoa hồng 5%; đại lý đã bán hết.""",
["Giá bán cho công ty con tối thiểu bằng bao nhiêu để làm căn cứ tính TTĐB?","Tính TTĐB khoản 1 và số thiếu nếu nhà máy khai theo giá 19.800.","Tính TTĐB khoản 2. Có được trừ hoa hồng không?","Công ty E bán lại có phải nộp TTĐB không? Luật đặt mức 7% để làm gì?"],
[(0,"Không thấp hơn 7% so với giá bán bình quân của E: 22.000 × 93% = 20.460",.6,20460),(1,"20.460 / 1,65 = 12.400; TTĐB 403 triệu đồng",.7,12400,403),(1,"Theo 19.800: 12.000, thuế 390; thiếu 13",.6,390,13),(2,"Không trừ hoa hồng: 10.000 × 12.000 × 65% = 78",.6,78),(3,"E không nộp, TTĐB chỉ thu một lần",.4,"một lần"),(3,"Chống chuyển giá: bán giá thấp cho công ty con để giảm thuế",.4,"chuyển giá|giá thấp")],
"""a) Bán cho cơ sở kinh doanh thương mại là công ty con thì giá làm căn cứ không được thấp hơn 7% so với giá bình quân công ty đó bán ra: 22.000 × (1 − 7%) = 20.460 đồng/lon. Giá 19.800 thấp hơn mức này.
b) Giá tính thuế = 20.460 / 1,65 = 12.400 đồng/lon. TTĐB = 50.000 × 12.400 × 65% = 403 triệu đồng.
Khai theo 19.800: giá tính thuế 12.000; TTĐB 390. Thiếu 13 triệu đồng.
c) Bán qua đại lý đúng giá: giá tính thuế là giá do cơ sở sản xuất quy định, chưa trừ hoa hồng. 19.800 / 1,65 = 12.000; TTĐB = 10.000 × 12.000 × 65% = 78 triệu đồng.
d) E là cơ sở thương mại mua đi bán lại nên không nộp TTĐB; thuế thu một lần ở khâu sản xuất.
Vì chỉ thu ở khâu sản xuất, nhà máy có thể hạ giá bán cho công ty con để giảm thuế. Mức 7% chặn cách chuyển giá này.""",L)

eq((24000-2000)/1.1,20000); eq(100000*20000*.1/1e6,200); eq(20000*1.1+4000,26000)
E("khac","Bẫy xăng dầu: tách BVMT, TTĐB, GTGT và mức thuế 2027",40,"""
Tháng 12/2026 Công ty G là doanh nghiệp đầu mối nhập khẩu, đã bán trong nước (đề giả định tính thuế trên giá bán, bỏ qua thuế đã nộp khâu nhập khẩu và số được khấu trừ):
1. 100.000 lít xăng, giá bán chưa GTGT 24.000 đồng/lít, đã gồm BVMT 2.000 đồng/lít và TTĐB 10%.
2. 50.000 lít dầu diesel, giá bán chưa GTGT 19.000 đồng/lít, đã gồm BVMT 1.000 đồng/lít.
Thuế suất GTGT đề cho 10%.""",
["Tính BVMT, TTĐB, GTGT của xăng.","Tính các loại thuế của dầu diesel. Vì sao diesel không có TTĐB?","Từ 01/01/2027 mức BVMT của xăng là 4.000 đồng/lít (đề cho). Giữ nguyên giá chưa thuế 20.000 đồng/lít thì giá bán chưa GTGT là bao nhiêu? GTGT của 100.000 lít thay đổi thế nào?","Cửa hàng bán lẻ mua xăng của Công ty G về bán có nộp BVMT, TTĐB không?"],
[(0,"BVMT 200 triệu đồng",.3,200),(0,"Giá tính TTĐB (24.000 − 2.000) / 1,1 = 20.000; TTĐB 200",.7,20000,200),(0,"GTGT 2.400 × 10% = 240",.4,240),(1,"BVMT 50; GTGT 950 × 10% = 95",.5,50,95),(1,"Diesel không thuộc đối tượng chịu TTĐB, chỉ xăng các loại",.3,"không thuộc|không chịu"),(2,"20.000 × 1,1 + 4.000 = 26.000",.6,26000),(2,"GTGT 260, tăng 20",.4,260),(3,"Không: hai thuế này thu một lần ở khâu sản xuất, nhập khẩu",.4,"một lần")],
"""a) BVMT = 100.000 × 2.000 đồng = 200 triệu đồng.
Phải trừ BVMT trước khi tách TTĐB: (24.000 − 2.000) / (1 + 10%) = 20.000 đồng/lít. TTĐB = 100.000 × 20.000 × 10% = 200 triệu đồng.
GTGT tính trên giá đã gồm cả BVMT và TTĐB: 2.400 × 10% = 240 triệu đồng.
b) BVMT = 50.000 × 1.000 đồng = 50 triệu đồng. GTGT = 50.000 × 19.000 × 10% = 95 triệu đồng. Dầu diesel không thuộc đối tượng chịu TTĐB; chỉ xăng các loại chịu.
c) Giá bán chưa GTGT = 20.000 + 2.000 (TTĐB) + 4.000 (BVMT) = 26.000 đồng/lít. GTGT = 100.000 × 26.000 × 10% = 260 triệu đồng, tăng 20 triệu dù giá gốc không đổi, vì GTGT tính chồng lên BVMT.
d) Không. BVMT và TTĐB thu một lần ở khâu sản xuất, nhập khẩu. Cửa hàng bán lẻ chỉ tính GTGT.
BẪY: lấy 24.000 / 1,1 mà quên trừ BVMT.
Lưu ý: mức BVMT xăng dầu năm 2027 có thể được điều chỉnh, xem lại trước kỳ thi.""",L+"; Luật Thuế BVMT 57/2010/QH12")
