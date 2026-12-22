# Bản 13 (22/12/2026): tóm tắt đầy đủ từng sắc thuế, bài tự luận viết lời giải, bổ sung trắc nghiệm để thi thử theo sắc thuế không trùng.
# Chạy: python3 tools/ban13/build.py  (chạy lại nhiều lần cho cùng kết quả)
import json, os, random, re, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H); sys.dont_write_bytecode = True
D = os.path.join(H, "..", "..", "data", "dai-ly-thue")
def save(o, n):
    with open(os.path.join(D, n), "w", encoding="utf-8") as f: json.dump(o, f, ensure_ascii=False, indent=1)
def load(n): return json.load(open(os.path.join(D, n), encoding="utf-8"))
rd = lambda n: open(os.path.join(H, n), encoding="utf-8").read().splitlines()

# ---- 1. Tóm tắt
topics, cur = {}, None
for l in rd("tomtat.txt"):
    l = l.strip()
    if not l: continue
    if l.startswith("@@"):
        t, intro, ref = l[2:].split("|", 2); cur = topics[t] = {"intro": intro, "ref": ref, "sections": []}
    elif l.startswith("# "): cur["sections"].append({"h": l[2:], "items": []})
    else: assert l.startswith("- "), l; cur["sections"][-1]["items"].append(l[2:])
save({"topics": topics}, "tom-tat-thue.json")

# ---- 2. Trắc nghiệm
rng = random.Random(13); Q = {"thue": [], "ketoan": []}; cnt = {}
def add(topic, q, ans, wrongs, ex, ref):
    wrongs = list(wrongs); assert len({ans, *wrongs}) == 4, (q, ans, wrongs)
    cnt[topic] = cnt.get(topic, 0) + 1
    o = [ans] + wrongs; rng.shuffle(o)
    Q["ketoan" if topic in ("nghiepvu", "bctc") else "thue"].append(dict(id=f"b13-{topic}-{cnt[topic]}", topic=topic, q=q, options=o, answer=o.index(ans), explain=ex, ref=ref))
for l in rd("tracnghiem.txt"):
    if l.startswith("@@"): cur = l[2:]; continue
    p = l.split("|"); add(cur, p[0] if p[0].endswith("?") else p[0] + ":", p[1], p[2:5], p[5], p[6])
def f(x):
    s = f"{round(x, 3):,.3f}".rstrip("0").rstrip("."); return s.replace(",", "X").replace(".", ",").replace("X", ".")
def M(topic, q, v, ws, ex, ref):
    out = []
    for w in list(ws) + [v * 1.5, v * .8, v * 1.2, v * 2]:
        if w > 0 and f(w) != f(v) and f(w) not in out: out.append(f(w))
    u = " triệu đồng"; add(topic, q, f(v) + u, [w + u for w in out[:3]], ex, ref)

HK = "NĐ 68/2026/NĐ-CP; Luật Thuế GTGT; Điều 7 Luật Thuế TNCN 109/2025/QH15; NĐ 398/2026/NĐ-CP"
N1, N2, N3 = ("bán hàng hóa", 1, .5), ("sửa chữa, dịch vụ không bao thầu nguyên vật liệu", 5, 2), ("vận tải", 3, 1.5)
for (n, g, t), r in ((N1, 2400), (N2, 1300), (N3, 1850)):
    M("hkd", f"Hộ kinh doanh {n} có doanh thu năm {f(r)} triệu đồng. Thuế GTGT phải nộp là:", r*g/100, [(r-1000)*g/100, r*t/100, (r-1000)*t/100], f"GTGT tính trên toàn bộ doanh thu: {f(r)} × {g}%. Không trừ 1 tỷ đồng.", HK)
for (n, g, t), r in ((N1, 2900), (N2, 1900), (N3, 2600), (N2, 1450)):
    b = (r-1000)*t/100
    M("hkd", f"Hộ kinh doanh {n} có doanh thu năm 2026 là {f(r)} triệu đồng, nộp TNCN theo tỷ lệ {f(t)}%. Thuế TNCN còn phải nộp sau khi giảm 30% là:", b*.7, [b, r*t/100*.7, r*t/100], f"({f(r)} − 1.000) × {f(t)}% = {f(b)}; giảm 30% còn {f(b*.7)}.", HK)
for (n, g, t), r in ((N1, 1600), (N2, 2100), (N3, 1700)):
    a, b = r*g/100, (r-1000)*t/100
    M("hkd", f"Hộ kinh doanh {n}, doanh thu năm 2026 là {f(r)} triệu đồng, tỷ lệ GTGT {g}%, TNCN {f(t)}%. Tổng thuế phải nộp sau khi giảm theo NĐ 398/2026 là:", a+b*.7, [(a+b)*.7, a+b, a+r*t/100], f"GTGT {f(a)} (không giảm) + TNCN {f(b)} × 70% = {f(a+b*.7)}.", HK)
