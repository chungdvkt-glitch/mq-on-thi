# Cập nhật luật hàng tháng – tháng 01/2027 (chạy 01/01/2027).
# 1) Sửa câu, ghi chú, tóm tắt, tự luận theo văn bản mới (giữ id): hết giảm GTGT 8% từ 01/01/2027; thuế BVMT, TTĐB,
#    nhập khẩu xăng dầu theo NQ 19/2026/QH16, NQ 43, 45, 54/2026/NQ-CP.
# 2) Thay 60 câu + 5 bài tập anh Chung đã thuộc (sao lưu 27/12/2026) bằng câu/bài mới cùng chủ đề (mã <cũ>-m2701),
#    ghi mục cũ vào tools/da_thuoc.json rồi loại khỏi ngân hàng (tools/ap_dung_da_thuoc.py).
# 3) Câu, bài tập, ghi chú, thẻ mới từ văn bản mới -> data/dai-ly-thue/bo-sung-thue-11.json.
# Chạy lại nhiều lần vẫn cho cùng kết quả:  python3 tools/thang_2027_01/build.py
import json, os, random, collections, sys
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, "..", ".."); sys.path.insert(0, os.path.join(R, "tools"))
D = lambda *a: os.path.join(R, "data", *a)
load = lambda p: json.load(open(p, encoding="utf-8"))
def dump(o, p):
    # giữ kiểu ghi của file cũ (phap-luat-thue.json ghi một dòng, các file khác thụt lề 1)
    mot_dong = os.path.exists(p) and "\n" not in open(p, encoding="utf-8").read().strip()
    with open(p, "w", encoding="utf-8") as g: json.dump(o, g, ensure_ascii=False, **({} if mot_dong else {"indent": 1}))
ns = {}; exec(open(os.path.join(H, "cau.py"), encoding="utf-8").read(), ns); Q = ns["Q"]
nb = {}; exec(open(os.path.join(H, "baitap.py"), encoding="utf-8").read(), nb); XS = nb["XS"]
CHK = "NotebookLM 01/01/2027"
OUT = "data/dai-ly-thue/bo-sung-thue-11.json"; TAG = "m2701"
XD = "NQ 19/2026/QH16; NQ 43/2026/NQ-CP; NQ 45/2026/NQ-CP; NQ 54/2026/NQ-CP"
LUU_Y_BVMT = " (Đề cho mức thuế để luyện cách tính; thực tế từ 16/4/2026 đến hết 31/3/2027 thuế BVMT xăng, dầu diesel, dầu hỏa, mazut, nhiên liệu bay là 0 đồng/lít theo NQ 19/2026/QH16.)"

cat = load(D("catalog.json")); sub = cat["exams"][0]["subjects"][0]; packs = [sub["file"]] + [x for x in sub["extra"] if x != OUT]

# ---------------- 1) SỬA THEO VĂN BẢN MỚI ----------------
SUA = []  # (file, loại, id, nội dung sửa) cho bảng kê
CHUA_DC = {"b14a-khac-32"}  # NotebookLM 01/01/2027: mức NQ 109/2025 của nhiên liệu bay chưa có nguồn -> giữ nhãn "Cần duyệt lại"
def sua(f, kind, i, **kw):
    p = os.path.join(R, "data", "dai-ly-thue", f); d = load(p)
    arr = d[kind]; it = next(x for x in arr if x["id"] == i)
    mo = kw.pop("_mo")
    for k, v in kw.items():
        if callable(v): v = v(it.get(k))
        it[k] = v
    if i in CHUA_DC: it["review"] = True; it.pop("checked", None)
    else: it["checked"] = CHK; it.pop("review", None) if kind != "notes" else None
    dump(d, p); SUA.append((f, kind, i, mo))
def rep(a, b):
    def f(s):
        if b in s: return s
        assert a in s, (a, s); return s.replace(a, b)
    return f
def add(tail):
    return lambda s: s if tail.strip() in s else s + tail

# GTGT 8%
sua("bo-sung-thue-2.json", "questions", "bs2t-11", _mo="Giải thích: đã hết hạn, không gia hạn, từ 01/01/2027 trở lại 10%",
    explain="Đến hết 31/12/2026 và không được gia hạn; từ 01/01/2027 hàng hóa, dịch vụ trở lại thuế suất 10%.")
