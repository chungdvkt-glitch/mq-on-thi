# Câu trắc nghiệm tính toán bản 14: đáp án tính bằng công thức, phương án nhiễu là các lỗi hay gặp.
import datetime as dt
def f(x):
    s=f"{round(x,3):,.3f}".rstrip("0").rstrip("."); return s.replace(",","X").replace(".",",").replace("X",".")
OUT=[]
def M(topic,q,v,ws,ex,ref,u=" triệu đồng"):
    o=[]
    for w in list(ws)+[v*1.5,v*.8,v*1.2,v*2,v*.5]:
        if w>=0 and f(w)!=f(v) and f(w) not in o: o.append(f(w))
    assert len(o)>=3,q
    OUT.append((topic,q,f(v)+u,[w+u for w in o[:3]],ex,ref))
def T(topic,q,a,ws,ex,ref): OUT.append((topic,q,a,ws,ex,ref))
D=lambda d:d.strftime("%d/%m/%Y")

# ---------------- QUẢN LÝ THUẾ
R="Điều 16 Luật QLT 108/2025/QH15"
for x,n in ((80,15),(120,40),(250,12),(36,75),(500,8),(64,25)):
    M("qlt",f"Doanh nghiệp nộp chậm {f(x)} triệu đồng tiền thuế trong {n} ngày. Tiền chậm nộp là",x*n*.3,[x*n*.5,x*n*.03,x*n*.2],f"{f(x)} triệu × 0,03% × {n} ngày = {f(x*n*.3)} nghìn đồng.",R," nghìn đồng")
for x,h,p in ((100,dt.date(2026,8,20),dt.date(2026,9,10)),(60,dt.date(2026,10,20),dt.date(2026,11,20)),(200,dt.date(2026,9,21),dt.date(2026,10,2)),(90,dt.date(2026,11,2),dt.date(2026,12,3))):
    n=(p-h).days-1
    M("qlt",f"Hạn nộp thuế là {D(h)}, công ty nộp {f(x)} triệu đồng vào ngân sách ngày {D(p)}. Số tiền chậm nộp là",x*n*.3,[x*(n+1)*.3,x*(n+2)*.3,x*n*.5],f"Tính từ ngày sau hạn nộp đến ngày liền trước ngày nộp tiền: {n} ngày. {f(x)} triệu × 0,03% × {n} = {f(x*n*.3)} nghìn đồng.",R," nghìn đồng")
R="Điều 16, 17 NĐ 125/2020/NĐ-CP (VBHN 27/2026)"
for x in (75,140,320,18):
    M("qlt",f"Công ty khai sai làm thiếu {f(x)} triệu đồng tiền thuế, không phải hành vi trốn thuế. Tiền phạt là",x*.2,[x*.1,x,x*.3],f"Phạt 20% số thuế thiếu: {f(x)} × 20% = {f(x*.2)} triệu, ngoài ra nộp đủ thuế và tiền chậm nộp.",R)
for x,n in ((100,50),(240,30),(160,100)):
    M("qlt",f"Qua kiểm tra, công ty bị truy thu {f(x)} triệu đồng do khai sai, đã chậm nộp {n} ngày. Tổng tiền thuế, tiền phạt khai sai và tiền chậm nộp là",x*1.2+x*n*.0003,[x*1.2,x+x*n*.0003,x*1.1+x*n*.0003],f"Thuế {f(x)} + phạt 20% {f(x*.2)} + chậm nộp {f(x)} × 0,03% × {n} = {f(x*n*.0003)}.",R)
for x,k in ((60,1),(45,2),(120,3)):
    M("qlt",f"Công ty trốn {f(x)} triệu đồng tiền thuế, bị phạt mức {k} lần số thuế trốn. Tổng thuế truy thu và tiền phạt (chưa kể chậm nộp) là",x*(1+k),[x*k if k>1 else x*.2,x*1.2,x*(k+2)],f"Truy thu {f(x)} và phạt {k} lần: {f(x*k)}.",R)
R="Điều 5, 13 NĐ 125/2020/NĐ-CP (VBHN 27/2026)"
K=((30,2,5),(60,5,8),(90,8,15))
def khung(n): return next((a,b) for m,a,b in K if n<=m)
for n,o in ((20,1),(50,1),(80,1),(25,0),(70,0)):
    a,b=khung(n); v=(a+b)/2*(1 if o else .5); w=[(c+d)/2*(1 if o else .5) for _,c,d in K]
    M("qlt",f"{'Công ty' if o else 'Hộ kinh doanh'} nộp hồ sơ khai thuế chậm {n} ngày, không có tình tiết tăng nặng, giảm nhẹ. Mức phạt tiền là",v,w+[v*2,(a+b)/2*(.5 if o else 1)],f"Khung của tổ chức {a}–{b} triệu, trung bình {f((a+b)/2)} triệu"+("." if o else "; hộ kinh doanh bằng một nửa."),R)
R="Điều 24 NĐ 252/2026/NĐ-CP"
for q,t in ((500,360),(900,600),(1500,1250),(240,150)):
    v=max(0,q*.8-t)
    if v: M("qlt",f"Thuế TNDN phải nộp theo quyết toán năm là {f(q)} triệu đồng, tổng 4 quý đã tạm nộp {f(t)} triệu đồng. Phần tạm nộp thiếu bị tính tiền chậm nộp là",v,[q-t,q*.75-t,q*.2],f"Mức tối thiểu 80%: {f(q*.8)}. Thiếu {f(q*.8)} − {f(t)} = {f(v)} triệu.",R)
    else: T("qlt",f"Thuế TNDN phải nộp theo quyết toán năm là {f(q)} triệu đồng, tổng 4 quý đã tạm nộp {f(t)} triệu đồng. Phần tạm nộp bị tính tiền chậm nộp là","0 đồng",[f(q-t)+" triệu đồng",f(q*.2)+" triệu đồng",f(q*.8)+" triệu đồng"],f"80% của {f(q)} là {f(q*.8)}, đã tạm nộp {f(t)} nên đạt mức tối thiểu.",R)
R="Điều 10, khoản 7 Điều 3 NĐ 252/2026/NĐ-CP"
def nx(d):
    while d.weekday()>=5: d+=dt.timedelta(1)
    return d
for m,y in ((1,2027),(2,2027),(5,2027),(6,2027)):
    m2,y2=(m+1,y); h=nx(dt.date(y2,m2,20)); 
    T("qlt",f"Doanh nghiệp khai thuế GTGT theo tháng (nghỉ thứ Bảy, Chủ nhật). Hạn nộp tờ khai tháng {m}/{y} là",D(h),[D(dt.date(y2,m2,28)),D(dt.date(y2,m2,10)),D(dt.date(y2,m2,20)+dt.timedelta(-1 if h==dt.date(y2,m2,20) else 0)) if D(dt.date(y2,m2,20))!=D(h) else D(dt.date(y2,m2,15))],f"Ngày 20 tháng sau; trùng ngày nghỉ thì lùi sang ngày làm việc tiếp theo.",R)
