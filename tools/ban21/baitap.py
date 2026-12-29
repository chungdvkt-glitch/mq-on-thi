# Bài tính Buổi 4, 5, 6: mỗi mẫu 4 bộ số. Đề ghi triệu đồng, đáp số nhập bằng đồng.
exec(compile("".join(open(os.path.join(H,"..","ban19","baitap.py"),encoding="utf-8").readlines()[1:11]),"ham","exec"))
T4,T5,T6="Buổi 4: ","Buổi 5: ","Buổi 6: "
BIG="Tổng doanh thu mỗi năm trên 50 tỷ đồng."
for i,(ud,tm,bd) in enumerate([(3000,1200,700),(5000,900,1400),(2000,1600,600),(4500,1000,1000)],1):
    c=max(0,tm-bd); l=max(0,bd-tm)
    X(1,i,T4+"Bù trừ lỗ bất động sản",f"""Năm 2026 công ty có ba hoạt động hạch toán riêng (triệu đồng): sản xuất đang hưởng thuế suất 10% lãi {f(ud)}; thương mại không ưu đãi lãi {f(tm)}; chuyển nhượng bất động sản lỗ {f(bd)}. {BIG} Không có lỗ năm trước.
Yêu cầu: thu nhập thương mại sau bù trừ, lỗ bất động sản còn chuyển sang năm sau, thuế TNDN từng hoạt động và tổng cộng.""",
    [("Thu nhập thương mại sau bù trừ",c),("Lỗ bất động sản chuyển năm sau",l),("Thuế hoạt động sản xuất",ud*.1),("Thuế hoạt động thương mại",c*.2),("Tổng thuế TNDN",ud*.1+c*.2)],
    f"• Lỗ bất động sản không được bù vào sản xuất đang ưu đãi, chỉ bù vào thương mại: {f(tm)} − {f(min(tm,bd))} = {f(c)}; lỗ còn lại {f(l)}.\n• Sản xuất: {f(ud)} × 10% = {f(ud*.1)}. Thương mại: {f(c)} × 20% = {f(c*.2)}.\n• Tổng {f(ud*.1+c*.2)} triệu.",f"Khoản 2, 3 Điều 6 {D}")
for i,(s,cc,ha,dt,gia,bh) in enumerate([(60000,12000,96000,8000,5,2000),(100000,20000,240000,15000,6,4500),(40000,8000,80000,6000,5.5,1500),(80000,16000,128000,10000,4,1000)],1):
    dg=ha/(s-cc); gv=dg*dt; r=gia*dt; t=r-gv-bh
    X(2,i,T4+"Phân bổ chi phí hạ tầng dự án đất nền",f"""Dự án có tổng diện tích được giao {f(s)} m2, trong đó đất công cộng {f(cc)} m2. Tổng chi phí tiền sử dụng đất và hạ tầng phân bổ theo diện tích {f(ha)} triệu đồng. Năm 2026 bàn giao {f(dt)} m2, giá hợp đồng {f(gia)} triệu đồng/m2 chưa GTGT (cao hơn bảng giá đất); chi phí bán hàng {f(bh)} triệu đồng.
Yêu cầu: chi phí phân bổ cho diện tích đã bàn giao, thu nhập chịu thuế, thuế TNDN.""",
    [("Chi phí phân bổ",gv),("Thu nhập chịu thuế",t),("Thuế TNDN",t*.2)],
    f"• Diện tích phân bổ: {f(s)} − {f(cc)} = {f(s-cc)} m2.\n• {f(ha)} / {f(s-cc)} = {f(dg)} triệu/m2; × {f(dt)} = {f(gv)}.\n• Doanh thu {f(r)}; thu nhập {f(r)} − {f(gv)} − {f(bh)} = {f(t)}.\n• Thuế 20%: {f(t*.2)} triệu.",f"Khoản 3 Điều 17 {D}")