sua("bo-sung-thue-6.json", "questions", "b14a-gtgt-23", _mo="Bỏ cụm 'theo quy định đến 21/12/2026'; giải thích: không gia hạn, áp dụng 10%",
    q="Công ty bán bàn ghế gỗ giao hàng ngày 04/01/2027. Thuế suất GTGT là:",
    explain="Mức 8% theo NQ 204/2025/QH15 chỉ áp dụng đến hết 31/12/2026 và không được gia hạn; từ 01/01/2027 áp dụng 10%.",
    ref="Khoản 1 Điều 1 NQ 204/2025/QH15; Luật Thuế GTGT (VBHN 114)")
sua("bo-sung-thue-6.json", "questions", "b14a-gtgt-22", _mo="Giải thích thêm: từ 01/01/2027 hết giảm",
    explain=add(" Từ 01/01/2027 chính sách giảm đã hết, quần áo trở lại 10%."))
sua("phap-luat-thue.json", "questions", "d1g-34", _mo="Lưu ý: chính sách đã hết hiệu lực từ 01/01/2027",
    explain=rep("Lưu ý: chính sách hết hiệu lực sau 31/12/2026, cần kiểm tra lại trước kỳ thi.", "Lưu ý: chính sách đã hết hiệu lực từ 01/01/2027, không được gia hạn."))
sua("phap-luat-thue.json", "notes", "n13", _mo="Dòng giảm 8%: hết hạn 31/12/2026, từ 01/01/2027 trở lại 10%",
    body=rep("• Giảm 2% (10% còn 8%) theo NQ 204/2025/QH15 đến hết 31/12/2026.", "• Giảm 2% (10% còn 8%) theo NQ 204/2025/QH15 chỉ áp dụng đến hết 31/12/2026; không được gia hạn, từ 01/01/2027 trở lại 10%."))
sua("bo-sung-thue-4.json", "notes", "ng-n16", _mo="Dòng 8%: hết hạn, không gia hạn, bỏ cả giảm 20% tỷ lệ % doanh thu",
    body=rep("• Thuế suất 8% (NQ 204/2025): hết ngày 31/12/2026. Đến 21/12/2026 chưa thấy văn bản gia hạn, từ 01/01/2027 trở về 10%.",
             "• Thuế suất 8% (NQ 204/2025): hết ngày 31/12/2026, không được gia hạn; từ 01/01/2027 trở về 10%, cơ sở tính theo tỷ lệ % doanh thu cũng hết giảm 20%."))

# Thuế BVMT xăng dầu
sua("bo-sung-thue-5.json", "questions", "b13-khac-5", _mo="Viết lại theo NQ 19/2026/QH16, NQ 54/2026/NQ-CP: quý I/2027 xăng 0 đồng/lít (cũ: năm 2026 là 2.000)",
    q="Từ 01/01/2027 đến hết 31/3/2027, mức thuế BVMT đối với xăng (trừ etanol) áp dụng là:",
    options=["2.000 đồng/lít", "0 đồng/lít", "4.000 đồng/lít", "3.000 đồng/lít"], answer=1,
    explain="NQ 19/2026/QH16 đưa thuế BVMT xăng về 0 đồng/lít từ 16/4/2026; NQ 43/2026/NQ-CP kéo dài đến 31/12/2026 và NQ 54/2026/NQ-CP kéo dài đến hết 31/3/2027. Trước 16/4/2026 là 2.000 đồng/lít (NQ 109/2025/UBTVQH15).",
    ref=XD)
sua("bo-sung-thue-6.json", "questions", "b14a-khac-31", _mo="Nêu rõ mức 1.000 là theo NQ 109/2025 (trước 16/4/2026); giải thích mức 0 đồng từ 16/4/2026",
    q="Theo NQ 109/2025/UBTVQH15 (áp dụng từ 01/01/2026 đến trước khi NQ 19/2026/QH16 có hiệu lực ngày 16/4/2026), mức thuế BVMT đối với dầu diesel là:",
    explain="NQ 109/2025: xăng 2.000; diesel 1.000; dầu hỏa 600; nhiên liệu bay 1.500. Từ 16/4/2026 đến hết 31/3/2027: xăng, diesel, dầu hỏa, mazut, nhiên liệu bay 0 đồng/lít (NQ 19/2026/QH16, NQ 43/2026/NQ-CP, NQ 54/2026/NQ-CP).",
    ref="NQ 109/2025/UBTVQH15; " + XD)
