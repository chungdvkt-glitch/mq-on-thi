# Bài tính Buổi 7, 8: mỗi mẫu 4 bộ số liệu, đáp số do máy tính. Đơn vị trong đề: triệu đồng; đáp số nhập bằng đồng.
XS=[]
def f(x):
    x=round(x,4); s=f"{x:,.4f}".rstrip("0").rstrip("."); return s.replace(",","_").replace(".",",").replace("_",".")
def X(k,i,title,prompt,steps,sol,ref):
    st=[]
    for lb,v,*u in steps:
        u=u[0] if u else "đồng"
        st.append(dict(label=lb,answer=round(v*1e6) if u=="đồng" else round(v,2),unit=u,tol=2 if u=="đồng" else (0 if u=="năm" else .05)))
    XS.append(dict(id=f"b19-x{k:02d}-{i}",topic="tndn",title=f"{title} ({i})",prompt=prompt.strip(),steps=st,solution=sol.strip(),ref=ref))
D="NĐ 320/2025/NĐ-CP (VBHN 19/VBHN-BTC)"
for i,(h,s,d,t) in enumerate([(1200,500,400,300),(900,800,600,150),(1500,0,700,250),(600,1000,300,500)],1):
    a,b,c,e=h*.003,s*.012,d*.015,t*.04; T=a+b+c+e
    X(1,i,"Buổi 7: TNDN theo % doanh thu của doanh nghiệp nhỏ",f"""Năm 2026 công ty độc lập có tổng doanh thu năm trước 2.700 triệu đồng (thuộc diện doanh thu không quá 3 tỷ), không xác định được chi phí, thu nhập. Doanh thu năm 2026 (triệu đồng): bán hàng hóa {f(h)}; xây dựng có bao thầu nguyên vật liệu {f(s)}; tư vấn {f(d)}; cho thuê tài sản {f(t)}.
Yêu cầu: thuế TNDN của từng hoạt động, tổng số trước và sau khi giảm 30% theo NĐ 398/2026.""",
    [("Bán hàng hóa",a),("Xây dựng có bao thầu",b),("Tư vấn",c),("Cho thuê tài sản",e),("Tổng thuế trước giảm",T),("Thuế sau khi giảm 30%",T*.7)],
    f"• Hàng hóa 0,3%: {f(a)}. • Xây dựng có bao thầu 1,2%: {f(b)}. • Dịch vụ 1,5%: {f(c)}. • Cho thuê tài sản 4%: {f(e)}.\n• Tổng {f(T)} triệu; doanh thu năm 2026 không quá 10 tỷ nên giảm 30%: còn {f(T*.7)} triệu.",f"Khoản 4 Điều 12 {D}; NĐ 398/2026/NĐ-CP")
for i,(dv,gd,hh,k) in enumerate([(600,1500,800,200),(400,2500,300,500),(900,1200,1000,150),(250,3000,600,400)],1):
    a,b,c,e=dv*.05,gd*.02,hh*.01,k*.02
    X(2,i,"Buổi 7: TNDN theo % doanh thu của đơn vị sự nghiệp",f"""Một đơn vị sự nghiệp hạch toán được doanh thu nhưng không xác định được chi phí, thu nhập. Doanh thu chịu thuế (không thuộc diện miễn thuế, triệu đồng): dịch vụ cho thuê hội trường {f(dv)}; đào tạo ngắn hạn {f(gd)}; bán hàng hóa {f(hh)}; hoạt động khác {f(k)}.
Yêu cầu: thuế TNDN từng hoạt động và tổng cộng (chưa xét giảm).""",
    [("Dịch vụ cho thuê hội trường",a),("Đào tạo",b),("Bán hàng hóa",c),("Hoạt động khác",e),("Tổng thuế TNDN",a+b+c+e)],
    f"Dùng bảng tỷ lệ của đơn vị sự nghiệp, hợp tác xã, tổ chức khác, không dùng bảng 0,3%–4% của doanh nghiệp nhỏ.\n• Dịch vụ 5%: {f(a)}. • Giáo dục 2%: {f(b)}. • Hàng hóa 1%: {f(c)}. • Hoạt động khác 2%: {f(e)}. • Tổng {f(a+b+c+e)} triệu.",f"Khoản 5 Điều 12 {D}")