for i,(a,vat,tq,dt,cp) in enumerate([(22000,2000,600,50000,38000),(16500,1500,400,30000,24000),(33000,3000,900,80000,65000),(11000,1000,250,18000,17500)],1):
    n=a-vat; p=n*.01; t=(dt-cp-tq)*.2
    X(3,i,T4+"Tạm nộp 1% và quyết toán khi bàn giao",f"""Năm 2025 công ty bất động sản thu tiền theo tiến độ {f(a)} triệu đồng, đã gồm thuế GTGT {f(vat)}, chưa xác định được chi phí tương ứng; chi hoa hồng môi giới {f(tq)}. Năm 2026 bàn giao toàn bộ, doanh thu chưa GTGT {f(dt)}, giá vốn và chi phí được trừ của năm 2026 là {f(cp)} (chưa gồm khoản môi giới năm 2025).
Yêu cầu: thuế tạm nộp năm 2025; thuế phải nộp khi quyết toán; số còn phải nộp (nộp thừa ghi số âm).""",
    [("Thuế tạm nộp năm 2025",p),("Thuế TNDN khi quyết toán",t),("Còn phải nộp",t-p)],
    f"• Tạm nộp 1% trên số thu không gồm GTGT: {f(n)} × 1% = {f(p)}.\n• Môi giới năm 2025 được trừ vào năm bàn giao: ({f(dt)} − {f(cp)} − {f(tq)}) × 20% = {f(t)}.\n• {f(t)} − {f(p)} = {f(t-p)} triệu"+(" (nộp thừa, được bù trừ kỳ sau hoặc hoàn)." if t<p else "."),f"Điểm c khoản 1 Điều 17 {D}")
for i,(l1,l2,tl,tn) in enumerate([(800,500,40,450),(1200,600,25,600),(1000,700,35,500),(600,900,50,900)],1):
    a=l1*tl/100; b=l2*tl/100; con=max(0,a+b-tn); tt=max(0,tn-a-b)
    X(4,i,T4+"Phân bổ lỗ khi tách doanh nghiệp",f"""Một công ty còn lỗ chưa chuyển năm 2023 là {f(l1)}, năm 2024 là {f(l2)} (triệu đồng). Đầu năm 2026 tách ra công ty mới nhận {tl}% vốn chủ sở hữu. Năm 2026 công ty mới có thu nhập trước chuyển lỗ {f(tn)}, thuế suất 20%.
Yêu cầu: lỗ từng năm công ty mới được nhận; lỗ còn chuyển sang năm 2027; thuế TNDN năm 2026; năm cuối được chuyển lỗ của năm 2023.""",
    [("Lỗ năm 2023 được nhận",a),("Lỗ năm 2024 được nhận",b),("Lỗ còn chuyển sang năm 2027",con),("Thuế TNDN năm 2026",tt*.2),("Năm cuối chuyển lỗ năm 2023",2028,"năm")],
    f"• Theo tỷ lệ vốn: {f(l1)} × {tl}% = {f(a)}; {f(l2)} × {tl}% = {f(b)}.\n• Năm 2026 chuyển {f(min(tn,a+b))}; còn lỗ {f(con)}; thu nhập tính thuế {f(tt)}; thuế {f(tt*.2)}.\n• Lỗ 2023 chuyển đến hết 2028, không tính lại từ năm tách.",f"Khoản 4 Điều 7 {D}")
for i,(rd,q,ln) in enumerate([(1200,200,3500),(900,0,500),(2000,600,2500),(1500,300,700)],1):
    cs=rd-q; tr=ln+q; bs=min(cs,tr); t=(tr-bs)*.2
    X(5,i,T5+"Chi phí nghiên cứu và phát triển 200%",f"""Năm 2026 công ty ghi vào chi phí {f(rd)} triệu đồng chi nghiên cứu và phát triển, trong đó {f(q)} lấy từ Quỹ phát triển KH&CN của công ty. Lợi nhuận kế toán trước thuế (đã trừ toàn bộ {f(rd)}) là {f(ln)}. Không có điều chỉnh khác, thuế suất 20%.
Yêu cầu: chi phí làm căn cứ tính mức 200%; phần được trừ bổ sung tối đa; thu nhập tính thuế; thuế TNDN.""",
    [("Chi phí làm căn cứ",cs),("Phần được trừ bổ sung",bs),("Thu nhập tính thuế",tr-bs),("Thuế TNDN",t)],
    f"• Căn cứ: {f(rd)} − {f(q)} = {f(cs)}.\n• Phần chi từ Quỹ không được trừ, cộng lại: {f(ln)} + {f(q)} = {f(tr)}.\n• Bổ sung tối đa 100% căn cứ, không được làm lỗ: {f(bs)}.\n• Thu nhập {f(tr-bs)}; thuế {f(t)} triệu.",f"Điểm a khoản 1 Điều 9, khoản 3 Điều 10 {D}")