sua("bo-sung-thue-6.json", "questions", "b14a-khac-32", _mo="Nêu rõ mức 1.500 là theo NQ 109/2025; giải thích mức 0 đồng đến 31/3/2027, sau đó 3.000",
    q="Theo NQ 109/2025/UBTVQH15 (áp dụng từ 01/01/2026 đến trước ngày 16/4/2026), mức thuế BVMT đối với nhiên liệu bay là:",
    explain="NQ 109/2025: nhiên liệu bay 1.500 đồng/lít. Từ 16/4/2026 đến hết 31/3/2027: 0 đồng/lít (NQ 19/2026/QH16, kéo dài bởi NQ 43, 54/2026/NQ-CP). Hết giảm, nếu không có văn bản mới: 3.000 theo NQ 579/2018/UBTVQH14.",
    ref="NQ 109/2025/UBTVQH15; NQ 579/2018/UBTVQH14; " + XD)
sua("bo-sung-thue-6.json", "questions", "b14a-khac-33", _mo="Đổi thành mức khi hết giảm (sau 31/3/2027): 4.000 theo NQ 579/2018 (cũ: 'từ 01/01/2027 là 4.000' không còn đúng)",
    q="Khi hết thời hạn áp dụng mức 0 đồng/lít (sau 31/3/2027), nếu không có văn bản mới, mức thuế BVMT đối với xăng (trừ etanol) trở về theo NQ 579/2018/UBTVQH14 là:",
    explain="Quý I/2027 xăng 0 đồng/lít (NQ 19/2026/QH16, NQ 54/2026/NQ-CP). Hết thời hạn, nếu không gia hạn thì áp dụng biểu thuế NQ 579/2018/UBTVQH14: xăng 4.000 đồng/lít.",
    ref="NQ 579/2018/UBTVQH14; " + XD)
for f, i, a, b in [("bo-sung-thue-5.json", "b13-khac-33", "mức thuế BVMT năm 2026 là", "mức thuế BVMT cho trong đề là"),
                   ("bo-sung-thue-5.json", "b13-khac-34", "mức thuế BVMT năm 2026 là", "mức thuế BVMT cho trong đề là"),
                   ("bo-sung-thue-5.json", "b13-khac-35", "mức thuế BVMT năm 2026 là", "mức thuế BVMT cho trong đề là"),
                   ("bo-sung-thue-6.json", "b14b-khac-24", "Năm 2026, doanh nghiệp đầu mối nhập khẩu 90.000 lít dầu diesel.", "Doanh nghiệp đầu mối nhập khẩu 90.000 lít dầu diesel, mức thuế BVMT cho trong đề là 1.000 đồng/lít."),
                   ("bo-sung-thue-6.json", "b14b-khac-26", "Năm 2026, doanh nghiệp đầu mối nhập khẩu 70.000 lít dầu hỏa.", "Doanh nghiệp đầu mối nhập khẩu 70.000 lít dầu hỏa, mức thuế BVMT cho trong đề là 600 đồng/lít."),
                   ("bo-sung-thue-6.json", "b14b-khac-27", "Năm 2026, doanh nghiệp bán 100.000 lít xăng E5 (chứa 5% etanol), mức thuế BVMT của xăng 2.000 đồng/lít.", "Doanh nghiệp bán 100.000 lít xăng E5 (chứa 5% etanol), mức thuế BVMT của xăng cho trong đề là 2.000 đồng/lít."),
                   ("bo-sung-thue-6.json", "b14b-khac-28", "Năm 2026, doanh nghiệp bán 300.000 lít xăng E10 (chứa 10% etanol), mức thuế BVMT của xăng 2.000 đồng/lít.", "Doanh nghiệp bán 300.000 lít xăng E10 (chứa 10% etanol), mức thuế BVMT của xăng cho trong đề là 2.000 đồng/lít.")]:
    sua(f, "questions", i, _mo="Mức BVMT ghi là 'cho trong đề' (không còn ghi là mức năm 2026); thêm lưu ý mức 0 đồng/lít từ 16/4/2026", q=rep(a, b), explain=add(LUU_Y_BVMT),
        ref=lambda s: s if "19/2026" in s else s + "; NQ 19/2026/QH16")