for a,qn,h0 in ((3,2,dt.date(2027,7,31)),(6,3,dt.date(2027,10,31)),(0,1,None)):
    if not h0: continue
    h=nx(h0); T("qlt",f"Doanh nghiệp khai thuế GTGT theo quý (nghỉ thứ Bảy, Chủ nhật). Hạn nộp tờ khai quý {qn}/2027 là",D(h),[D(h0.replace(day=20)),D(h0-dt.timedelta(1)),D(nx(h0+dt.timedelta(30)))],f"Ngày cuối tháng đầu quý sau là {D(h0)}, trùng ngày nghỉ nên lùi sang ngày làm việc tiếp theo.",R)

# ---------------- HÓA ĐƠN
R="NĐ 125/2020/NĐ-CP (VBHN 27/2026; sđ NĐ 310/2025/NĐ-CP)"
KL=((1,1,2),(9,2,10),(19,10,30),(49,30,50),(10**6,60,80)); SD=((1,.5,1.5),(9,2,5),(19,5,15),(49,15,30),(99,30,50),(10**6,50,70))
g=lambda t,n:next((a,b) for m,a,b in t if n<=m)
def hd(n,sai,o):
    t=SD if sai else KL; a,b=g(t,n); k=1 if o else .5; r=lambda p:f"{f(p[0]*k)}–{f(p[1]*k)} triệu đồng"
    ws=[]; 
    for c in [g(KL if sai else SD,n)]+[(x[1],x[2]) for x in sorted(t,key=lambda x:abs(x[1]-a))]:
        if r(c)!=r((a,b)) and r(c) not in ws: ws.append(r(c))
    T("hoadon",f"{'Công ty' if o else 'Hộ kinh doanh'} {'lập hóa đơn sai thời điểm' if sai else 'không lập hóa đơn khi bán hàng'}, tổng cộng {n} số hóa đơn. Khung phạt tiền là",r((a,b)),ws[:3],f"Khung của tổ chức cho {n} số: {f(a)}–{f(b)} triệu"+("." if o else "; hộ, cá nhân bằng một nửa."),R)
for n,s,o in ((8,0,1),(18,0,1),(25,0,1),(75,0,1),(12,1,1),(45,1,1),(70,1,1),(150,1,1),(4,0,0),(25,0,0),(55,0,0),(15,1,0),(40,1,0),(1,1,0)): hd(n,s,o)
R="Điều 9 NĐ 254/2026/NĐ-CP"
for n,d,w in (("xuất khẩu, thông quan",dt.date(2026,12,18),5),("xuất khẩu, thông quan",dt.date(2027,3,5),5),("xuất khẩu, thông quan",dt.date(2027,3,9),5)):
    h=nx(d+dt.timedelta(1)); T("hoadon",f"Lô hàng {n} ngày {D(d)}. Doanh nghiệp làm việc từ thứ Hai đến thứ Sáu. Hóa đơn lập chậm nhất ngày",D(h),[D(d+dt.timedelta(7)),D(d+dt.timedelta(5)),D((d.replace(day=28)+dt.timedelta(10)).replace(day=7))],"Hàng xuất khẩu: chậm nhất ngày làm việc tiếp theo kể từ ngày thông quan.",R)
R="NĐ 254/2026/NĐ-CP; TT 91/2026/TT-BTC"
MS={"1":"hóa đơn GTGT","2":"hóa đơn bán hàng","7":"hóa đơn thương mại điện tử"}
LS={"T":"doanh nghiệp, hộ đăng ký sử dụng","L":"cơ quan thuế cấp từng lần phát sinh","M":"khởi tạo từ máy tính tiền","X":"hóa đơn thương mại điện tử"}
for k in ("1K27TAA","2C27MAB","1C27LAA","2C26LBB","1K26TBC","2C27TCC","1C27MDD"):
    m,c,y,l=k[0],k[1],k[2:4],k[4]; t=lambda m,c,y,l:f"{MS[m].capitalize().replace('gtgt','GTGT')}, {'có mã' if c=='C' else 'không mã'}, năm 20{y}, {LS[l]}"
    c2="K" if c=="C" else "C"; l2="T" if l!="T" else "M"; m2="2" if m=="1" else "1"
    T("hoadon",f"Đọc đúng mẫu số và ký hiệu hóa đơn {k}",t(m,c,y,l),[t(m,c2,y,l),t(m,c,y,l2),t(m2,c,y,l)],f"{m}: {MS[m]}; {c}: {'có mã' if c=='C' else 'không mã'}; {y}: năm lập; {l}: {LS[l]}.",R)
for ng,g1,t1 in ((1000,1100,100),(250,230,40)):
    v=(g1-ng)*t1/1000 if g1>ng else (g1-ng)*t1/1000
    s="tăng" if v>0 else "giảm"; a=abs(v)
    T("hoadon",f"Hóa đơn đã lập ghi đơn giá {f(ng)} nghìn đồng, đơn giá đúng là {f(g1)} nghìn đồng, số lượng {t1}. Hóa đơn điều chỉnh ghi phần tiền hàng",f"{s.capitalize()} {f(a)} triệu đồng",[f"{'Giảm' if v>0 else 'Tăng'} {f(a)} triệu đồng",f"Tăng {f(g1*t1/1000)} triệu đồng",f"{s.capitalize()} {f(a*1.1)} triệu đồng"],f"Chênh lệch ({f(g1)} − {f(ng)}) × {t1} = {f(v)} triệu; ghi dương khi tăng, âm khi giảm.","Điều 10 TT 91/2026/TT-BTC")

# ---------------- GTGT
R="Luật Thuế GTGT (VBHN 114); NĐ 181/2025/NĐ-CP"
for r,v0,k in ((800,45,0),(1500,90,12),(620,38,5),(2400,265,0)):
    v=r*.1-v0-k
    if v>0: M("gtgt",f"Trong kỳ, công ty có doanh thu chưa thuế {f(r)} triệu đồng (thuế suất 10%), đầu vào được khấu trừ {f(v0)} triệu, còn được khấu trừ kỳ trước chuyển sang {f(k)} triệu. Thuế GTGT phải nộp là",v,[r*.1-v0+k if k else r*.1,r*.1,v0+k],f"{f(r*.1)} − {f(v0)} − {f(k)} = {f(v)}.",R)
    else: M("gtgt",f"Trong kỳ, công ty có doanh thu chưa thuế {f(r)} triệu đồng (thuế suất 10%), đầu vào được khấu trừ {f(v0)} triệu. Số thuế còn được khấu trừ chuyển kỳ sau là",-v,[v0,r*.1,v0+r*.1],f"{f(v0)} − {f(r*.1)} = {f(-v)}.",R)