for r, c, k in ((2500, 2100, 15), (6000, 5300, 17), (12000, 11000, 17), (60000, 57500, 20)):
    b = (r-c)*k/100; red = r <= 10000
    M("hkd", f"Hộ kinh doanh có doanh thu năm 2026 là {f(r)} triệu đồng, chi phí hợp lệ {f(c)} triệu đồng, tính TNCN theo thu nhập. Thuế TNCN phải nộp (sau khi giảm 30% nếu đủ điều kiện) là:", b*(.7 if red else 1), [b if red else b*.7, (r-c)*(20 if k == 17 else 17)/100, (r-c)*.15*(1 if k != 15 else 1.4)], f"({f(r)} − {f(c)}) × {k}% = {f(b)}" + (f"; doanh thu không quá 10 tỷ nên giảm 30% còn {f(b*.7)}." if red else "; doanh thu trên 10 tỷ nên không được giảm 30%."), HK)
for r in (1500, 2200, 1240):
    b = (r-1000)*.05
    M("hkd", f"Cá nhân cho thuê nhà có tổng doanh thu năm 2026 là {f(r)} triệu đồng. Thuế TNCN trước khi xét giảm là:", b, [r*.05, b*.7, r*.02], f"Cho thuê bất động sản: ({f(r)} − 1.000) × 5% = {f(b)}.", HK)
for a, b in ((1200, 900), (700, 800), (2000, 500)):
    v = a*.01+b*.05
    M("hkd", f"Hộ kinh doanh có doanh thu bán hàng hóa {f(a)} triệu đồng và doanh thu dịch vụ {f(b)} triệu đồng trong năm. Tổng thuế GTGT là:", v, [(a+b)*.05, (a+b)*.01, a*.005+b*.02], f"Tính riêng từng ngành trên toàn bộ doanh thu: {f(a)} × 1% + {f(b)} × 5% = {f(v)}.", HK)

NT = "Khoản 3 Điều 12 NĐ 320/2025/NĐ-CP; TT 20/2026/TT-BTC; TT 69/2025/TT-BTC"
for n, x, t in (("lãi tiền vay", 800, 5), ("lãi tiền vay", 1250, 5), ("tiền bản quyền phần mềm", 640, 10), ("tiền bản quyền nhãn hiệu (đề cho không chịu GTGT)", 450, 10)):
    M("ntnn", f"Công ty trả cho tổ chức nước ngoài {n} {f(x)} triệu đồng, giá đã gồm thuế, khoản này không chịu GTGT. Thuế TNDN nhà thầu khấu trừ là:", x*t/100, [x/(1-t/100)*t/100, x*(15-t)/100, x*.02], f"Giá đã gồm thuế: {f(x)} × {t}% = {f(x*t/100)}.", NT)
for n, x, t in (("tư vấn", 760, 5), ("bản quyền phần mềm", 1350, 10), ("quản lý khách sạn", 1800, 10), ("vận tải", 980, 2), ("thuê máy thi công", 285, 5), ("lãi tiền vay", 570, 5)):
    v = x/(1-t/100)*t/100
    M("ntnn", f"Hợp đồng net trả nhà thầu nước ngoài {f(x)} triệu đồng tiền {n}, tỷ lệ TNDN {t}%. Thuế TNDN bên Việt Nam nộp thay là:", v, [x*t/100, x*(1+t/100)*t/100, x/(1-t/100)*(t+1)/100], f"Doanh thu tính thuế = {f(x)} / (1 − {t}%) = {f(x/(1-t/100))}; TNDN = {f(v)}.", NT)
for n, x, g, t in (("tư vấn", 950, 5, 5), ("đào tạo tại Việt Nam", 361, 5, 5), ("quản lý nhà hàng", 855, 5, 10), ("xây dựng có bao thầu nguyên vật liệu", 1901.2, 3, 2), ("vận tải trong nước", 475.3, 3, 2)):
    b = x/(1-t/100); c = b/(1-g/100); v = c*g/100
    M("ntnn", f"Hợp đồng net trả nhà thầu nước ngoài {f(x)} triệu đồng cho dịch vụ {n}, tỷ lệ GTGT {g}%, TNDN {t}%. Thuế GTGT nộp thay là:", v, [x*g/100, b*g/100, x/(1-g/100)*g/100], f"Doanh thu tính TNDN = {f(x)} / (1 − {t}%) = {f(b)}; doanh thu tính GTGT = {f(b)} / (1 − {g}%) = {f(c)}; GTGT = {f(v)}.", NT)