sua("bo-sung-thue-4.json", "notes", "ng-n26", _mo="Bảng thuế BVMT xăng dầu: 3 giai đoạn (NQ 109/2025; 0 đồng từ 16/4/2026 đến 31/3/2027; NQ 579/2018 khi hết giảm); thêm NQ 63/2026 xóa nợ môn bài",
    body=lambda s: s if "NQ 19/2026" in s else
      "THUẾ BVMT xăng dầu (đồng/lít; mỡ nhờn đồng/kg):\n"
      "• 01/01/2026 đến 15/4/2026 (NQ 109/2025/UBTVQH15): xăng (trừ etanol) 2.000; nhiên liệu bay 1.500; dầu diesel 1.000; dầu hỏa 600; dầu mazut, dầu nhờn, mỡ nhờn 1.000.\n"
      "• Từ 16/4/2026 đến hết 31/3/2027 (NQ 19/2026/QH16, kéo dài bởi NQ 43/2026/NQ-CP và NQ 54/2026/NQ-CP): xăng (trừ etanol), dầu diesel, dầu hỏa, dầu mazut, nhiên liệu bay 0 đồng/lít. Cùng kỳ: thuế TTĐB xăng 0% (NQ 45/2026/NQ-CP, 01/11/2026–31/3/2027); thuế nhập khẩu ưu đãi xăng, dầu 0%.\n"
      "• Hết thời hạn giảm, nếu không có văn bản mới: biểu thuế NQ 579/2018/UBTVQH14: xăng 4.000; nhiên liệu bay 3.000; dầu diesel 2.000; dầu hỏa 1.000; dầu mazut, dầu nhờn 2.000; mỡ nhờn 2.000 đồng/kg.\n"
      + s[s.index("• Khung của Luật"):].replace("Đề thi thường cho sẵn mức thuế trong đề; mức 2027 có thể được điều chỉnh, cần xem lại trước kỳ thi.", "Đề thi thường cho sẵn mức thuế trong đề; kiểm tra văn bản gia hạn sau 31/3/2027.")
      .replace("LỆ PHÍ MÔN BÀI: bỏ từ 01/01/2026.", "LỆ PHÍ MÔN BÀI: bỏ từ 01/01/2026. NQ 63/2026/QH16: xóa nợ lệ phí môn bài và tiền chậm nộp cho người nộp thuế ngừng hoạt động chưa chấm dứt mã số thuế hoặc không hoạt động tại địa chỉ đăng ký tính đến hết 23/10/2026; không phải lập hồ sơ."),
    ref=lambda s: s if "19/2026" in s else s + "; " + XD + "; NQ 63/2026/QH16")

# Xóa nợ thuế: điều kiện đúng theo điểm c khoản 1 Điều 21 Luật 108/2025 (đối chiếu NotebookLM 01/01/2027)
sua("bo-sung-thue-4.json", "notes", "ng-n18", _mo="Sửa điều kiện xóa nợ: nợ quá 10 năm, đã áp dụng cưỡng chế thu hồi giấy chứng nhận ĐKDN, giấy phép mà không thu hồi được (cũ: 'đã cưỡng chế hết biện pháp')",
    body=rep("• Xóa nợ: nợ quá 10 năm, đã cưỡng chế hết biện pháp mà không thu được.",
             "• Xóa nợ (điểm c khoản 1 Điều 21 Luật 108/2025): nợ quá 10 năm kể từ ngày hết thời hạn nộp thuế, đã áp dụng biện pháp cưỡng chế thu hồi giấy chứng nhận đăng ký doanh nghiệp, giấy phép mà không có khả năng thu hồi."))

# Tóm tắt và tự luận (không có id riêng trong bảng kê câu; ghi vào SUA để kê)
tt = load(D("dai-ly-thue", "tom-tat-thue.json")); T = tt["topics"]
def sua_tt(topic, a, b, mo):
    for s in T[topic]["sections"]:
        for k, it in enumerate(s["items"]):
            if b in it: SUA.append(("tom-tat-thue.json", "summary", topic + ": " + s["h"], mo)); return
            if a in it: s["items"][k] = it.replace(a, b); SUA.append(("tom-tat-thue.json", "summary", topic + ": " + s["h"], mo)); return
    raise SystemExit("không thấy " + a)