for a,b in ((400,300),(900,500),(1200,260)):
    M("gtgt",f"Công ty bán hàng thuế suất 10% doanh thu {f(a)} triệu đồng và hàng thuế suất 5% doanh thu {f(b)} triệu đồng, hạch toán riêng. Thuế GTGT đầu ra là",a*.1+b*.05,[(a+b)*.1,(a+b)*.05,(a+b)*.075],f"{f(a)} × 10% + {f(b)} × 5% = {f(a*.1+b*.05)}.",R)
for g,t in ((660,10),(315,5),(1080,8),(432,8)):
    M("gtgt",f"Tổng giá thanh toán đã có thuế GTGT là {f(g)} triệu đồng, thuế suất {t}%. Số thuế GTGT là",g/(1+t/100)*t/100,[g*t/100,g/(1+t/100),g*(1-t/100)*t/100],f"Giá chưa thuế = {f(g)} / {f(1+t/100)} = {f(g/(1+t/100))}; thuế = {f(g/(1+t/100)*t/100)}.",R)
for g in (1.8,2.2,3,2.6):
    x=g*1000; M("gtgt",f"Công ty thương mại mua ô tô 5 chỗ làm xe đưa đón lãnh đạo, giá chưa thuế {f(x)} triệu đồng, thuế GTGT 10%. Thuế đầu vào KHÔNG được khấu trừ là",max(0,x-1600)*.1,[min(x,1600)*.1,x*.1,(x-1600)*.05 if x>1600 else 10],f"Chỉ khấu trừ ứng với phần giá đến 1.600 triệu. Không được khấu trừ: {f(max(0,x-1600))} × 10%.",R)
for c,k,v in ((900,100,80),(3000,2000,240),(4500,1500,96)):
    M("gtgt",f"Doanh thu chịu thuế {f(c)} triệu đồng, doanh thu không chịu thuế {f(k)} triệu đồng. Thuế đầu vào dùng chung {f(v)} triệu đồng. Số thuế KHÔNG được khấu trừ là",v*k/(c+k),[v*c/(c+k),v,v*k/c],f"Tỷ lệ không chịu thuế {f(k)}/{f(c+k)}; {f(v)} × {f(k/(c+k)*100)}% = {f(v*k/(c+k))}.",R)
for g,nk,db in ((800,20,0),(500,30,40),(2000,10,0),(1000,0,50)):
    b=g*(1+nk/100)*(1+db/100); M("gtgt",f"Nhập khẩu lô hàng có giá tính thuế nhập khẩu {f(g)} triệu đồng, thuế nhập khẩu {nk}%, thuế TTĐB {db}%, thuế GTGT 10%. Thuế GTGT khâu nhập khẩu là",b*.1,[g*.1,g*(1+nk/100+db/100)*.1,(g*(1+nk/100))*.1,g*.12],f"Giá tính GTGT = giá tính thuế NK + thuế NK + TTĐB = {f(b)}; × 10% = {f(b*.1)}.",R)
R="Điều 15 Luật Thuế GTGT (VBHN 114); Điều 29 NĐ 181/2025/NĐ-CP"
for x,v in ((4000,350),(9000,700),(3200,480),(12000,1500)):
    h=min(v,x*.1); M("gtgt",f"Kỳ hoàn thuế có doanh thu xuất khẩu {f(x)} triệu đồng, đầu vào của hàng xuất khẩu chưa khấu trừ hết {f(v)} triệu đồng, đủ hồ sơ. Số thuế được hoàn là",h,[v,x*.1,abs(v-x*.1),300],f"Tối đa 10% doanh thu xuất khẩu = {f(x*.1)}. Được hoàn {f(h)}.",R)
R="Điều 12 Luật Thuế GTGT (VBHN 114)"
for n,x,t in (("bán hàng hóa",900,1),("dịch vụ tư vấn",700,5),("vận tải hàng hóa",850,3),("xây dựng có bao thầu nguyên vật liệu",960,3),("xây dựng không bao thầu nguyên vật liệu",480,5)):
    M("gtgt",f"Doanh nghiệp nộp GTGT trực tiếp trên doanh thu có doanh thu {n} {f(x)} triệu đồng. Thuế GTGT phải nộp là",x*t/100,[x*.1]+[x*z/100 for z in (1,2,3,5) if z!=t],f"Tỷ lệ {t}%: {f(x)} × {t}% = {f(x*t/100)}.",R)
for m,b in ((1800,2150),(5400,5930)):
    M("gtgt",f"Doanh nghiệp vàng bạc mua vào {f(m)} triệu đồng, bán ra {f(b)} triệu đồng (giá thanh toán), nộp thuế trực tiếp trên giá trị gia tăng. Thuế GTGT phải nộp là",(b-m)*.1,[b*.1,b*.01,(b-m)*.05],f"({f(b)} − {f(m)}) × 10% = {f((b-m)*.1)}.",R)
R="NĐ 181/2025/NĐ-CP (VBHN 67/2026)"
for g,d in ((5000,2000),(3600,1400)):
    M("gtgt",f"Chủ đầu tư bán nhà giá chưa thuế {f(g)} triệu đồng, giá đất được trừ {f(d)} triệu đồng, thuế suất 10%. Thuế GTGT đầu ra là",(g-d)*.1,[g*.1,d*.1,(g-d)*.05],f"({f(g)} − {f(d)}) × 10% = {f((g-d)*.1)}.",R)
for a,b in ((60,72),(240,285)):
    M("gtgt",f"Bán trả góp: giá trả một lần chưa thuế {f(a)} triệu đồng, tổng tiền trả góp chưa thuế {f(b)} triệu đồng, thuế suất 10%. Thuế GTGT đầu ra là",a*.1,[b*.1,(b-a)*.1,(a+b)*.1],"Tính trên giá trả một lần, không gồm lãi trả góp.",R)

# ---------------- TNDN
R="Luật Thuế TNDN 67/2025/QH15; NĐ 320/2025/NĐ-CP"
ts=lambda r:15 if r<=3000 else 17 if r<=50000 else 20
for p,r in ((400,2600),(1500,28000),(6200,90000),(250,1800),(900,3000)):
    k=ts(r); M("tndn",f"Doanh nghiệp độc lập có tổng doanh thu năm trước {f(r)} triệu đồng, doanh thu năm nay 15 tỷ đồng, thu nhập tính thuế năm nay {f(p)} triệu đồng, không ưu đãi. Thuế TNDN phải nộp là",p*k/100,[p*z/100 for z in (20,17,15) if z!=k]+[p*k/100*.7],f"Doanh thu năm trước quyết định thuế suất {k}%. Doanh thu năm nay trên 10 tỷ nên không giảm 30%.",R)