for i,(m,dt,tn,cn) in enumerate([(4,1200,500,200),(5,1100,320,150),(3,13500,2400,600),(8,1840,450,90)],1):
    q=dt/m*12; r=15 if q<=3000 else 17 if q<=50000 else 20
    X(3,i,"Buổi 7: Quy đổi doanh thu 12 tháng để chọn thuế suất",f"""Công ty độc lập, không ưu đãi, thành lập trong năm 2025 và hoạt động {m} tháng (đã tính đủ tháng thành lập). Tổng doanh thu năm 2025 là {f(dt)} triệu đồng. Năm 2026: thu nhập tính thuế từ kinh doanh {f(tn)} triệu, từ chuyển nhượng vốn góp {f(cn)} triệu đồng (tính riêng).
Yêu cầu: doanh thu quy đổi 12 tháng, thuế suất cho hoạt động kinh doanh, thuế TNDN năm 2026 trước khi xét giảm 30%.""",
    [("Doanh thu năm 2025 quy đổi 12 tháng",q),("Thuế suất hoạt động kinh doanh",r,"%"),("Thuế của hoạt động kinh doanh",tn*r/100),("Thuế của chuyển nhượng vốn",cn*.2),("Tổng thuế TNDN",tn*r/100+cn*.2)],
    f"• {f(dt)} / {m} × 12 = {f(q)} triệu, áp dụng thuế suất {r}%.\n• Kinh doanh: {f(tn)} × {r}% = {f(tn*r/100)}.\n• Chuyển nhượng vốn không áp dụng 15%, 17%: {f(cn)} × 20% = {f(cn*.2)}.\n• Tổng {f(tn*r/100+cn*.2)} triệu.",f"Khoản 2, 3, 4 Điều 11; khoản 9 Điều 23 {D}")
for i,(x,xr,y,yr,z,zr) in enumerate([(3000,26,1800,10,2000,16),(5000,30,2640,12,1500,18),(2400,25,4250,15,3000,14),(1000,28,920,8,2500,12)],1):
    g=y/(1-yr/100); a=max(0,x*.2-x*xr/100); b=g*.2-g*yr/100; n=z*zr/100/2; c=z*.2-2*n
    X(4,i,"Buổi 7: Ba dự án ở nước ngoài",f"""Năm 2026 công ty Việt Nam có ba dự án ở ba nước chưa ký Hiệp định tránh đánh thuế hai lần (triệu đồng, tính theo từng khoản thu nhập):
– Dự án X: thu nhập trước thuế {f(x)}, đã nộp thuế ở nước ngoài theo thuế suất {xr}%.
– Dự án Y: lợi nhuận nhận về SAU khi nộp thuế {f(y)}, thuế suất ở nước ngoài {yr}%.
– Dự án Z: thu nhập trước thuế {f(z)}, thuế suất ở nước ngoài {zr}% và đang được nước đó giảm 50% số thuế.
Yêu cầu: thuế TNDN nộp thêm tại Việt Nam của từng dự án và tổng cộng.""",
    [("Dự án X nộp thêm",a),("Dự án Y: thu nhập trước thuế",g),("Dự án Y nộp thêm",b),("Dự án Z: thuế thực nộp ở nước ngoài",n),("Dự án Z nộp thêm",c),("Tổng nộp thêm tại Việt Nam",a+b+c)],
    f"Thuế suất tại Việt Nam luôn là 20%.\n• X: thuế Việt Nam {f(x*.2)}, đã nộp {f(x*xr/100)}, chỉ được trừ tối đa {f(x*.2)}; nộp thêm 0.\n• Y: {f(y)} / (1 − {yr}%) = {f(g)}; {f(g*.2)} − {f(g*yr/100)} = {f(b)}.\n• Z: thực nộp {f(n)}, được giảm {f(n)}, cả hai đều được trừ: {f(z*.2)} − {f(2*n)} = {f(c)}.\n• Tổng {f(a+b+c)} triệu.",f"Khoản 2 Điều 12 {D}")