for n, x, t, w in (("bán hàng hóa", 3200, 1, 2), ("xây dựng, lắp đặt", 2600, 2, 5), ("cho thuê thiết bị", 340, 5, 2), ("cho thuê tàu biển", 5400, 2, 5), ("chuyển nhượng vốn", 9000, 2, 20)):
    M("ntnn", f"Nhà thầu nước ngoài có doanh thu {n} {f(x)} triệu đồng (giá đã gồm TNDN, chưa gồm GTGT). Thuế TNDN theo tỷ lệ là:", x*t/100, [x*w/100, x*.1, x*.001], f"Tỷ lệ TNDN {t}%: {f(x)} × {t}% = {f(x*t/100)}.", NT)
for x in (900, 2400):
    M("ntnn", f"Công ty vay của tổ chức nước ngoài, tiền lãi kỳ này {f(x)} triệu đồng đã gồm thuế. Số tiền thực trả cho bên cho vay là:", x*.95, [x*.9, x, x*.9025], f"Khấu trừ TNDN 5%: {f(x)} − {f(x*.05)} = {f(x*.95)}. Lãi vay không chịu GTGT.", NT)

TT = "Luật Thuế TTĐB 66/2025/QH15 (VBHN 111)"
for n, x, t in (("bia", 3300, 65), ("rượu 38 độ", 4950, 65), ("rượu vang 13 độ", 2700, 35), ("điều hòa 36.000 BTU", 6600, 10)):
    v = x/(1+t/100)*t/100
    M("khac", f"Cơ sở sản xuất bán {n}, doanh thu chưa có GTGT {f(x)} triệu đồng (đã gồm TTĐB), thuế suất TTĐB {t}%, không có thuế BVMT. Thuế TTĐB là:", v, [x*t/100, x/(1+t/100), x/(1+t/100)*t/100*1.1], f"Giá tính thuế = {f(x)} / {f(1+t/100)} = {f(x/(1+t/100))}; TTĐB = × {t}% = {f(v)}.", TT)
for n, x, k, t in (("ô tô 7 chỗ", 5000, 50, 40), ("rượu vang", 800, 50, 35), ("mô tô 300 cm³", 1200, 40, 20)):
    v = x*(1+k/100)*t/100
    M("khac", f"Nhập khẩu {n}, trị giá tính thuế nhập khẩu {f(x)} triệu đồng, thuế suất nhập khẩu {k}%, TTĐB {t}%. Thuế TTĐB khâu nhập khẩu là:", v, [x*t/100, x*(k+t)/100, x*(1+k/100)*(1+t/100)*.1], f"({f(x)} + {f(x*k/100)} thuế NK) × {t}% = {f(v)}.", TT)
for n, x, k, t in (("điều hòa 30.000 BTU", 2000, 20, 10), ("rượu 40 độ", 600, 50, 65), ("ô tô 5 chỗ", 8000, 50, 50)):
    b = x*(1+k/100)*(1+t/100); v = b*.1
    M("khac", f"Nhập khẩu {n}, trị giá tính thuế nhập khẩu {f(x)} triệu đồng, thuế suất nhập khẩu {k}%, TTĐB {t}%, GTGT 10%. Thuế GTGT khâu nhập khẩu là:", v, [x*.1, x*(1+k/100)*.1, x*(1+k/100+t/100)*.1], f"Giá tính GTGT gồm thuế NK và TTĐB: {f(b)} × 10% = {f(v)}.", "Luật Thuế GTGT (VBHN 114); " + TT)
for n, q, m in (("xăng không pha etanol", 250000, 2000), ("dầu diesel", 480000, 1000), ("dầu hỏa", 150000, 600)):
    v = q*m/1e6
    M("khac", f"Doanh nghiệp đầu mối nhập khẩu {f(q)} lít {n}, mức thuế BVMT năm 2026 là {f(m)} đồng/lít. Thuế BVMT phải nộp là:", v, [v*.1, v*2, v*1.1], f"{f(q)} × {f(m)} đồng = {f(v)} triệu đồng; mức thuế tuyệt đối, thu một lần.", "Luật Thuế BVMT 57/2010/QH12; NQ 109/2025/UBTVQH15")