R2="NĐ 398/2026/NĐ-CP; Luật Thuế TNDN 67/2025/QH15"
for p,r,n in ((600,8000,9000),(300,2500,2800),(1000,9500,11000),(450,12000,9800)):
    k=ts(r); gi=n<=10000; v=p*k/100*(.7 if gi else 1)
    M("tndn",f"Doanh nghiệp có doanh thu năm 2025 là {f(r)} triệu đồng, doanh thu năm 2026 là {f(n)} triệu đồng, thu nhập tính thuế năm 2026 là {f(p)} triệu đồng. Thuế TNDN năm 2026 còn phải nộp là",v,[p*k/100 if gi else p*k/100*.7,p*.2,p*(17 if k==15 else 15)/100*(.7 if gi else 1)],f"Thuế suất {k}% theo doanh thu 2025: {f(p*k/100)}. "+("Doanh thu 2026 không quá 10 tỷ, giảm 30%." if gi else "Doanh thu 2026 trên 10 tỷ, không được giảm."),R2)
for ln,kt,mt,lo in ((800,120,0,100),(1500,200,300,0),(-50,180,0,0),(2200,90,150,400)):
    v=ln+kt-mt-lo; M("tndn",f"Lợi nhuận kế toán trước thuế {f(ln)} triệu đồng, chi phí không được trừ {f(kt)}, cổ tức trong nước đã nhận {f(mt)}, lỗ được chuyển {f(lo)} triệu đồng. Thu nhập tính thuế là",v,[ln-kt-mt-lo,ln+kt+mt-lo,max(ln,0)+kt,ln+kt-mt+lo],f"{f(ln)} + {f(kt)} − {f(mt)} − {f(lo)} = {f(v)}.",R)
for g,nam in ((2000,10),(3200,8),(4000,10)):
    M("tndn",f"Ô tô 7 chỗ dùng cho quản lý, nguyên giá {f(g)} triệu đồng, khấu hao đường thẳng {nam} năm. Khấu hao KHÔNG được trừ mỗi năm là",(g-1600)/nam,[g/nam,1600/nam,(g-1600)/nam*2],f"Phần vượt 1.600 triệu: {f(g-1600)} / {nam} = {f((g-1600)/nam)}.",R)
for ql,pl in ((3600,350),(9600,700),(1800,120)):
    m=ql/12; v=max(0,pl-m)
    if v: M("tndn",f"Quỹ lương thực hiện cả năm {f(ql)} triệu đồng (12 tháng), chi phúc lợi {f(pl)} triệu đồng. Phần phúc lợi không được trừ là",v,[m,pl,v*2],f"Tối đa 1 tháng lương bình quân = {f(m)}. Vượt {f(v)}.",R)
    else: T("tndn",f"Quỹ lương thực hiện cả năm {f(ql)} triệu đồng (12 tháng), chi phúc lợi {f(pl)} triệu đồng. Phần phúc lợi không được trừ là","0 đồng",[f(m-pl)+" triệu đồng",f(pl)+" triệu đồng",f(pl/2)+" triệu đồng"],f"Mức tối đa {f(m)} lớn hơn số chi {f(pl)} nên được trừ hết.",R)
for n,x in ((25,7),(60,9)):
    M("tndn",f"Công ty có {n} lao động, chi trang phục bằng tiền {x} triệu đồng/người/năm. Chi phí trang phục được trừ là",n*5,[n*x,n*(x-5),n*3],f"Tối đa 5 triệu/người/năm: {n} × 5 = {n*5}.",R)
for n,x in ((10,6.5),(8,9)):
    M("tndn",f"Công ty mua bảo hiểm nhân thọ cho {n} nhân viên, mỗi người {f(x)} triệu đồng/tháng, có ghi trong quy chế. Phần không được trừ cả năm là",n*(x-5)*12,[n*x*12,n*5*12,n*(x-3)*12],f"Vượt ({f(x)} − 5) × {n} × 12 = {f(n*(x-5)*12)}.",R)
for v0,ls in ((600,26),(1500,24)):
    M("tndn",f"Công ty vay cá nhân {f(v0)} triệu đồng cả năm, lãi suất {ls}%/năm. Lãi vay không được trừ là",v0*(ls-20)/100,[v0*ls/100,v0*.2,v0*(ls-15)/100],f"Vượt trần 20%/năm: {f(v0)} × {ls-20}% = {f(v0*(ls-20)/100)}.",R)
for ql in (4000,7500):
    M("tndn",f"Quỹ tiền lương thực hiện trong năm {f(ql)} triệu đồng, doanh nghiệp có lãi. Mức trích dự phòng tiền lương tối đa được trừ là",ql*.17,[ql*.1,ql*.2,ql/12],f"17% × {f(ql)} = {f(ql*.17)}.",R)
for eb,lv in ((3000,1100),(8000,2000),(5000,1900)):
    m=eb*.3; v=max(0,lv-m)
    if v: M("tndn",f"Doanh nghiệp có giao dịch liên kết, EBITDA {f(eb)} triệu đồng, chi phí lãi vay thuần {f(lv)} triệu đồng. Lãi vay không được trừ trong kỳ là",v,[lv,m,lv-eb*.2],f"Tối đa 30% × {f(eb)} = {f(m)}. Vượt {f(v)}.","NĐ 255/2026/NĐ-CP")
    else: T("tndn",f"Doanh nghiệp có giao dịch liên kết, EBITDA {f(eb)} triệu đồng, chi phí lãi vay thuần {f(lv)} triệu đồng. Lãi vay không được trừ trong kỳ là","0 đồng",[f(m-lv)+" triệu đồng",f(lv)+" triệu đồng",f(m)+" triệu đồng"],f"Tối đa {f(m)} lớn hơn lãi vay {f(lv)} nên được trừ hết.","NĐ 255/2026/NĐ-CP")
for x,n,t in ((1000,"bán hàng hóa",.3),(2400,"dịch vụ",1.5),(1800,"sản xuất",1.2)):
    M("tndn",f"Doanh nghiệp doanh thu {f(x)} triệu đồng từ {n}, không xác định được chi phí, nộp TNDN theo % doanh thu. Thuế trước khi xét miễn, giảm là",x*t/100,[x*z/100 for z in (.3,.5,1.2,1.5,4) if z!=t][:3],f"Tỷ lệ {f(t)}%: {f(x)} × {f(t)}% = {f(x*t/100)}.",R)
for g,c,h in ((500,380,20),(90,120,5)):
    v=g-c-h
    if v>0: M("tndn",f"Thanh lý TSCĐ thu {f(g)} triệu đồng (chưa GTGT), giá trị còn lại {f(c)}, chi phí thanh lý {f(h)} triệu đồng. Thu nhập khác là",v,[g,g-c,g-c+h],f"{f(g)} − {f(c)} − {f(h)} = {f(v)}.",R)
    else: T("tndn",f"Thanh lý TSCĐ thu {f(g)} triệu đồng (chưa GTGT), giá trị còn lại {f(c)}, chi phí thanh lý {f(h)} triệu đồng. Kết quả là",f"Lỗ {f(-v)} triệu đồng",[f"Lãi {f(g)} triệu đồng",f"Lỗ {f(c-g)} triệu đồng",f"Lãi {f(-v)} triệu đồng"],f"{f(g)} − {f(c)} − {f(h)} = −{f(-v)}.",R)