for i,(ng0,ng1,tn,lai) in enumerate([(120000,30000,16000,1000),(200000,50000,25500,500),(90000,60000,12800,800),(160000,40000,21000,1000)],1):
    base=tn-lai; w=base*ng1/(ng0+ng1); a=(tn-w)*.2; b=a+w*.2*.5
    X(5,i,"Buổi 8: Đầu tư mở rộng, phân bổ theo nguyên giá",f"""Dự án cũ của công ty đã hết ưu đãi. Dự án mở rộng cùng ngành ưu đãi (miễn 4 năm, giảm 50% 9 năm) hoàn thành giải ngân đủ vốn đăng ký năm 2026 và có thu nhập ngay. Nguyên giá TSCĐ trước mở rộng {f(ng0)}, tăng thêm {f(ng1)} (triệu đồng), không thay đổi các năm sau. Tổng doanh thu mỗi năm trên 50 tỷ đồng.
Mỗi năm tổng thu nhập chịu thuế {f(tn)}, trong đó lãi tiền gửi {f(lai)}; không hạch toán riêng được thu nhập tăng thêm.
Yêu cầu: tỷ trọng nguyên giá tăng thêm; thu nhập tăng thêm; thuế TNDN năm 2027 (đang miễn) và năm 2030 (đang giảm 50%).""",
    [("Tỷ trọng nguyên giá tăng thêm",ng1/ng0*100,"%"),("Thu nhập tăng thêm do mở rộng",w),("Thuế TNDN năm 2027",a),("Thuế TNDN năm 2030",b)],
    f"• {f(ng1)} / {f(ng0)} = {f(round(ng1/ng0*100,2))}%, từ 20% nên đạt tiêu chí.\n• ({f(tn)} − {f(lai)}) × {f(ng1)} / {f(ng0+ng1)} = {f(w)}.\n• Năm 2027: ({f(tn)} − {f(w)}) × 20% = {f(a)}.\n• Miễn 2026–2029, giảm 2030–2038. Năm 2030 cộng thêm {f(w)} × 20% × 50% = {f(w*.1)}: tổng {f(b)}. Không được thuế suất ưu đãi.",f"Khoản 5, 6 Điều 20 {D}")
for i,(dt,tn,r,ys,mi,gi) in enumerate([(2026,2027,10,15,4,9),(2025,2026,17,10,2,4),(2026,2030,10,15,4,9),(2027,2031,17,10,2,4)],1):
    b=min(tn,dt+3); q=dt+ys-1; me=b+mi-1; ge=me+gi
    X(6,i,"Buổi 8: Xác định các mốc ưu đãi của dự án mới",f"""Dự án đầu tư mới được hưởng thuế suất {r}% trong {ys} năm, miễn thuế {mi} năm, giảm 50% trong {gi} năm tiếp theo. Dự án có doanh thu lần đầu năm {dt}, có thu nhập chịu thuế lần đầu năm {tn}. Các năm đều đủ 12 tháng.
Yêu cầu: năm cuối áp dụng thuế suất {r}%; năm đầu, năm cuối được miễn thuế; năm cuối được giảm 50%.""",
    [(f"Năm cuối áp dụng thuế suất {r}%",q,"năm"),("Năm đầu miễn thuế",b,"năm"),("Năm cuối miễn thuế",me,"năm"),("Năm cuối giảm 50%",ge,"năm")],
    f"• Thuế suất tính từ năm đầu có doanh thu: {dt}–{q}.\n• Miễn, giảm: "+(f"3 năm đầu có doanh thu ({dt}–{dt+2}) chưa có thu nhập chịu thuế nên tính từ năm thứ 4: {b}." if tn>dt+2 else f"tính từ năm đầu có thu nhập chịu thuế: {b}.")+f"\n• Miễn {b}–{me}; giảm 50% {me+1}–{ge}.",f"Khoản 7 Điều 19, khoản 4 Điều 20 {D}")