for n, q, g, u, t in (("cát xây dựng", 30000, 150, 180, 12), ("đất san lấp", 50000, 60, 50, 7), ("đá", 12000, 210, 200, 10)):
    p = max(g, u); v = q*p*1000*t/100/1e6
    M("khac", f"Doanh nghiệp khai thác và bán {f(q)} m³ {n}, giá bán chưa GTGT {g}.000 đồng/m³, giá UBND cấp tỉnh quy định {u}.000 đồng/m³, thuế suất tài nguyên {t}%. Thuế tài nguyên là:", v, [q*min(g, u)*1000*t/100/1e6, v*1.1, q*p*1000*.1/1e6 if t != 10 else v*.9], f"Lấy giá cao hơn giữa giá bán và giá UBND: {p}.000 đồng. {f(q)} × {p}.000 × {t}% = {f(v)} triệu đồng.", "Luật Thuế tài nguyên (VBHN 23)")
for n, x, t in (("vũ trường", 700, 40), ("sân golf", 3600, 20), ("casino", 5400, 35)):
    v = x/(1+t/100)*t/100
    M("khac", f"Cơ sở kinh doanh {n} có doanh thu dịch vụ chưa GTGT {f(x)} triệu đồng (đã gồm TTĐB), thuế suất TTĐB {t}%. Thuế TTĐB phải nộp là:", v, [x*t/100, x/(1+t/100), x*t/100*.9], f"Giá tính thuế = {f(x)} / {f(1+t/100)} = {f(x/(1+t/100))}; TTĐB = {f(v)}.", TT)
M("khac", "Nhập khẩu 100 điều hòa, TTĐB đã nộp khâu nhập khẩu 60 triệu đồng. Trong kỳ bán 70 máy, TTĐB tính khâu bán ra 55 triệu đồng. Thuế TTĐB phải nộp khâu bán ra là:", 13, [55, 0.001, 25], "Chỉ khấu trừ TTĐB của số hàng đã bán: 60 × 70% = 42; 55 − 42 = 13.", TT)
Q["thue"][-1]["options"] = [("0 đồng" if o.startswith("0,001") else o) for o in Q["thue"][-1]["options"]]
save({"questions": Q["thue"]}, "bo-sung-thue-5.json"); save({"questions": Q["ketoan"]}, "bo-sung-ketoan-2.json")

# ---- 3. Bài tự luận: gắn chuyên đề cho bài cũ, thêm bài mới viết lời giải
from tuluan import ES
TP = {"tl-gtgt-01":"gtgt","tl-gtgt-02":"gtgt","tl-gtgt-03":"gtgt","tl-tndn-01":"tndn","tl-tndn-02":"tndn","tl-tong-01":"tndn","tl-nd441-01":"tndn","tl-tncn-01":"tncn","tl-tncn-02":"tncn","tl-nguong-01":"tncn","tl-ttdb-01":"khac","tl-nk-01":"khac","tl-hkd-01":"hkd",
      "tl-dk-01":"nghiepvu","tl-gt-01":"nghiepvu","tl-gt-02":"nghiepvu","tl-ts-01":"nghiepvu","tl-tg-01":"nghiepvu","tl-hl-01":"nguyentac","tl-ss-01":"nguyentac","tl-lctt-01":"bctc"}
for n, new in (("tu-luan-thue.json", ES), ("tu-luan-ketoan.json", [])):
    old = [e for e in load(n)["essays"] if not e["id"].startswith("tv-")]
    for e in old: e["topic"] = TP[e["id"]]
    save({"essays": old + new}, n)

# ---- 4. Lịch học: bỏ nhắc tới thẻ
p = os.path.join(D, "lich-hoc.json"); s = open(p, encoding="utf-8").read()
s = s.replace("40 câu trắc nghiệm + thẻ đến hạn; ghi sổ bẫy", "40 câu trắc nghiệm + đọc lại tóm tắt chuyên đề; ghi sổ bẫy")
open(p, "w", encoding="utf-8").write(s)

# ---- 5. catalog
p = os.path.join(D, "..", "catalog.json"); c = json.load(open(p, encoding="utf-8"))
c["updated"] = "22/12/2026 (bản 13 – Tóm tắt đầy đủ từng sắc thuế, bài tự luận viết lời giải, thi thử theo sắc thuế không trùng câu)"
for s in c["exams"][0]["subjects"]:
    x = f"data/dai-ly-thue/bo-sung-{'thue-5' if s['id']=='thue' else 'ketoan-2'}.json"
    if x not in s["extra"]: s["extra"].append(x)
    if s["id"] == "thue": s["summary"] = "data/dai-ly-thue/tom-tat-thue.json"
    s["exam"]["topic"] = {"counts": [20, 30], "minutes": 90, "mcqPoints": 40, "exercises": 2, "essays": 1}
json.dump(c, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(cnt)