for i,(mh,m,n1,n2,n3,no,ln) in enumerate([(16,12,2,1.5,2.5,35,900),(22,8,1.8,1.7,1.9,50,1400),(9,25,3,1.2,1.3,18,600),(14,30,2.2,1.6,2.1,64,2100)],1):
    s=n1+n2+n3; t=mh+s+no
    X(6,i,T5+"Loại chi phí do sai điều kiện thanh toán",f"""Lợi nhuận kế toán năm 2026 là {f(ln)} triệu đồng, thuế suất 20%. Công ty ở địa bàn không khó khăn, các khoản đều có hóa đơn (triệu đồng):
1. Nhân viên mua hộ {f(mh)}, trả người bán bằng tiền mặt, công ty chuyển khoản trả lại nhân viên.
2. Nhân viên mua hộ {f(m)} bằng thẻ cá nhân, có quy chế, công ty chuyển khoản trả lại.
3. Trong một ngày mua của cùng một người bán ba lần {f(n1)}; {f(n2)}; {f(n3)}, trả tiền mặt.
4. Trả bằng tiền mặt khoản nợ mua hàng {f(no)} đã tính vào chi phí năm 2025.
Yêu cầu: số loại của khoản 1, khoản 3, tổng điều chỉnh tăng năm 2026, thuế TNDN.""",
    [("Khoản 1 bị loại",mh),("Khoản 3 bị loại",s),("Tổng điều chỉnh tăng",t),("Thuế TNDN",(ln+t)*.2)],
    f"• Khoản 1 loại {f(mh)}: nhân viên cũng phải trả không dùng tiền mặt. • Khoản 2 được trừ.\n• Khoản 3: tổng trong ngày {f(s)}, từ 5 triệu nên loại toàn bộ.\n• Khoản 4: giảm chi phí {f(no)} vào năm 2026.\n• Tổng {f(t)}; thuế ({f(ln)} + {f(t)}) × 20% = {f((ln+t)*.2)} triệu.",f"Điểm c khoản 1 Điều 9 {D}")
for i,(tt,bh,cn,gv,dp,ch) in enumerate([(1200,700,100,250,50,15),(800,500,0,400,120,20),(2500,1800,200,180,30,10),(950,300,150,600,200,25)],1):
    a=tt-bh-cn; b=gv-dp+ch
    X(7,i,T5+"Tổn thất và hủy hàng",f"""Năm 2026 công ty (triệu đồng):
– Tổn thất hàng hóa do hỏa hoạn {f(tt)}; bảo hiểm phải bồi thường {f(bh)}, cá nhân gây cháy phải bồi thường {f(cn)}.
– Hủy hàng hết hạn: giá vốn {f(gv)}, đã trích dự phòng {f(dp)}, chi phí tiêu hủy {f(ch)}.
Đủ hồ sơ theo quy định.
Yêu cầu: phần tổn thất được trừ, chi phí hủy hàng được trừ, tổng được trừ.""",
    [("Tổn thất được trừ",a),("Chi phí hủy hàng được trừ",b),("Tổng được trừ",a+b)],
    f"• {f(tt)} − {f(bh)} − {f(cn)} = {f(a)}.\n• {f(gv)} − {f(dp)} + {f(ch)} = {f(b)}.\n• Tổng {f(a+b)} triệu.",f"Điểm g, i7 khoản 2 Điều 9 {D}")
for i,(lg,cu,kieu,tr,pl) in enumerate([(4200,300,0,800,400),(5000,400,1,900,450),(7200,600,0,1300,560),(3900,300,1,650,350)],1):
    q=lg-cu if kieu else lg; a=max(0,tr-q*.17); b=max(0,pl-q/12)
    cau=(f"Tổng tiền lương chi trong năm 2026 (đến hạn nộp hồ sơ quyết toán) {f(lg)}, TRONG ĐÓ có {f(cu)} chi từ quỹ dự phòng tiền lương năm 2025" if kieu else f"Tiền lương của năm 2026 thực chi đến hạn nộp hồ sơ quyết toán {f(lg)}; NGOÀI RA trong năm chi {f(cu)} từ quỹ dự phòng tiền lương năm 2025")
    X(8,i,T6+"Quỹ tiền lương thực hiện, dự phòng và phúc lợi",f"""Công ty hoạt động đủ 12 tháng, có lãi lớn (triệu đồng). {cau}. Trích quỹ dự phòng tiền lương năm 2026 là {f(tr)}; chi phúc lợi trực tiếp cho người lao động {f(pl)}.
Yêu cầu: quỹ tiền lương thực hiện; phần dự phòng không được trừ; phần phúc lợi không được trừ; tổng không được trừ.""",
    [("Quỹ tiền lương thực hiện",q),("Dự phòng không được trừ",a),("Phúc lợi không được trừ",b),("Tổng không được trừ",a+b)],
    (f"• Đề ghi TRONG ĐÓ nên phải trừ: {f(lg)} − {f(cu)} = {f(q)}." if kieu else f"• Đề tách riêng nên giữ nguyên {f(q)}, không cộng, không trừ {f(cu)}.")+f"\n• Dự phòng tối đa 17%: {f(q*.17)}; loại {f(a)}.\n• Phúc lợi tối đa {f(q)} / 12 = {f(round(q/12,3))}; loại {f(round(b,3))}.\n• Tổng {f(round(a+b,3))} triệu.",f"Điểm d khoản 4, điểm c khoản 8 Điều 10 {D}")