for i,(tn,lai,ud,td) in enumerate([(8400,400,30000,80000),(12600,600,45000,75000),(6300,300,24000,60000),(15500,500,60000,100000)],1):
    base=tn-lai; w=base*ud/td; a=w*.1*.5; b=(tn-w)*.2
    X(7,i,"Buổi 8: Không hạch toán riêng thu nhập ưu đãi",f"""Năm 2026 công ty có tổng thu nhập chịu thuế {f(tn)}, trong đó lãi tiền gửi {f(lai)} không liên quan hoạt động ưu đãi. Hoạt động ưu đãi (thuế suất 10%, đang giảm 50%) có doanh thu {f(ud)} trên tổng doanh thu bán hàng, dịch vụ {f(td)} (triệu đồng). Công ty không hạch toán riêng được thu nhập ưu đãi, phân bổ phần thu nhập từ sản xuất, kinh doanh theo doanh thu. Không có lỗ; doanh thu năm trước trên 50 tỷ đồng.
Yêu cầu: thu nhập được ưu đãi, thuế của phần ưu đãi, thuế của phần còn lại, tổng thuế.""",
    [("Thu nhập được ưu đãi",w),("Thuế phần ưu đãi",a),("Thuế phần không ưu đãi (gồm lãi tiền gửi)",b),("Tổng thuế TNDN",a+b)],
    f"• ({f(tn)} − {f(lai)}) × {f(ud)} / {f(td)} = {f(w)}.\n• Phần ưu đãi: {f(w)} × 10% × 50% = {f(a)}.\n• Phần còn lại: ({f(tn)} − {f(w)}) × 20% = {f(b)}.\n• Tổng {f(a+b)} triệu.",f"Khoản 1, 9 Điều 23 {D}")
for i,(tong,nu,tn,dt,gv,ks,tm,qua) in enumerate([(300,120,5000,90,150,60,15,40),(150,80,3200,60,100,45,10,30),(500,160,9000,200,240,110,30,75),(420,130,7500,110,180,80,20,55)],1):
    g=dt+gv+ks-tm
    X(8,i,"Buổi 8: Giảm thuế do dùng nhiều lao động nữ",f"""Công ty may (sản xuất) có {tong} lao động thường xuyên, trong đó {nu} lao động nữ. Thu nhập tính thuế năm 2026 đã xác định đúng là {f(tn)} triệu đồng, thuế suất 20%.
Chi cho lao động nữ (triệu đồng): đào tạo lại nghề {dt}; lương giáo viên nhà trẻ của công ty {gv}; khám sức khỏe thêm {ks}, trong đó một hóa đơn {tm} trả tiền mặt; quà ngày 8/3 {qua}.
Yêu cầu: tỷ lệ lao động nữ, số chi thêm được giảm thuế, thuế TNDN phải nộp.""",
    [("Tỷ lệ lao động nữ",nu/tong*100,"%"),("Số chi thêm được giảm thuế",g),("Thuế TNDN phải nộp",tn*.2-g)],
    f"• {nu}/{tong} = {f(round(nu/tong*100,2))}%: "+("trên 100 lao động nữ và trên 30%, đủ điều kiện." if nu>100 else "từ 10 đến 100 lao động nữ và trên 50%, đủ điều kiện.")+f"\n• {dt} + {gv} + ({ks} − {tm}) = {g}. Hóa đơn {tm} trả tiền mặt không đủ điều kiện; quà 8/3 không thuộc danh mục.\n• {f(tn)} × 20% − {g} = {f(tn*.2-g)} triệu.",f"Khoản 1 Điều 21 {D}")