# ---------------- TNCN
R="Điều 9, 10 Luật Thuế TNCN 109/2025/QH15 (VBHN 112)"
def bt(x):
    t=0
    for a,b,k in ((0,10,5),(10,30,10),(30,60,20),(60,100,30),(100,1e9,35)):
        if x>a: t+=(min(x,b)-a)*k/100
    return t
def bac(x): return 5 if x<=10 else 10 if x<=30 else 20 if x<=60 else 30 if x<=100 else 35
for x in (6,12,18,25,30,45,52,70,95,100,130,150):
    M("tncn",f"Cá nhân cư trú có thu nhập tính thuế từ tiền lương {f(x)} triệu đồng/tháng. Thuế TNCN tháng là",bt(x),[x*bac(x)/100,bt(x)*1.25,bt(x)*.75,x*.1],f"Biểu 5 bậc (5–10–20–30–35%): thuế = {f(bt(x))} triệu.",R)
for l,bh,n in ((25,1,1),(40,1,2),(60,1,0),(32,1,1),(80,0,1),(22,1,2),(50,1,2)):
    b=l*.105 if bh else 0; tn=max(0,l-b-15.5-6.2*n); v=bt(tn)
    q=f"Người lao động cư trú có lương {f(l)} triệu đồng/tháng, {'đóng bảo hiểm bắt buộc 10,5% ('+f(b)+' triệu)' if bh else 'không thuộc diện đóng bảo hiểm'}, {n} người phụ thuộc. Thuế TNCN tháng là"
    if v: M("tncn",q,v,[bt(max(0,l-15.5-6.2*n)),bt(max(0,l-b-15.5)) if n else bt(l-b-11),bt(max(0,l-b-11-4.4*n))],f"Thu nhập tính thuế = {f(l)} − {f(b)} − 15,5 − {f(6.2*n)} = {f(tn)}; thuế = {f(v)}.",R)
    else: T("tncn",q,"0 đồng",[f(bt(l-b))+" triệu đồng",f(l*.05)+" triệu đồng",f(l*.1)+" triệu đồng"],f"{f(l)} − {f(b)} − 15,5 − {f(6.2*n)} không còn dương nên chưa phải nộp.",R)
R="Điều 12–19 Luật Thuế TNCN 109/2025/QH15; NĐ 253/2026/NĐ-CP"
for x in (35,120,20.5): M("tncn",f"Cá nhân trúng thưởng một lần {f(x)} triệu đồng. Thuế TNCN là",(x-20)*.1,[x*.1,(x-10)*.1,(x-20)*.05],f"({f(x)} − 20) × 10% = {f((x-20)*.1)}. Ngưỡng cũ 10 triệu không còn áp dụng.",R)
for x in (150,46): M("tncn",f"Cá nhân nhận tiền bản quyền theo một hợp đồng {f(x)} triệu đồng. Thuế TNCN là",(x-20)*.05,[x*.05,(x-10)*.05,(x-20)*.1],f"({f(x)} − 20) × 5% = {f((x-20)*.05)}.",R)
for x in (2400,5600): M("tncn",f"Cá nhân có hai nhà ở, bán một căn giá {f(x)} triệu đồng. Thuế TNCN là",x*.02,[x*.1,x*.05,(x-20)*.02],f"Không phải nhà ở duy nhất: {f(x)} × 2% = {f(x*.02)}.",R)
for x in (800,3500): M("tncn",f"Cá nhân bán chứng khoán thu {f(x)} triệu đồng. Thuế TNCN là",x*.001,[x*.02,x*.2,x*.01],f"{f(x)} × 0,1% = {f(x*.001)}, không phụ thuộc lãi hay lỗ.",R)
for b,m,c in ((1500,1100,30),(700,520,10)): M("tncn",f"Cá nhân cư trú chuyển nhượng phần vốn góp giá {f(b)} triệu đồng, giá mua {f(m)}, chi phí hợp lý {f(c)} triệu đồng. Thuế TNCN là",(b-m-c)*.2,[b*.02,(b-m)*.2,(b-m-c)*.1],f"({f(b)} − {f(m)} − {f(c)}) × 20% = {f((b-m-c)*.2)}.",R)
for x in (75,260): M("tncn",f"Cá nhân nhận cổ tức bằng tiền {f(x)} triệu đồng. Thuế TNCN là",x*.05,[x*.1,(x-20)*.05,x*.02],f"{f(x)} × 5% = {f(x*.05)}, không có ngưỡng miễn 20 triệu.",R)
for x in (1200,320): M("tncn",f"Cá nhân nhận thừa kế một ô tô trị giá {f(x)} triệu đồng từ người bác. Thuế TNCN là",(x-20)*.1,[x*.1,(x-10)*.1,(x-20)*.05],f"Tài sản phải đăng ký: ({f(x)} − 20) × 10% = {f((x-20)*.1)}.",R)
for x in (42,85): M("tncn",f"Chuyên gia nước ngoài không cư trú nhận lương {f(x)} triệu đồng/tháng tại Việt Nam. Thuế TNCN là",x*.2,[bt(x-15.5),bt(x),x*.1],f"Không cư trú: 20% trên toàn bộ, không giảm trừ: {f(x*.2)}.",R)
R="Điều 50 NĐ 253/2026/NĐ-CP"
for x in (4.5,6,12): 
    q=f"Công ty trả thù lao {f(x)} triệu đồng một lần cho cá nhân cư trú không ký hợp đồng lao động, người này không có yêu cầu hay cam kết gì. Thuế TNCN khấu trừ là"
    if x>=5: M("tncn",q,x*.1,[(x-2)*.1,x*.05,x*.2],f"Từ 5 triệu/lần: {f(x)} × 10% = {f(x*.1)} trên toàn bộ số trả.",R)
    else: T("tncn",q,"0 đồng",[f(x*.1)+" triệu đồng",f((x-2)*.1)+" triệu đồng",f(x*.05)+" triệu đồng"],"Dưới 5 triệu/lần chưa phải khấu trừ, trừ khi cá nhân yêu cầu. Mức 2 triệu là quy định cũ.",R)
R="Khoản 2 Điều 8 NĐ 253/2026/NĐ-CP"
for x in (1.4,2): M("tncn",f"Công ty chi tiền ăn ca bằng tiền {f(x)} triệu đồng/người/tháng. Phần tính vào thu nhập chịu thuế của mỗi người trong năm là",(x-1.2)*12,[x*12,(x-.73)*12,1.2*12],f"({f(x)} − 1,2) × 12 = {f((x-1.2)*12)}.",R)
for t,n in ((60,12),(100,10)): M("tncn",f"Tổng thu nhập chịu thuế tại công ty chưa gồm tiền nhà là {t} triệu đồng/tháng, công ty trả thay tiền thuê nhà {n} triệu. Tổng thu nhập chịu thuế gồm tiền nhà là",t+min(n,t*.15),[t+n if n>t*.15 else t+t*.15,t,t+n*.5],f"Tiền nhà tính tối đa 15% × {t} = {f(t*.15)}; tính {f(min(n,t*.15))}.",R)