sua_tt("gtgt", "Giảm còn ==8%== đến hết ==31/12/2026==, trừ viễn thông, tài chính, ngân hàng, bảo hiểm, bất động sản, kim loại, khai khoáng, hàng chịu TTĐB.",
       "Giảm còn ==8%== đến hết ==31/12/2026==, trừ viễn thông, tài chính, ngân hàng, bảo hiểm, bất động sản, kim loại, khai khoáng, hàng chịu TTĐB. **Không được gia hạn: từ ==01/01/2027== trở lại ==10%==.**",
       "Thêm: không gia hạn, từ 01/01/2027 trở lại 10%")
sua_tt("qlt", "**Xóa nợ**: nợ quá ==10 năm==, đã cưỡng chế hết biện pháp.",
       "**Xóa nợ**: nợ quá ==10 năm==, đã áp dụng cưỡng chế **thu hồi giấy chứng nhận đăng ký doanh nghiệp, giấy phép** mà không thu được.",
       "Sửa điều kiện xóa nợ theo điểm c khoản 1 Điều 21 Luật 108/2025")
sua_tt("qlt", "Riêng Điều 13 (thuế hộ, cá nhân kinh doanh) và Điều 26 (hóa đơn điện tử) áp dụng sớm từ ==01/01/2026==.",
       "Riêng Điều 13 (thuế hộ, cá nhân kinh doanh) và việc sử dụng hóa đơn điện tử của hộ, cá nhân kinh doanh tại Điều 26 áp dụng sớm từ ==01/01/2026== (khoản 2 Điều 52).",
       "Nêu rõ phần Điều 26 áp dụng sớm chỉ là hóa đơn điện tử của hộ, cá nhân kinh doanh")
for s in T["khac"]["sections"]:
    if s["h"].startswith("5. Thuế bảo vệ môi trường"):
        for k, it in enumerate(s["items"]):
            if it.startswith("Mức 2026:") or it.startswith("Mức thuế xăng dầu:"):
                s["items"][k] = "Mức thuế xăng dầu: ==01/01–15/4/2026== xăng ==2.000 đ/lít==, diesel ==1.000==, dầu hỏa ==600==, nhiên liệu bay ==1.500== (NQ 109/2025); **từ ==16/4/2026== đến hết ==31/3/2027==: ==0 đồng/lít==** với xăng, diesel, dầu hỏa, mazut, nhiên liệu bay (NQ 19/2026/QH16, NQ 54/2026/NQ-CP); hết giảm thì về NQ 579/2018: xăng ==4.000==, diesel ==2.000==, nhiên liệu bay ==3.000==."
                SUA.append(("tom-tat-thue.json", "summary", "khac: " + s["h"], "Mức BVMT xăng dầu theo 3 giai đoạn"))
dump(tt, D("dai-ly-thue", "tom-tat-thue.json"))
tl = load(D("dai-ly-thue", "tu-luan-thue.json"))
def sua_tl(i, a, b, mo):
    e = next(x for x in tl["essays"] if x["id"] == i); s = json.dumps(e, ensure_ascii=False)
    if b in s: SUA.append(("tu-luan-thue.json", "essays", i, mo)); return
    assert a in s, (i, a); e2 = json.loads(s.replace(a, b)); e.clear(); e.update(e2); SUA.append(("tu-luan-thue.json", "essays", i, mo))
sua_tl("tl-gtgt-01", "kiểm tra lại khi thi năm 2027", "từ 01/01/2027 đã hết giảm, trở lại 10%", "Lưu ý mức 8%: đã hết giảm từ 01/01/2027")
sua_tl("tv17-khac-04", "Lưu ý: mức BVMT xăng dầu năm 2027 có thể được điều chỉnh, xem lại trước kỳ thi.",
       "Lưu ý: thực tế từ 16/4/2026 đến hết 31/3/2027 mức BVMT xăng dầu là 0 đồng/lít (NQ 19/2026/QH16, NQ 54/2026/NQ-CP); đề cho mức thuế để luyện cách tính.", "Lưu ý mức BVMT thực tế 0 đồng/lít đến 31/3/2027")
dump(tl, D("dai-ly-thue", "tu-luan-thue.json"))