for i,(th,v,ls,th2,vc,lc) in enumerate([(2000,5000,9,8,1000,25),(3000,9000,10,6,800,22),(1500,4000,8,10,600,28),(4000,10000,12,3,2000,24)],1):
    a=th*ls/100*th2/12; b=vc*(lc-20)/100; t=v*ls/100+vc*lc/100
    X(9,i,T6+"Lãi vay khi góp thiếu vốn và vay cá nhân",f"""Năm 2026 công ty không có giao dịch liên kết (triệu đồng):
– Vốn điều lệ còn thiếu {f(th)} theo tiến độ trong {th2} tháng đầu năm, sau đó góp đủ. Có một khoản vay ngân hàng {f(v)} cả năm, lãi suất {ls}%/năm.
– Vay một cá nhân {f(vc)} cả năm, lãi suất {lc}%/năm. Chỉ khoản vay ngân hàng dùng để xét phần vốn góp thiếu theo đề bài.
Yêu cầu: tổng lãi vay đã trả; lãi không được trừ do góp thiếu vốn; lãi không được trừ của khoản vay cá nhân; lãi vay được trừ.""",
    [("Tổng lãi vay",t),("Không được trừ do góp thiếu vốn",a),("Không được trừ của vay cá nhân",b),("Lãi vay được trừ",t-a-b)],
    f"• Tổng lãi: {f(v*ls/100)} + {f(vc*lc/100)} = {f(t)}.\n• {f(th)} × {ls}% × {th2}/12 = {f(a)}.\n• Vượt 20%/năm: {f(vc)} × {lc-20}% = {f(b)}.\n• Được trừ {f(t-a-b)} triệu.",f"Khoản 9, 10 Điều 10 {D}")
for i,(ng,n,k,gb) in enumerate([(2400,8,3,1300),(2000,10,4,1350),(3200,8,2,2600),(2800,7,5,700)],1):
    kh=ng/n; a=kh-1600/n; gt=ng-kh*k
    X(10,i,T6+"Ô tô dưới 9 chỗ: khấu hao và thanh lý",f"""Công ty thương mại có xe 7 chỗ dùng cho quản lý, nguyên giá {f(ng)} triệu đồng, khấu hao đều {n} năm. Sau đúng {k} năm công ty bán xe giá {f(gb)} (chưa GTGT), không phát sinh chi phí bán.
Yêu cầu: khấu hao không được trừ mỗi năm; giá trị còn lại khi bán để tính thuế; thu nhập từ bán xe (lỗ ghi số âm).""",
    [("Khấu hao không được trừ mỗi năm",a),("Giá trị còn lại khi bán",gt),("Thu nhập từ bán xe",gb-gt)],
    f"• ({f(ng)} − 1.600) / {n} = {f(a)}.\n• Giá trị còn lại tính theo nguyên giá thực mua, không theo 1.600: {f(ng)} − {f(kh)} × {k} = {f(gt)}.\n• {f(gb)} − {f(gt)} = {f(gb-gt)} triệu.",f"Điểm e1 khoản 6 Điều 10 {D}")
for i,(dv,dn,cp,pb) in enumerate([(60000,1500000,75000,3800),(45000,900000,50000,2400),(80000,2000000,90000,4500),(30000,600000,36000,2200)],1):
    m=dv/dn*cp
    X(11,i,T6+"Chi phí quản lý phân bổ cho cơ sở thường trú",f"""Chi nhánh tại Việt Nam (cơ sở thường trú) của công ty nước ngoài có doanh thu tính thuế năm 2026 {f(dv)} triệu đồng. Tổng doanh thu của công ty ở nước ngoài, gồm các cơ sở thường trú, {f(dn)}; tổng chi phí quản lý kinh doanh {f(cp)}. Công ty phân bổ cho chi nhánh {f(pb)}.
Yêu cầu: mức tối đa được trừ và phần không được trừ.""",
    [("Mức tối đa được trừ",m),("Phần không được trừ",max(0,pb-m))],
    f"• {f(dv)} / {f(dn)} × {f(cp)} = {f(m)}.\n• Loại {f(pb)} − {f(m)} = {f(pb-m)} triệu.",f"Điểm a khoản 4 Điều 10 {D}")