# ---------------- HỘ KINH DOANH
R="NĐ 68/2026/NĐ-CP (VBHN 25/2026); Điều 7 Luật Thuế TNCN 109/2025/QH15; NĐ 398/2026/NĐ-CP"
NG={"bán tạp hóa":(1,.5),"bán vật liệu xây dựng":(1,.5),"cắt tóc, làm đẹp":(5,2),"tư vấn thiết kế":(5,2),"quán ăn":(3,1.5),"sản xuất đồ gỗ":(3,1.5),"vận tải hàng hóa":(3,1.5)}
for n,r in (("bán vật liệu xây dựng",2750),("cắt tóc, làm đẹp",1150),("tư vấn thiết kế",1680),("quán ăn",2250),("sản xuất đồ gỗ",1950),("vận tải hàng hóa",2900)):
    g_,t=NG[n]; M("hkd",f"Hộ {n} có doanh thu năm {f(r)} triệu đồng. Thuế GTGT cả năm theo tỷ lệ là",r*g_/100,[(r-1000)*g_/100,r*t/100]+[r*z/100 for z in (1,3,5) if z!=g_],f"Tỷ lệ {g_}% trên toàn bộ doanh thu: {f(r*g_/100)}.",R)
for n,r in (("bán tạp hóa",1700),("bán vật liệu xây dựng",2300),("cắt tóc, làm đẹp",1350),("quán ăn",1840),("sản xuất đồ gỗ",2700),("tư vấn thiết kế",2050)):
    g_,t=NG[n]; b=(r-1000)*t/100; M("hkd",f"Hộ {n} có doanh thu năm 2026 là {f(r)} triệu đồng, chọn nộp TNCN theo tỷ lệ. Thuế TNCN sau khi giảm 30% là",b*.7,[b,r*t/100*.7,r*t/100],f"({f(r)} − 1.000) × {f(t)}% = {f(b)}; còn {f(b*.7)} sau giảm.",R)
for n,r in (("bán tạp hóa",2050),("quán ăn",1460),("vận tải hàng hóa",2360),("tư vấn thiết kế",1240)):
    g_,t=NG[n]; a,b=r*g_/100,(r-1000)*t/100; M("hkd",f"Hộ {n}, doanh thu năm 2026 {f(r)} triệu đồng, nộp TNCN theo tỷ lệ. Tổng GTGT và TNCN phải nộp sau giảm theo NĐ 398/2026 là",a+b*.7,[a+b,(a+b)*.7,a+r*t/100*.7],f"GTGT {f(a)} + TNCN {f(b)} × 70% = {f(a+b*.7)}.",R)
for r,c in ((2800,2550),(4800,4100),(9500,8700),(18000,16500),(48000,45200),(75000,71000)):
    k=15 if r<=3000 else 17 if r<=50000 else 20; b=(r-c)*k/100; gi=r<=10000
    M("hkd",f"Hộ kinh doanh năm 2026 doanh thu {f(r)} triệu đồng, chi phí hợp lệ {f(c)} triệu đồng, nộp TNCN theo thu nhập. Thuế TNCN còn phải nộp là",b*(.7 if gi else 1),[b if gi else b*.7,(r-c)*(20 if k!=20 else 17)/100,(r-c-1000)*k/100 if r-c>1000 else (r-c)*.1],f"({f(r)} − {f(c)}) × {k}% = {f(b)}"+("; giảm 30%." if gi else "; doanh thu trên 10 tỷ, không giảm."),R)
for r in (1080,1900,3400): M("hkd",f"Cá nhân cho thuê nhà, tổng doanh thu năm {f(r)} triệu đồng. Thuế TNCN trước khi xét giảm là",(r-1000)*.05,[r*.05,(r-1000)*.02,r*.02],f"({f(r)} − 1.000) × 5% = {f((r-1000)*.05)}.",R)
for a,b in ((900,700),(1500,600),(400,1100)):
    v=(a*.5+(b-1000)*2)/100 if b>=1000 else (a-(1000-b))*.5/100
    M("hkd",f"Hộ có doanh thu bán hàng hóa {f(a)} triệu đồng và dịch vụ {f(b)} triệu đồng trong năm, chọn trừ 01 tỷ vào ngành có lợi nhất trước. Thuế TNCN theo tỷ lệ, chưa giảm, là",v,[a*.005+b*.02,(a+b-1000)*.02,(a+b)*.005],"Trừ vào dịch vụ (tỷ lệ 2%) trước, phần còn lại trừ vào bán hàng (0,5%).",R)
for t in ((500,300,150),(700,450,200),(350,350,250)):
    s=sum(t); T("hkd",f"Cá nhân cho thuê 3 bất động sản với doanh thu năm lần lượt {t[0]}, {t[1]}, {t[2]} triệu đồng. Nghĩa vụ thuế TNCN là",("Không phải nộp vì tổng doanh thu không quá 01 tỷ" if s<=1000 else f"Nộp {f((s-1000)*.05)} triệu đồng"),[("Nộp "+f(s*.05)+" triệu đồng"),("Không phải nộp vì từng căn dưới 01 tỷ" if s>1000 else "Nộp vì có từ 3 bất động sản"),f"Nộp {f(max(t)*.05)} triệu đồng"],f"Cộng doanh thu các hợp đồng: {s} triệu; mức trừ 1.000 triệu tính một lần.",R)
for r,c in ((2000,1900),(2900,2300)):
    a=(r-1000)*.005; b=(r-c)*.15; T("hkd",f"Hộ bán hàng hóa năm 2026 doanh thu {f(r)} triệu đồng, chi phí hợp lệ {f(c)} triệu đồng. Cách nộp TNCN có lợi hơn (chưa xét giảm) là",f"Theo tỷ lệ: {f(a)} triệu đồng" if a<b else f"Theo thu nhập: {f(b)} triệu đồng",[f"Theo thu nhập: {f(b)} triệu đồng" if a<b else f"Theo tỷ lệ: {f(a)} triệu đồng",f"Theo tỷ lệ: {f(r*.005)} triệu đồng",f"Theo thu nhập: {f((r-c)*.17)} triệu đồng"],f"Tỷ lệ: (doanh thu − 1.000) × 0,5% = {f(a)}. Thu nhập: ({f(r)} − {f(c)}) × 15% = {f(b)}.",R)