for i,(q,dung,sai,ls,ng) in enumerate([(3000,1500,200,3,1800),(1500,900,100,2.5,1700),(5000,2500,500,3.2,1900),(2400,1200,0,2.8,1800)],1):
    con=q-dung-sai; a=con*.2; b=a*ls/100*2; c=sai*.2; e=c*.0003*ng
    X(9,i,"Buổi 8: Thu hồi thuế và tiền lãi của Quỹ KH&CN",f"""Công ty trích Quỹ phát triển KH&CN {f(q)} triệu đồng, thuế suất TNDN khi trích là 20%. Hết 5 năm đã dùng đúng mục đích {f(dung)}, dùng sai mục đích {f(sai)}, phần còn lại chưa dùng. Lãi suất trái phiếu kho bạc kỳ hạn 5 năm là {f(ls)}%/năm; mức tính tiền chậm nộp 0,03%/ngày; từ khi trích đến khi thu hồi {f(ng)} ngày.
Yêu cầu: tỷ lệ sử dụng đúng mục đích; thuế và lãi của phần chưa dùng; thuế và lãi của phần dùng sai; tổng phải nộp.""",
    [("Tỷ lệ sử dụng đúng mục đích",dung/q*100,"%"),("Thuế thu hồi phần chưa dùng",a),("Tiền lãi phần chưa dùng",b),("Thuế thu hồi phần dùng sai",c),("Tiền lãi phần dùng sai",e),("Tổng phải nộp",a+b+c+e)],
    f"• {f(dung)} / {f(q)} = {f(round(dung/q*100,2))}%, dưới 70% nên phải nộp lại.\n• Chưa dùng {f(con)}: thuế {f(a)}; lãi {f(a)} × {f(ls)}% × 2 năm = {f(b)}.\n• Dùng sai {f(sai)}: thuế {f(c)}; lãi {f(c)} × 0,03% × {f(ng)} = {f(e)}.\n• Tổng {f(a+b+c+e)} triệu.",f"Điều 17 Luật Thuế TNDN 67/2025/QH15; Điều 22 {D}")
for i,(n0,tn) in enumerate([(2022,8000),(2023,12000),(2024,6000),(2021,10000)],1):
    h=2026-n0; mi=max(0,4-min(h,2)); gi=9-max(0,h-2); q=2026+15-h-1; me=2026+mi-1; ge=me+gi
    cu=0 if h<2 else tn*.17*.5 if h<6 else tn*.17
    X(10,i,"Buổi 8: Chuyển sang mức ưu đãi có lợi hơn",f"""Dự án đang hưởng 17% trong 10 năm, miễn 2 năm, giảm 50% 4 năm; có doanh thu và thu nhập chịu thuế lần đầu năm {n0}. Từ kỳ tính thuế 2026 công ty đủ điều kiện và chọn chuyển sang mức 10% trong 15 năm, miễn 4 năm, giảm 50% 9 năm. Thu nhập tính thuế của dự án mỗi năm {f(tn)} triệu đồng.
Yêu cầu: năm cuối áp dụng 10%; năm cuối miễn thuế; năm cuối giảm 50%; thuế năm 2026 nếu KHÔNG chuyển; thuế năm 2030 sau khi chuyển.""",
    [("Năm cuối áp dụng thuế suất 10%",q,"năm"),("Năm cuối miễn thuế",me,"năm"),("Năm cuối giảm 50%",ge,"năm"),("Thuế năm 2026 nếu không chuyển",cu),("Thuế năm 2030 sau khi chuyển",tn*.1*.5)],
    f"Đã hưởng đến hết 2025: thuế suất {h} năm, miễn {min(h,2)} năm, giảm {max(0,h-2)} năm.\n• Thuế suất 10% còn 15 − {h} = {15-h} năm: 2026–{q}.\n• Miễn còn {mi} năm: đến {me}. Giảm còn {gi} năm: {me+1}–{ge}.\n• Không chuyển, năm 2026 đang được giảm 50%: {f(tn)} × 17% × 50% = {f(cu)}.\n• Năm 2030: {f(tn)} × 10% × 50% = {f(tn*.05)} triệu.",f"Khoản 2 Điều 23; Điều 19, 20 {D}")