# ---------------- 2) + 3) CÂU, BÀI MỚI ----------------
allq = {fn: load(os.path.join(R, fn)) for fn in packs}
ids = {q["id"] for d in allq.values() for k in ("questions", "exercises", "notes", "cards") for q in d.get(k, [])}
old_text = {q["q"].rstrip(":?. ").lower() for d in allq.values() for q in d.get("questions", [])}
rng = random.Random(2701); QN = []; cnt = collections.Counter(); THAY = []
for o, t, q, a, ws, ex, ref in Q:
    assert len({a, *ws}) == 4, q
    k = q.rstrip(":?. ").lower(); assert k not in old_text, ("trùng câu cũ", q); old_text.add(k)
    if o: i = f"{o}-{TAG}"
    else: cnt[t] += 1; i = f"th27-{t}-{cnt[t]:02d}"
    w = ws[:]; rng.shuffle(w); op = w[:]; op.insert(rng.randrange(4), a)
    QN.append(dict(id=i, topic=t, q=q, options=op, answer=op.index(a), explain=ex, ref=ref, checked=CHK))
    if o: THAY.append(("questions", o, i))
XN = []; cx = collections.Counter()
for x in XS:
    o = x.pop("_old")
    if o: i = f"{o}-{TAG}"
    else: cx[x["topic"]] += 1; i = f"th27x-{x['topic']}-{cx[x['topic']]:02d}"
    XN.append(dict(id=i, **x, checked=CHK))
    if o: THAY.append(("exercises", o, i))