for r,c in ((1500,1495),(1800,1780)):
    a=(r-1000)*.02; b=(r-c)*.15; T("hkd",f"Hộ dịch vụ năm 2026 doanh thu {f(r)} triệu đồng, chi phí hợp lệ {f(c)} triệu đồng. Cách nộp TNCN có lợi hơn (chưa xét giảm) là",f"Theo thu nhập: {f(b)} triệu đồng",[f"Theo tỷ lệ: {f(a)} triệu đồng",f"Theo tỷ lệ: {f(r*.02)} triệu đồng",f"Theo thu nhập: {f((r-c)*.2)} triệu đồng"],f"Tỷ lệ: (doanh thu − 1.000) × 2% = {f(a)}. Thu nhập: ({f(r)} − {f(c)}) × 15% = {f(b)}.",R)
for a,b in ((300,40),(520,65)):
    M("hkd",f"Cá nhân có doanh thu cả năm trên 01 tỷ bán hàng hóa. Tháng này sàn thương mại điện tử thu hộ {f(a)} triệu đồng tiền hàng. Sàn khấu trừ thuế GTGT theo tỷ lệ 1% là",a*.01,[a*.05,a*.03,a*.005],f"Hàng hóa 1%: {f(a)} × 1% = {f(a*.01)}.",R)

# ---------------- NHÀ THẦU
R="Khoản 3 Điều 12 NĐ 320/2025/NĐ-CP; TT 20/2026/TT-BTC; TT 69/2025/TT-BTC"
TL=(1,2,5,10)
for n,x,t in (("tư vấn quản lý",1140,5),("bản quyền nhãn hiệu",540,10),("vận tải quốc tế",1470,2),("quản lý khách sạn",2700,10),("thuê thiết bị",665,5),("lãi vay",1710,5),("xây dựng có bao thầu",4900,2),("chuyển giao công nghệ",1260,10)):
    v=x/(1-t/100); M("ntnn",f"Hợp đồng net trả nhà thầu nước ngoài {f(x)} triệu đồng tiền {n}, tỷ lệ TNDN {t}%. Doanh thu tính thuế TNDN là",v,[x*(1+t/100),x,x*(1-t/100)],f"{f(x)} / (1 − {t}%) = {f(v)}.",R)
for n,x,t in (("tư vấn kỹ thuật",430,5),("bản quyền phần mềm",880,10),("thuê tàu biển",2600,2),("lãi vay",640,5),("vận tải",1550,2),("quản lý nhà hàng",730,10),("thuê máy móc",390,5),("chuyển giao công nghệ",1200,10)):
    M("ntnn",f"Nhà thầu nước ngoài có doanh thu tính thuế TNDN {f(x)} triệu đồng tiền {n}. Thuế TNDN theo tỷ lệ là",x*t/100,[x*z/100 for z in TL if z!=t],f"Tỷ lệ {t}%: {f(x*t/100)}.",R)
for n,x,g_ in (("dịch vụ tư vấn",800,5),("vận tải nội địa",600,3),("xây dựng có bao thầu nguyên vật liệu",3000,3),("lắp đặt không bao thầu nguyên vật liệu",450,5),("hoạt động kinh doanh khác",700,2)):
    M("ntnn",f"Nhà thầu nước ngoài nộp thuế theo tỷ lệ, doanh thu tính thuế GTGT {f(x)} triệu đồng từ {n}. Thuế GTGT là",x*g_/100,[x*.1]+[x*z/100 for z in (1,2,3,5) if z!=g_][::-1],f"Tỷ lệ GTGT {g_}%: {f(x*g_/100)}.",R)
for n,x,g_,t in (("tư vấn",1805,5,5),("dịch vụ kỹ thuật",722,5,5),("quản lý khách sạn",1710,5,10),("vận tải nội địa",950.6,3,2)):
    b=x/(1-t/100); c=b/(1-g_/100); v=b*t/100+c*g_/100
    M("ntnn",f"Hợp đồng net {f(x)} triệu đồng cho {n}, tỷ lệ GTGT {g_}%, TNDN {t}%. Tổng thuế nhà thầu bên Việt Nam nộp thay là",v,[x*(g_+t)/100,b*(g_+t)/100,x/(1-(g_+t)/100)*(g_+t)/100],f"TNDN: {f(b)} × {t}% = {f(b*t/100)}. GTGT: {f(c)} × {g_}% = {f(c*g_/100)}. Tổng {f(v)}.",R)
    M("ntnn",f"Hợp đồng net {f(x)} triệu đồng cho {n}, tỷ lệ GTGT {g_}%, TNDN {t}%. Doanh thu tính thuế GTGT là",c,[x,b,x/(1-g_/100)],f"Bước 1: {f(x)} / (1 − {t}%) = {f(b)}. Bước 2: / (1 − {g_}%) = {f(c)}.",R)
for x,g_,t in ((1000,5,5),(2000,3,2),(600,5,10)):
    a=x*g_/100; b=(x-a)*t/100
    M("ntnn",f"Hợp đồng gross {f(x)} triệu đồng đã gồm mọi loại thuế, tỷ lệ GTGT {g_}%, TNDN {t}%. Đề cho doanh thu tính TNDN là giá đã trừ GTGT. Số thực trả nhà thầu là",x-a-b,[x*(1-(g_+t)/100),x-a,x-b],f"GTGT {f(a)}; TNDN ({f(x)} − {f(a)}) × {t}% = {f(b)}; thực trả {f(x-a-b)}.",R)
for a,b in ((2000,300),(5000,800)):
    M("ntnn",f"Hợp đồng nhà thầu tách riêng máy móc {f(a)} triệu đồng và dịch vụ lắp đặt, hướng dẫn {f(b)} triệu đồng (doanh thu tính TNDN; hàng hóa 1%, dịch vụ 5%). Thuế TNDN là",a*.01+b*.05,[(a+b)*.05,(a+b)*.02,(a+b)*.01],f"{f(a)} × 1% + {f(b)} × 5% = {f(a*.01+b*.05)}.",R)
    M("ntnn",f"Hợp đồng nhà thầu gồm máy móc kèm dịch vụ, tổng doanh thu tính thuế {f(a+b)} triệu đồng, KHÔNG tách được giá trị từng phần. Thuế TNDN là",(a+b)*.02,[(a+b)*.05,(a+b)*.01,(a+b)*.1],f"Dịch vụ kèm hàng hóa không tách riêng: 2% × {f(a+b)}.",R)
for x in (15000,4200): M("ntnn",f"Tổ chức nước ngoài mua vốn góp {f(x*.8)} triệu đồng, bán lại {f(x)} triệu đồng. Thuế TNDN là",x*.02,[x*.2*.2,x*.001,x*.8*.02],f"2% trên doanh thu chuyển nhượng: {f(x*.02)}, không tính trên lãi.",R)
for x in (20000,7600): M("ntnn",f"Quỹ đầu tư nước ngoài bán cổ phiếu niêm yết thu {f(x)} triệu đồng. Thuế TNDN là",x*.001,[x*.02,x*.05,x*.01],f"0,1% × {f(x)} = {f(x*.001)}.",R)
for x,cp in ((475,95),(760,190)):
    s=x+cp; v=s/.95*.05; M("ntnn",f"Hợp đồng tư vấn net {f(x)} triệu đồng, bên Việt Nam còn chịu vé máy bay, khách sạn cho chuyên gia {f(cp)} triệu đồng. Thuế TNDN (5%) nộp thay là",v,[x/.95*.05,s*.05,x*.05],f"Doanh thu = ({f(x)} + {f(cp)}) / 0,95 = {f(s/.95)}; × 5% = {f(v)}.",R)

# ---------------- THUẾ KHÁC
R="Luật Thuế TTĐB 66/2025/QH15 (VBHN 111)"
for n,x,t in (("bia lon",8250,65),("rượu vodka 39,5 độ",1155,65),("rượu mùi 17 độ",810,35),("điều hòa 30.000 BTU",5500,10),("mô tô 175 cm³",3600,20),("ô tô 5 chỗ 1.500 cm³",27000,35),("ô tô 7 chỗ 2.000 cm³",42000,40),("bài lá",140,40)):
    b=x/(1+t/100); M("khac",f"Năm 2026, cơ sở sản xuất bán {n}, doanh thu chưa GTGT {f(x)} triệu đồng, thuế suất TTĐB {t}%, không có thuế BVMT. Thuế TTĐB phải nộp là",b*t/100,[x*t/100,b,(x-b)*.9],f"Giá tính thuế {f(x)} / {f(1+t/100)} = {f(b)}; × {t}% = {f(b*t/100)}.",R)
for n,x,t in (("karaoke",520,30),("mát-xa",260,30),("đặt cược",910,30),("xổ số",2300,15)):
    b=x/(1+t/100); M("khac",f"Cơ sở kinh doanh {n} có doanh thu chưa GTGT {f(x)} triệu đồng, thuế suất TTĐB {t}%. Giá tính thuế TTĐB là",b,[x,x*(1-t/100),b*t/100],f"{f(x)} / {f(1+t/100)} = {f(b)}.",R)
for n,x,k,t in (("bia",1000,35,65),("ô tô 5 chỗ 2.500 cm³",6000,50,50),("du thuyền",9000,10,30),("ô tô điện 5 chỗ",7000,50,3)):
    a=x*k/100; b=(x+a)*t/100; M("khac",f"Năm 2026 nhập khẩu {n}, trị giá tính thuế nhập khẩu {f(x)} triệu đồng, thuế nhập khẩu {k}%, TTĐB {t}%, GTGT 10%. Tổng thuế khâu nhập khẩu là",a+b+(x+a+b)*.1,[a+b,x*(k+t+10)/100,a+b+x*.1],f"NK {f(a)}; TTĐB {f(b)}; GTGT {f((x+a+b)*.1)}.",R+"; Luật Thuế GTGT")
R="Luật Thuế xuất khẩu, thuế nhập khẩu 107/2016/QH13"
for q,g_,t in ((500,12,20),(1200,3.5,15),(80,45,30)): M("khac",f"Nhập khẩu {f(q)} sản phẩm, giá CIF {f(g_)} triệu đồng/sản phẩm, thuế suất thuế nhập khẩu {t}%. Thuế nhập khẩu là",q*g_*t/100,[q*g_,q*g_*(1+t/100),q*g_*t/100*1.1],f"{f(q)} × {f(g_)} × {t}% = {f(q*g_*t/100)}.",R)
for a,b,c,t in ((1800,150,50,10),(600,60,20,25)): M("khac",f"Lô hàng nhập khẩu giá FOB {f(a)} triệu đồng, cước quốc tế {b}, bảo hiểm {c} triệu đồng, thuế suất nhập khẩu {t}%. Thuế nhập khẩu là",(a+b+c)*t/100,[a*t/100,(a+b)*t/100,(a-b-c)*t/100],f"CIF = {f(a+b+c)}; × {t}% = {f((a+b+c)*t/100)}.",R)
for a,b,t in ((2200,200,5),(900,60,10)): M("khac",f"Hàng xuất khẩu giá CIF {f(a)} triệu đồng, trong đó cước và bảo hiểm quốc tế {b} triệu đồng, thuế suất xuất khẩu {t}%. Thuế xuất khẩu là",(a-b)*t/100,[a*t/100,(a+b)*t/100,b*t/100],f"Tính theo FOB: {f(a)} − {b} = {f(a-b)}; × {t}% = {f((a-b)*t/100)}.",R)
R="Luật Thuế BVMT 57/2010/QH12; NQ 109/2025/UBTVQH15"
for n,q,m in (("dầu diesel",90000,1000),("nhiên liệu bay",200000,1500),("dầu hỏa",70000,600)): M("khac",f"Năm 2026, doanh nghiệp đầu mối nhập khẩu {f(q)} lít {n}. Thuế BVMT là",q*m/1e6,[q*z/1e6 for z in (2000,1000,600,1500) if z!=m],f"{f(q)} × {f(m)} đồng = {f(q*m/1e6)} triệu.",R)
for q,e in ((100000,5),(300000,10)): M("khac",f"Năm 2026, doanh nghiệp bán {f(q)} lít xăng E{e} (chứa {e}% etanol), mức thuế BVMT của xăng 2.000 đồng/lít. Thuế BVMT là",q*(1-e/100)*2000/1e6,[q*2000/1e6,q*e/100*2000/1e6,q*(1-e/100)*1000/1e6],f"Chỉ tính phần xăng hóa thạch {100-e}%: {f(q*(1-e/100))} lít × 2.000.",R)
R="Luật Thuế tài nguyên (VBHN 23)"
for n,q,g_,u,t in (("cát",18000,130,110,12),("đất san lấp",80000,45,55,7),("sỏi",9000,240,240,10),("đá xây dựng",25000,160,190,8)):
    p=max(g_,u); v=q*p*t/1e5; M("khac",f"Khai thác và bán {f(q)} m³ {n}, giá bán chưa GTGT {g_}.000 đồng/m³, giá UBND cấp tỉnh {u}.000 đồng/m³, thuế suất {t}%. Thuế tài nguyên là",v,[q*min(g_,u)*t/1e5,v*1.1,q*(g_+u)/2*t/1e5],f"Lấy giá cao hơn: {p}.000 đồng; {f(q)} × {p}.000 × {t}% = {f(v)} triệu.",R)
for a,b,c,v in ((200,120,150,90),(500,350,260,180)):
    kt=c*b/a; r=v+100; M("khac",f"Nhập khẩu {a} máy, TTĐB đã nộp khâu nhập khẩu {c} triệu đồng. Trong kỳ bán {b} máy, TTĐB tính khâu bán ra {r} triệu đồng. TTĐB còn phải nộp là",r-kt,[r,abs(r-c),kt],f"Khấu trừ theo số đã bán: {c} × {b}/{a} = {f(kt)}; {r} − {f(kt)} = {f(r-kt)}.","Luật Thuế TTĐB 66/2025/QH15 (VBHN 111)")