NOTES = [
 dict(id="th27-n1", topic="khac", pin=True, title="XĂNG DẦU 2026–2027: thuế BVMT, TTĐB, nhập khẩu",
  body="• NQ 19/2026/QH16 (12/4/2026; hiệu lực 16/4–30/6/2026): thuế BVMT xăng (trừ etanol), dầu diesel, dầu hỏa, dầu mazut, nhiên liệu bay 0 đồng/lít; TTĐB xăng 0%; xăng dầu không phải kê khai, tính nộp GTGT khi bán ra, nhập khẩu nhưng được khấu trừ đầu vào. Chính phủ được rút ngắn hoặc kéo dài thời hạn.\n• NQ 43/2026/NQ-CP (hiệu lực 01/10–31/12/2026): kéo dài phần BVMT, GTGT của NQ 19/2026 và thuế nhập khẩu ưu đãi (NQ 25/2026/NQ-CP, NĐ 72/2026/NĐ-CP) đến hết 31/12/2026; TTĐB xăng theo Luật 66/2025/QH15.\n• NQ 45/2026/NQ-CP (31/10/2026): TTĐB xăng các loại 0% từ 01/11/2026 đến hết 31/3/2027; sau đó theo Luật Thuế TTĐB 66/2025/QH15.\n• NQ 54/2026/NQ-CP (31/12/2026; hiệu lực 01/01/2027): kéo dài đến hết 31/3/2027 thuế BVMT 0 đồng/lít và thuế nhập khẩu ưu đãi 0% (xăng 10% → 0%; diesel, dầu nhiên liệu, nhiên liệu bay, kerosine 7% → 0%). Thuế GTGT xăng dầu theo Luật Thuế GTGT.\n• Hết giảm, nếu không có văn bản mới: BVMT theo NQ 579/2018/UBTVQH14 (xăng 4.000; nhiên liệu bay 3.000; diesel 2.000; dầu hỏa 1.000 đồng/lít).",
  ref=XD + "; NĐ 72/2026/NĐ-CP; NQ 579/2018/UBTVQH14"),
 dict(id="th27-n2", topic="gtgt", pin=True, title="HẾT HIỆU LỰC TỪ 01/01/2027",
  body="• Giảm 2% thuế GTGT (10% còn 8%) theo NQ 204/2025/QH15, NĐ 174/2025/NĐ-CP: hết ngày 31/12/2026, không được gia hạn; trở lại 10%. Cơ sở tính theo tỷ lệ % trên doanh thu hết giảm 20% mức tỷ lệ.\n• Gia hạn nộp thuế, tiền thuê đất năm 2026 (NĐ 245/2026/NĐ-CP): các kỳ gia hạn kết thúc chậm nhất 30/12/2026.\n• Phân bổ thuế GTGT phải nộp cho các địa phương (khoản 2 Điều 74 NĐ 252/2026/NĐ-CP, khoản 2 Điều 100 TT 89/2026/TT-BTC): chỉ thực hiện đến hết 31/12/2026, trừ kinh doanh xổ số điện toán và trường hợp đặc thù.\n• Biên lai giấy tự in, đặt in theo NĐ 123/2020: chỉ dùng tiếp đến 31/12/2026 (Điều 44 NĐ 254/2026/NĐ-CP); từ 01/01/2027 tiêu hủy phần chưa dùng, chuyển sang biên lai điện tử.\n• Xăng dầu không phải kê khai GTGT (NQ 19/2026/QH16): hết 31/12/2026.",
  ref="NQ 204/2025/QH15; NĐ 174/2025/NĐ-CP; NĐ 245/2026/NĐ-CP; khoản 2 Điều 74 NĐ 252/2026/NĐ-CP; Điều 44 NĐ 254/2026/NĐ-CP"),
 dict(id="th27-n3", topic="qlt", title="NQ 63/2026/QH16: xóa nợ lệ phí môn bài, tiền chậm nộp",
  body="• Thông qua 21/11/2026; hiệu lực từ 21/11/2026 đến hết 30/6/2028.\n• Đối tượng: người nộp thuế ngừng hoạt động nhưng chưa hoàn thành thủ tục chấm dứt mã số thuế, hoặc không hoạt động tại địa chỉ đã đăng ký, tính đến hết 23/10/2026, do cơ quan thuế xác định.\n• Lệ phí môn bài: xóa nợ lệ phí môn bài và tiền chậm nộp lệ phí môn bài; người chưa kê khai thì không phải kê khai, nộp.\n• Tiền chậm nộp khác: chỉ xóa khi đã nộp đủ tiền thuế nợ gốc, tiền phạt (nếu có) và đã nộp hồ sơ khôi phục hoặc chấm dứt mã số thuế.\n• Không xóa tiền chậm nộp: trốn thuế, gian lận thuế, dùng hóa đơn, chứng từ bất hợp pháp; chi nhánh ngừng hoạt động khi doanh nghiệp vẫn hoạt động; có phát sinh kinh doanh, nghĩa vụ thuế trong thời gian đó (trừ bán, thanh lý tài sản để chấm dứt hoạt động đã nộp đủ thuế).\n• Không phải lập hồ sơ: thủ trưởng cơ quan thuế xóa nợ theo cơ sở dữ liệu, công khai trên trang thông tin điện tử.",
  ref="Điều 1, 3, 4 NQ 63/2026/QH16"),
 dict(id="th27-n4", topic="tndn", title="Luật 28/2026/QH16: tiêu chí doanh nghiệp nhỏ và vừa",
  body="• Thông qua 20/11/2026. Hiệu lực chung 01/7/2027; tiêu chí Điều 4 để hưởng chính sách thuế có hiệu lực từ 01/01/2027, thực hiện từ kỳ tính thuế năm 2027. Thay Luật Hỗ trợ DNNVV 04/2017/QH14.\n• Tiêu chí (Điều 4): lao động bình quân năm trước không quá 300 người và đáp ứng một trong hai: tổng nguồn vốn năm trước không quá 150 tỷ đồng hoặc tổng doanh thu năm trước không quá 400 tỷ đồng; xác định theo 3 lĩnh vực; Chính phủ quy định chi tiết (kể cả năm đầu thành lập).\n• Thuế (Điều 9): DN siêu nhỏ, nhỏ hưởng thuế suất TNDN thấp hơn mức thông thường; DNNVV miễn TNDN thời gian đầu mới thành lập (Luật 33/2026: 03 năm); DN doanh thu năm không quá 10 tỷ được chọn phương pháp tính thuế TNDN; DN siêu nhỏ áp dụng chế độ kế toán, thủ tục thuế đơn giản.\n• DN chuyển đổi từ hộ kinh doanh: áp dụng cơ chế kê khai, kế toán của DN siêu nhỏ trong 36 tháng (khoản 4 Điều 20).",
  ref="Điều 4, 9, 20, 31 Luật 28/2026/QH16; Luật 33/2026/QH16"),
]
CARDS = [
 ("th27-c1", "khac", "Thuế BVMT xăng dầu từ 01/01/2027 đến hết 31/3/2027?", "0 đồng/lít với xăng (trừ etanol), dầu diesel, dầu hỏa, dầu mazut, nhiên liệu bay (NQ 19/2026/QH16, kéo dài bởi NQ 54/2026/NQ-CP).", XD),
 ("th27-c2", "khac", "Thuế TTĐB xăng từ 01/11/2026 đến hết 31/3/2027?", "0% (NQ 45/2026/NQ-CP); sau đó theo Luật Thuế TTĐB 66/2025/QH15.", "NQ 45/2026/NQ-CP"),
 ("th27-c3", "gtgt", "Năm 2027 còn thuế suất GTGT 8% không?", "Không. NQ 204/2025/QH15 hết hạn 31/12/2026, không gia hạn; từ 01/01/2027 trở lại 10%, tỷ lệ % doanh thu hết giảm 20%.", "NQ 204/2025/QH15; NĐ 174/2025/NĐ-CP"),
 ("th27-c4", "qlt", "NQ 63/2026/QH16 xóa nợ lệ phí môn bài cho ai?", "Người nộp thuế ngừng hoạt động chưa chấm dứt mã số thuế hoặc không hoạt động tại địa chỉ đăng ký tính đến hết 23/10/2026; không phải lập hồ sơ.", "NQ 63/2026/QH16"),
 ("th27-c5", "tndn", "Tiêu chí DNNVV hưởng chính sách thuế từ kỳ tính thuế 2027?", "Lao động bình quân ≤ 300 người và (nguồn vốn ≤ 150 tỷ hoặc doanh thu ≤ 400 tỷ) năm trước liền kề.", "Điều 4, khoản 2 Điều 31 Luật 28/2026/QH16"),
 ("th27-c6", "qlt", "Từ 2027 còn phân bổ thuế GTGT cho các địa phương không?", "Không, chỉ thực hiện đến hết 31/12/2026 (trừ xổ số điện toán và trường hợp đặc thù).", "Khoản 2 Điều 74 NĐ 252/2026/NĐ-CP"),
]
CARDS = [dict(id=i, topic=t, front=f, back=b, ref=r, checked=CHK) for i, t, f, b, r in CARDS]
for n in NOTES: n["checked"] = CHK
new_ids = [x["id"] for x in QN + XN + NOTES + CARDS]
assert len(set(new_ids)) == len(new_ids) and not (ids & set(new_ids)), ids & set(new_ids)
dump(dict(notes=NOTES, cards=CARDS, questions=QN, exercises=XN), os.path.join(R, OUT))
if OUT not in sub["extra"]: sub["extra"].append(OUT)

# danh sách đã thuộc
dsp = os.path.join(R, "tools", "da_thuoc.json")
ds = load(dsp) if os.path.exists(dsp) else {"_ghi_chu": "Câu/bài anh Chung đã thuộc, bị loại khỏi ngân hàng (tools/ap_dung_da_thuoc.py). 'thay' là mã câu/bài mới thay thế."}
m = ds.setdefault("dai-ly-thue/thue", {"questions": [], "exercises": []})
for kind, o, i in THAY:
    if o not in {x["id"] for x in m[kind]}: m[kind].append(dict(id=o, thay=i, dot="01/2027", nguon="MQ-OnThi-saoluu-2026-12-27.json"))
dump(ds, dsp)
import ap_dung_da_thuoc; ap_dung_da_thuoc.ap_dung()
cat["updated"] = f"01/01/2027 (cập nhật tháng 1/2027: hết giảm GTGT 8%, thuế xăng dầu quý I/2027, NQ 63/2026, Luật 28/2026; thay {sum(1 for x in THAY if x[0]=='questions')} câu và {sum(1 for x in THAY if x[0]=='exercises')} bài đã thuộc; thêm {len(QN)-sum(1 for x in THAY if x[0]=='questions')} câu, {len(XN)-sum(1 for x in THAY if x[0]=='exercises')} bài mới)"
dump(cat, D("catalog.json"))
json.dump(dict(sua=SUA, thay=THAY), open(os.path.join(H, "ket_qua.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("sửa", len(SUA), "| câu mới", len(QN), "| bài mới", len(XN), "| thay", len(THAY), dict(collections.Counter(x["answer"] for x in QN)))
