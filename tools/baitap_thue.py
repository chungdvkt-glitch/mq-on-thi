# Bộ sinh bài tập theo mẫu – môn Thuế. exec trong gen_dai_ly_thue.py (dùng T, K, R_*).
# Mỗi mẫu là hàm f(r) -> (tiêu đề, đề bài, [(nhãn, đáp án, tol, đơn vị)], lời giải, căn cứ, cần_duyệt)
# Số liệu sinh bằng random cố định seed nên id và đáp án ổn định giữa các lần chạy.
import random, datetime

def vn(x, d=0):
    s = f"{x:,.{d}f}".replace(",", "§").replace(".", ",").replace("§", ".")
    return s
def tr(x):  # triệu đồng -> chuỗi
    return vn(x) + " triệu"
M = 1_000_000

def gen(pack, topic, prefix, templates, per):
    n = 0
    for ti, tpl in enumerate(templates, 1):
        r = random.Random(f"{prefix}-{ti}")
        for k in range(1, per + 1):
            title, prompt, steps, sol, ref, review = tpl(r)
            d = {"id": f"{prefix}-{ti:02d}-{k:03d}", "topic": topic, "title": f"{title} ({k})", "prompt": prompt,
                 "steps": [{"label": a, "answer": b, "unit": (u or "đồng"), "tol": (2 if t is None else t)} for a, b, t, *rest in steps for u in [rest[0] if rest else None]],
                 "solution": sol, "ref": ref}
            if review: d["review"] = True
            pack["exercises"].append(d); n += 1
    return n

def pick(r, lo, hi, step=10):
    return r.randrange(lo // step, hi // step + 1) * step

# ---------------- GTGT ----------------
def g1(r):
    dr10, dr5, xk = pick(r, 500, 5000), pick(r, 0, 800), pick(r, 0, 2000)
    dv, tm = pick(r, 200, 2500), r.choice([6, 8, 12, 15, 20])
    out = dr10 * 0.10 + dr5 * 0.05
    inp = dv * 0.10
    pay = out - inp
    p = (f"Công ty A (khấu trừ) trong tháng:\n• Bán hàng thuế suất 10%, giá chưa thuế {tr(dr10)}.\n• Bán hàng thuế suất 5%, giá chưa thuế {tr(dr5)}.\n• Xuất khẩu đủ điều kiện 0%: {tr(xk)}.\n"
         f"• Mua hàng hóa dùng cho SXKD chịu thuế, giá chưa thuế {tr(dv)}, thuế 10%, chuyển khoản.\n• Mua văn phòng phẩm giá chưa thuế {tr(tm)}, thuế 10%, trả tiền mặt.\n"
         "Yêu cầu: tính thuế đầu ra, thuế đầu vào được khấu trừ, thuế phải nộp (âm nếu còn được khấu trừ, nhập số dương ở dòng cuối nếu còn khấu trừ).")
    res = pay
    steps = [("Thuế GTGT đầu ra", round(out * M), None), ("Thuế GTGT đầu vào được khấu trừ", round(inp * M), None),
             ("Thuế phải nộp (nếu âm thì nhập 0)", round(max(res, 0) * M), None), ("Thuế còn được khấu trừ chuyển kỳ sau (nếu không có nhập 0)", round(max(-res, 0) * M), None)]
    sol = (f"• Đầu ra = {vn(dr10)} × 10% + {vn(dr5)} × 5% = {vn(out,1)} triệu; xuất khẩu 0% không có thuế đầu ra.\n"
           f"• Đầu vào: {vn(dv)} × 10% = {vn(inp,1)} triệu. Văn phòng phẩm {vn(tm*1.1,1)} triệu (đã có thuế) ≥ 5 triệu trả tiền mặt nên không được khấu trừ.\n"
           f"• Chênh lệch = {vn(res,1)} triệu.")
    return "Thuế GTGT phải nộp trong tháng", p, steps, sol, R_GTGT, False

def g2(r):
    ct, kct, dc = pick(r, 1000, 9000), pick(r, 200, 4000), pick(r, 50, 600)
    rate = ct / (ct + kct); kt = dc * rate
    p = (f"Công ty B kinh doanh hàng chịu thuế 10% và hàng không chịu thuế GTGT. Doanh thu chịu thuế (chưa thuế) {tr(ct)}, doanh thu không chịu thuế {tr(kct)}. "
         f"Thuế GTGT đầu vào dùng chung, không hạch toán riêng được: {tr(dc)} (đủ điều kiện khấu trừ).\nYêu cầu: thuế đầu vào được khấu trừ, số không được khấu trừ, thuế phải nộp. Làm tròn đến đồng.")
    out = ct * 0.1
    steps = [("Thuế đầu vào được khấu trừ", round(kt * M), 2), ("Thuế đầu vào không được khấu trừ (tính vào chi phí)", round((dc - kt) * M), 2), ("Thuế GTGT phải nộp", round((out - kt) * M), 2)]
    sol = f"• Tỷ lệ = {vn(ct)}/({vn(ct)} + {vn(kct)}) = {vn(rate*100,2)}%.\n• Được khấu trừ = {vn(dc)} × tỷ lệ = {vn(kt,3)} triệu.\n• Đầu ra = {vn(ct)} × 10% = {vn(out,1)} triệu; phải nộp = đầu ra − đầu vào được khấu trừ."
    return "Phân bổ thuế đầu vào dùng chung", p, steps, sol, R_GTGT, False

def g3(r):
    dt = pick(r, 1000, 8000); vao = pick(r, 150, 1200)
    cap = dt * 0.1
    ok = vao >= 300
    hoan = min(vao, cap) if ok else 0
    p = (f"Công ty C chuyên sản xuất hàng xuất khẩu. Kỳ hoàn thuế có doanh thu xuất khẩu {tr(dt)}; thuế GTGT đầu vào của hàng xuất khẩu chưa được khấu trừ hết (sau bù trừ nội địa) {tr(vao)}.\n"
         "Yêu cầu: xác định số được hoàn và số chuyển khấu trừ kỳ sau.")
    steps = [("Số thuế được hoàn", round(hoan * M), None), ("Số chuyển khấu trừ kỳ sau", round((vao - hoan) * M), None)]
    sol = (f"• Ngưỡng hoàn: từ 300 triệu. Số chưa khấu trừ {vn(vao)} triệu {'đạt' if ok else 'chưa đạt'} ngưỡng.\n• Trần hoàn = 10% × {vn(dt)} = {vn(cap)} triệu.\n• Được hoàn {vn(hoan)} triệu; chuyển kỳ sau {vn(vao-hoan)} triệu.")
    return "Hoàn thuế GTGT hàng xuất khẩu", p, steps, sol, R_GTGT, False

def g4(r):
    ng = pick(r, 1200, 4000, 50)
    vat = ng * 0.1; kt = min(ng, 1600) * 0.1
    p = f"Doanh nghiệp mua ô tô 5 chỗ dùng cho ban giám đốc (không kinh doanh vận tải, du lịch), giá chưa thuế {tr(ng)}, thuế GTGT 10%.\nYêu cầu: thuế GTGT đầu vào, số được khấu trừ, số không được khấu trừ."
    steps = [("Thuế GTGT đầu vào trên hóa đơn", round(vat * M), None), ("Số được khấu trừ", round(kt * M), None), ("Số không được khấu trừ (tính vào nguyên giá)", round((vat - kt) * M), None)]
    sol = f"• Thuế trên hóa đơn = {vn(ng)} × 10% = {vn(vat,1)} triệu.\n• Chỉ khấu trừ phần tương ứng giá trị đến 1.600 triệu: {vn(min(ng,1600))} × 10% = {vn(kt,1)} triệu."
    return "Khấu trừ thuế GTGT ô tô dưới 9 chỗ", p, steps, sol, R_GTGT, False

def g5(r):
    q, gia = r.choice([50, 80, 100, 120, 200, 250]), r.choice([200_000, 350_000, 500_000, 800_000, 1_200_000])
    km = r.choice([20, 30, 40, 60]); ban = pick(r, 100, 900)
    p = (f"Công ty D (thuế suất 10%) trong tháng:\n• Bán hàng giá chưa thuế {tr(ban)}.\n• Xuất {q} sản phẩm biếu tặng đối tác (không phải khuyến mại), giá bán cùng loại chưa thuế {vn(gia)} đồng/sp.\n"
         f"• Xuất {km} sản phẩm khuyến mại theo đúng pháp luật thương mại, giá bán chưa thuế {vn(gia)} đồng/sp.\nYêu cầu: thuế đầu ra từng phần và tổng.")
    a, b = ban * M * 0.1, q * gia * 0.1
    steps = [("Thuế đầu ra hàng bán", round(a), None), ("Thuế đầu ra hàng biếu tặng", round(b), None), ("Thuế đầu ra hàng khuyến mại", 0, None), ("Tổng thuế GTGT đầu ra", round(a + b), None)]
    sol = f"• Hàng bán: {vn(ban)} triệu × 10%.\n• Biếu tặng tính theo giá hàng cùng loại: {q} × {vn(gia)} × 10% = {vn(b)} đồng.\n• Khuyến mại đúng pháp luật thương mại: giá tính thuế bằng 0."
    return "Giá tính thuế hàng biếu tặng, khuyến mại", p, steps, sol, R_GTGT, False

def g6(r):
    gn, lai = pick(r, 20, 300), pick(r, 2, 40)
    thue_nam, nam = pick(r, 60, 600), r.choice([2, 3, 5])
    p = (f"Công ty E (thuế suất 10%):\n• Bán hàng trả góp: giá bán trả ngay chưa thuế {tr(gn)}, tổng lãi trả góp {tr(lai)}.\n"
         f"• Cho thuê văn phòng, thu trước tiền thuê {nam} năm, mỗi năm {tr(thue_nam)} (chưa thuế).\nYêu cầu: thuế GTGT đầu ra của từng nghiệp vụ trong kỳ.")
    steps = [("Thuế GTGT hàng bán trả góp", round(gn * 0.1 * M), None), ("Thuế GTGT tiền thuê thu trước", round(thue_nam * nam * 0.1 * M), None)]
    sol = f"• Trả góp tính trên giá bán trả một lần, không gồm lãi: {vn(gn)} × 10%.\n• Cho thuê thu trước nhiều kỳ tính trên số tiền thu trước: {vn(thue_nam)} × {nam} × 10%."
    return "Giá tính thuế bán trả góp, cho thuê thu trước", p, steps, sol, R_GTGT, False

def g7(r):
    cif, tnk, ttdb = pick(r, 200, 3000), r.choice([0, 5, 10, 15, 20, 30]), r.choice([0, 0, 10, 15, 35])
    nk = cif * tnk / 100; db = (cif + nk) * ttdb / 100; vat = (cif + nk + db) * 0.1
    p = (f"Doanh nghiệp nhập khẩu lô hàng có giá tính thuế nhập khẩu {tr(cif)}, thuế suất nhập khẩu {tnk}%, thuế suất TTĐB {ttdb}%, thuế suất GTGT 10%.\n"
         "Yêu cầu: thuế nhập khẩu, thuế TTĐB, thuế GTGT khâu nhập khẩu (làm tròn đến đồng).")
    steps = [("Thuế nhập khẩu", round(nk * M), 2), ("Thuế TTĐB", round(db * M), 2), ("Thuế GTGT khâu nhập khẩu", round(vat * M), 2)]
    sol = f"• NK = {vn(cif)} × {tnk}% = {vn(nk,2)}.\n• TTĐB = ({vn(cif)} + {vn(nk,2)}) × {ttdb}% = {vn(db,3)}.\n• GTGT = (giá NK + thuế NK + thuế TTĐB) × 10% = {vn(vat,3)} (triệu đồng)."
    return "Thuế GTGT hàng nhập khẩu", p, steps, sol, R_GTGT + "; Luật Thuế XNK; Luật Thuế TTĐB", False

def g8(r):
    hh, dv, sx, khac = pick(r, 0, 800), pick(r, 0, 600), pick(r, 0, 900), pick(r, 0, 300)
    if hh + dv + sx + khac == 0: hh = 100
    t = hh * 0.01 + dv * 0.05 + sx * 0.03 + khac * 0.02
    p = (f"Doanh nghiệp nộp thuế GTGT theo phương pháp trực tiếp trên doanh thu, trong năm có doanh thu (đã gồm thuế): phân phối hàng hóa {tr(hh)}; dịch vụ {tr(dv)}; "
         f"sản xuất, vận tải {tr(sx)}; hoạt động khác {tr(khac)}.\nYêu cầu: tổng thuế GTGT phải nộp.")
    steps = [("Thuế GTGT phải nộp", round(t * M), None)]
    sol = f"= {vn(hh)} × 1% + {vn(dv)} × 5% + {vn(sx)} × 3% + {vn(khac)} × 2% = {vn(t,2)} triệu."
    return "Phương pháp trực tiếp trên doanh thu", p, steps, sol, R_GTGT, False

def g9(r):
    tong, ts = pick(r, 11, 5500, 11), r.choice([5, 10])
    chua = tong / (1 + ts / 100); thue = tong - chua
    p = f"Hóa đơn có tổng giá thanh toán {tr(tong)} (đã gồm thuế GTGT {ts}%).\nYêu cầu: tách giá chưa thuế và thuế GTGT (làm tròn đến đồng)."
    steps = [("Giá chưa thuế", round(chua * M), 2), ("Thuế GTGT", round(thue * M), 2)]
    sol = f"• Giá chưa thuế = {vn(tong)} / (1 + {ts}%) = {vn(chua,3)} triệu.\n• Thuế = tổng − giá chưa thuế."
    return "Tách thuế GTGT từ giá thanh toán", p, steps, sol, R_GTGT, False

def g10(r):
    da, sx = pick(r, 200, 1500), pick(r, -300, 400)
    con = da - max(sx, 0)
    hoan = con if con >= 300 else 0
    p = (f"Công ty F (khấu trừ) có dự án đầu tư mở rộng đang trong giai đoạn đầu tư. Kỳ này thuế GTGT đầu vào của dự án chưa được khấu trừ {tr(da)}; "
         f"hoạt động sản xuất kinh doanh hiện tại có số thuế {'phải nộp ' + tr(sx) if sx > 0 else 'không phát sinh phải nộp'}.\nYêu cầu: số còn lại sau bù trừ và số được hoàn.")
    steps = [("Số thuế của dự án còn lại sau bù trừ", round(con * M), None), ("Số được hoàn", round(hoan * M), None)]
    sol = f"• Bù trừ với số phải nộp của SXKD: {vn(da)} − {vn(max(sx,0))} = {vn(con)} triệu.\n• Được hoàn nếu còn từ 300 triệu trở lên: {'được hoàn' if hoan else 'chưa đủ, chuyển kỳ sau'}."
    return "Hoàn thuế GTGT dự án đầu tư", p, steps, sol, R_GTGT, False

gen(T, "gtgt", "bt-g", [g1, g2, g3, g4, g5, g6, g7, g8, g9, g10], 11)

# ---------------- TNDN ----------------
def ts_tndn(dt):  # tổng doanh thu năm (triệu)
    return 15 if dt <= 3000 else 17 if dt <= 50000 else 20

def d1(r):
    dt = pick(r, 1500, 60000, 100); cp = round(dt * r.uniform(0.75, 0.95) / 10) * 10
    phat, tm, xe = pick(r, 0, 50), pick(r, 0, 80), r.choice([0, 1800, 2000, 2400, 3200])
    kh = round(xe / 8) if xe else 0
    khvuot = round(kh * (xe - 1600) / xe, 3) if xe else 0
    tnk = pick(r, 0, 60); lo = pick(r, 0, 200)
    cpdt = cp - phat - tm - khvuot
    tnct = dt - cpdt + tnk; tntt = max(tnct - lo, 0); ts = ts_tndn(dt + tnk); thue = tntt * ts / 100
    p = (f"Công ty G (không ưu đãi), năm 2026:\n• Doanh thu bán hàng {tr(dt)}; thu nhập khác {tr(tnk)}.\n• Chi phí kế toán {tr(cp)}, trong đó: tiền phạt vi phạm hành chính {tr(phat)}; "
         f"hóa đơn mua hàng thanh toán tiền mặt (từ 5 triệu/lần) {tr(tm)}; " + (f"khấu hao ô tô 5 chỗ dùng cho quản lý, nguyên giá {tr(xe)}, trích khấu hao năm {tr(kh)}." if xe else "không có ô tô.") +
         f"\n• Lỗ năm trước được chuyển: {tr(lo)}.\nYêu cầu: chi phí được trừ, thu nhập chịu thuế, thu nhập tính thuế, thuế TNDN (tổng doanh thu năm để xác định thuế suất gồm cả thu nhập khác).")
    steps = [("Chi phí được trừ", round(cpdt * M), 2), ("Thu nhập chịu thuế", round(tnct * M), 2), ("Thu nhập tính thuế", round(tntt * M), 2), ("Thuế TNDN phải nộp", round(thue * M), 2)]
    sol = (f"• Loại: phạt {vn(phat)}; tiền mặt {vn(tm)}; khấu hao vượt {vn(khvuot,3)} = {vn(kh)} × ({vn(xe)} − 1.600)/{vn(xe)}.\n"
           f"• Chi phí được trừ = {vn(cpdt,3)}; TNCT = {vn(dt)} − {vn(cpdt,3)} + {vn(tnk)} = {vn(tnct,3)}.\n• TNTT = TNCT − lỗ = {vn(tntt,3)}; thuế suất {ts}% → thuế = {vn(thue,4)} (triệu đồng).")
    return "Quyết toán thuế TNDN tổng hợp", p, steps, sol, R_TNDN, False

def d2(r):
    lo = pick(r, 200, 1500); yrs = [pick(r, -100, 600) for _ in range(5)]
    left = lo; used = []
    for y in yrs:
        u = min(max(y, 0), left); used.append(u); left -= u
    p = (f"Năm 2025 doanh nghiệp lỗ {tr(lo)}. Thu nhập chịu thuế (trước chuyển lỗ) các năm 2026–2030 lần lượt: " + "; ".join(f"{2026+i}: {tr(y) if y>=0 else 'lỗ ' + tr(-y)}" for i, y in enumerate(yrs)) +
         ".\nYêu cầu: số lỗ năm 2025 được chuyển vào năm 2026, năm 2027 và số lỗ không được chuyển tiếp sau năm 2030.")
    steps = [("Lỗ chuyển vào năm 2026", round(used[0] * M), None), ("Lỗ chuyển vào năm 2027", round(used[1] * M), None), ("Lỗ còn lại không được chuyển sau 2030", round(left * M), None)]
    sol = "Lỗ chuyển liên tục, tối đa 5 năm (2026–2030); năm có lỗ thì không chuyển được. Số chuyển từng năm: " + ", ".join(vn(u) for u in used) + f"; còn lại {vn(left)} triệu không được chuyển."
    return "Chuyển lỗ thuế TNDN", p, steps, sol, R_TNDN, False

def d3(r):
    tntt, pct, dt = pick(r, 200, 5000), r.choice([5, 10, 15, 20]), pick(r, 2000, 80000, 100)
    q = tntt * pct / 100; ts = ts_tndn(dt); thue = (tntt - q) * ts / 100
    p = f"Doanh nghiệp có tổng doanh thu năm {tr(dt)}, thu nhập tính thuế {tr(tntt)}, trích quỹ phát triển KH&CN {pct}% thu nhập tính thuế.\nYêu cầu: số trích quỹ, thuế suất áp dụng (%), thuế TNDN."
    steps = [("Số trích quỹ KH&CN", round(q * M), None), ("Thuế suất áp dụng", ts, 0, "%"), ("Thuế TNDN phải nộp", round(thue * M), 2)]
    sol = f"• Quỹ = {vn(tntt)} × {pct}% = {vn(q,1)}.\n• Doanh thu {vn(dt)} → thuế suất {ts}%.\n• Thuế = ({vn(tntt)} − {vn(q,1)}) × {ts}% = {vn(thue,3)} triệu."
    return "Trích quỹ KH&CN và thuế TNDN", p, steps, sol, R_TNDN, False

def d4(r):
    ql = pick(r, 600, 12000, 60); pl = pick(r, 50, 1500)
    tran = ql / 12; vuot = max(pl - tran, 0)
    p = f"Quỹ tiền lương thực hiện năm của doanh nghiệp là {tr(ql)} (12 tháng). Doanh nghiệp chi phúc lợi trực tiếp cho người lao động {tr(pl)} có đủ chứng từ.\nYêu cầu: mức trần được trừ và phần không được trừ (làm tròn đến đồng)."
    steps = [("Mức trần chi phúc lợi được trừ", round(tran * M), 2), ("Phần chi phúc lợi không được trừ", round(vuot * M), 2)]
    sol = f"• Trần = 1 tháng lương bình quân = {vn(ql)}/12 = {vn(tran,3)} triệu.\n• Vượt = {vn(pl)} − trần (nếu dương)."
    return "Giới hạn chi phúc lợi", p, steps, sol, R_TNDN, False

def d5(r):
    n, m = r.choice([5, 10, 20, 30, 50]), r.choice([3, 4, 5, 6, 7, 8, 10])
    tot = n * m * 12; ok = n * min(m, 5) * 12
    p = f"Doanh nghiệp mua bảo hiểm hưu trí tự nguyện cho {n} người lao động, mức {tr(m)}/người/tháng, có quy định trong hợp đồng lao động và quy chế.\nYêu cầu: tổng chi trong năm, phần được trừ, phần không được trừ."
    steps = [("Tổng chi trong năm", tot * M, None), ("Phần được trừ", ok * M, None), ("Phần không được trừ", (tot - ok) * M, None)]
    sol = f"Giới hạn 5 triệu/người/tháng: được trừ {n} × {min(m,5)} × 12 = {vn(ok)} triệu."
    return "Giới hạn bảo hiểm hưu trí tự nguyện", p, steps, sol, R_TNDN, False

def d6(r):
    qt = pick(r, 200, 5000); tn = round(qt * r.uniform(0.5, 1.0) / 10) * 10
    thieu = max(qt * 0.8 - tn, 0); conlai = qt - tn
    p = f"Số thuế TNDN phải nộp theo quyết toán năm là {tr(qt)}. Tổng số đã tạm nộp 4 quý là {tr(tn)}.\nYêu cầu: mức tạm nộp tối thiểu (80%), phần thiếu bị tính tiền chậm nộp, số còn phải nộp khi quyết toán."
    steps = [("Mức tạm nộp tối thiểu 80%", round(qt * 0.8 * M), None), ("Phần thiếu bị tính tiền chậm nộp", round(thieu * M), None), ("Số còn phải nộp khi quyết toán", round(conlai * M), None)]
    sol = f"• 80% × {vn(qt)} = {vn(qt*0.8,1)}.\n• Thiếu = 80% − đã tạm nộp = {vn(thieu,1)} (nếu dương), tính tiền chậm nộp từ ngày hết hạn tạm nộp quý 4.\n• Còn phải nộp = {vn(qt)} − {vn(tn)}."
    return "Tạm nộp thuế TNDN quý", p, steps, sol, "Điều 24 NĐ 252/2026/NĐ-CP; " + R_TNDN, False

def d7(r):
    gb, gm, cp = pick(r, 500, 9000), 0, pick(r, 5, 80)
    gm = round(gb * r.uniform(0.4, 1.1) / 10) * 10
    tn = gb - gm - cp; thue = max(tn, 0) * 0.2
    p = f"Công ty H chuyển nhượng phần vốn góp tại công ty khác với giá {tr(gb)}; giá mua phần vốn {tr(gm)}; chi phí chuyển nhượng {tr(cp)}.\nYêu cầu: thu nhập từ chuyển nhượng vốn (âm nếu lỗ) và thuế TNDN 20% nếu tính riêng."
    steps = [("Thu nhập từ chuyển nhượng vốn", round(tn * M), None), ("Thuế TNDN 20% (nếu lỗ nhập 0)", round(thue * M), None)]
    sol = f"Thu nhập = {vn(gb)} − {vn(gm)} − {vn(cp)} = {vn(tn)} triệu; thuế suất 20%."
    return "Thu nhập từ chuyển nhượng vốn", p, steps, sol, R_TNDN, False

def d8(r):
    tn_nn, ts_nn = pick(r, 100, 2000), r.choice([10, 15, 25, 30])
    phai_vn = tn_nn * 0.2; da_nop = tn_nn * ts_nn / 100; tru = min(phai_vn, da_nop)
    p = f"Doanh nghiệp Việt Nam có khoản thu nhập trước thuế từ dự án ở nước ngoài {tr(tn_nn)}, đã nộp thuế thu nhập ở nước ngoài theo thuế suất {ts_nn}%.\nYêu cầu: thuế TNDN tính theo Luật Việt Nam (20%), số thuế nước ngoài được trừ, số còn phải nộp tại Việt Nam."
    steps = [("Thuế TNDN theo Luật Việt Nam", round(phai_vn * M), None), ("Số thuế đã nộp ở nước ngoài được trừ", round(tru * M), None), ("Số còn phải nộp tại Việt Nam", round((phai_vn - tru) * M), None)]
    sol = f"Được trừ số đã nộp ở nước ngoài nhưng tối đa bằng số phải nộp theo Luật VN: min({vn(da_nop)}; {vn(phai_vn)})."
    return "Thu nhập từ nước ngoài", p, steps, sol, R_TNDN, False

def d9(r):
    dt = r.choice([800, 1500, 2600, 3000, 3200, 8000, 45000, 50000, 52000, 120000]); tntt = pick(r, 100, 3000)
    ts = ts_tndn(dt)
    p = f"Doanh nghiệp không thuộc diện ưu đãi có tổng doanh thu năm {tr(dt)}, thu nhập tính thuế {tr(tntt)}.\nYêu cầu: thuế suất áp dụng (%) và thuế TNDN."
    steps = [("Thuế suất áp dụng", ts, 0, "%"), ("Thuế TNDN", round(tntt * ts / 100 * M), None)]
    sol = "Không quá 3 tỷ: 15%; trên 3 tỷ đến 50 tỷ: 17%; trên 50 tỷ: 20%."
    return "Xác định thuế suất TNDN theo doanh thu", p, steps, sol, R_TNDN, False

def d10(r):
    dt = pick(r, 3500, 30000, 100); gv = round(dt * r.uniform(0.6, 0.8) / 10) * 10
    cpql = pick(r, 200, 1500); tien_luong_chu = r.choice([0, 120, 180, 240]); khong_hd = pick(r, 0, 60)
    tt = pick(r, 0, 100); ttdung = r.choice([0, tt])
    loai = tien_luong_chu + khong_hd + (tt - ttdung)
    tnct = dt - gv - cpql + loai
    p = (f"Công ty TNHH một thành viên do cá nhân làm chủ, năm 2026: doanh thu {tr(dt)}; giá vốn {tr(gv)}; chi phí quản lý {tr(cpql)}, trong đó:\n• Tiền lương của chủ sở hữu (cá nhân): {tr(tien_luong_chu)}.\n"
         f"• Chi phí không có hóa đơn, chứng từ hợp pháp: {tr(khong_hd)}.\n• Chi tài trợ {tr(tt)}, trong đó tài trợ đúng đối tượng (giáo dục, y tế, thiên tai…) có đủ hồ sơ: {tr(ttdung)}.\nYêu cầu: tổng chi phí không được trừ, thu nhập chịu thuế.")
    steps = [("Tổng chi phí không được trừ", loai * M, None), ("Thu nhập chịu thuế", tnct * M, None)]
    sol = f"Không được trừ: lương chủ sở hữu {vn(tien_luong_chu)} + chi không chứng từ {vn(khong_hd)} + tài trợ sai đối tượng {vn(tt-ttdung)} = {vn(loai)}.\nTNCT = {vn(dt)} − {vn(gv)} − {vn(cpql)} + {vn(loai)} = {vn(tnct)} triệu."
    return "Xác định chi phí không được trừ", p, steps, sol, R_TNDN, False

gen(T, "tndn", "bt-d", [d1, d2, d3, d4, d5, d6, d7, d8, d9, d10], 11)

# ---------------- TNCN ----------------
BR = [(10, 5), (30, 10), (60, 20), (100, 30), (10**9, 35)]
def luytien(x, k=1):
    t, prev = 0, 0
    for cap, rate in BR:
        c = cap * k
        if x > prev: t += (min(x, c) - prev) * rate / 100
        prev = c
    return t

def p1(r):
    l = pick(r, 12, 250, 1); bh = min(l, pick(r, 5, 40, 1)); npt = r.choice([0, 0, 1, 1, 2, 3])
    bhx = round(bh * 0.105, 3); gt = 15.5 + 6.2 * npt; tntt = max(l - bhx - gt, 0); thue = luytien(tntt)
    p = f"Cá nhân cư trú có thu nhập chịu thuế từ tiền lương tháng {tr(l)}; tiền lương đóng bảo hiểm {tr(bh)} (NLĐ đóng 10,5%); đăng ký {npt} người phụ thuộc.\nYêu cầu: bảo hiểm được trừ, thu nhập tính thuế, thuế TNCN tháng (làm tròn đến đồng)."
    steps = [("Bảo hiểm bắt buộc được trừ", round(bhx * M), 2), ("Thu nhập tính thuế", round(tntt * M), 2), ("Thuế TNCN", round(thue * M), 2)]
    sol = f"• BH = {vn(bh)} × 10,5% = {vn(bhx,3)}.\n• Giảm trừ = 15,5 + 6,2 × {npt} = {vn(gt,1)}.\n• TNTT = {vn(tntt,3)}; áp biểu 5 bậc → thuế {vn(thue,4)} triệu."
    return "Thuế TNCN tiền lương tháng", p, steps, sol, "Điều 9, 10 Luật Thuế TNCN 109/2025/QH15", False

def p2(r):
    tntt = pick(r, 1, 300, 1) + r.choice([0, 0.5])
    thue = luytien(tntt)
    p = f"Thu nhập tính thuế từ tiền lương tháng của cá nhân cư trú là {vn(tntt,1)} triệu đồng.\nYêu cầu: thuế TNCN theo biểu lũy tiến 5 bậc."
    steps = [("Thuế TNCN", round(thue * M), 2)]
    parts = []; prev = 0
    for cap, rate in BR:
        if tntt > prev: parts.append(f"{vn(min(tntt,cap)-prev,1)} × {rate}%")
        prev = cap
    sol = "Thuế = " + " + ".join(parts) + f" = {vn(thue,3)} triệu."
    return "Áp biểu thuế lũy tiến từng phần", p, steps, sol, "Điều 9 Luật Thuế TNCN 109/2025/QH15", False

def p3(r):
    l = pick(r, 10, 400, 5)
    p = f"Chuyên gia nước ngoài là cá nhân không cư trú, nhận tiền lương cho công việc thực hiện tại Việt Nam {tr(l)}/tháng.\nYêu cầu: thuế TNCN tháng."
    return "Thuế TNCN cá nhân không cư trú", p, [("Thuế TNCN", round(l * 0.2 * M), None)], f"Không cư trú: 20% × {vn(l)} = {vn(l*0.2,1)} triệu, không được giảm trừ gia cảnh.", R_TNCN, False

def p4(r):
    tn = r.choice([1.5, 1.9, 2, 2.5, 3, 4.8, 5, 8, 12, 20, 35]); cam = r.choice([False, False, True])
    k = 0 if (tn < 5 or cam) else tn * 0.1
    p = f"Công ty trả thù lao cho cộng tác viên không ký hợp đồng lao động {vn(tn,1)} triệu đồng/lần." + (" Cá nhân đã nộp bản cam kết hợp lệ (chỉ có thu nhập vãng lai dưới mức phải nộp thuế)." if cam else "") + "\nYêu cầu: số thuế TNCN công ty phải khấu trừ."
    return "Khấu trừ 10% thu nhập vãng lai", p, [("Số thuế khấu trừ", round(k * M), None)], "Khấu trừ 10% khi trả từ 05 triệu đồng/lần trở lên (NĐ 253/2026); dưới 05 triệu không khấu trừ; có cam kết hợp lệ thì tạm không khấu trừ.", R_TNCN, True

def p5(r):
    ct = pick(r, 1, 900, 1)
    return "Thuế TNCN từ cổ tức", f"Cá nhân nhận cổ tức bằng tiền {tr(ct)}.\nYêu cầu: thuế TNCN.", [("Thuế TNCN", round(ct * 0.05 * M), None)], f"Đầu tư vốn: 5% × {vn(ct)}.", R_TNCN, False

def p6(r):
    gb = pick(r, 10, 5000, 10)
    return "Thuế TNCN chuyển nhượng chứng khoán", f"Cá nhân bán cổ phiếu niêm yết, giá chuyển nhượng {tr(gb)}.\nYêu cầu: thuế TNCN.", [("Thuế TNCN", round(gb * 0.001 * M), None)], f"0,1% × giá chuyển nhượng từng lần = {vn(gb*0.001,3)} triệu.", R_TNCN, False

def p7(r):
    gb = pick(r, 500, 20000, 50)
    return "Thuế TNCN chuyển nhượng bất động sản", f"Cá nhân chuyển nhượng nhà đất (không thuộc diện miễn), giá chuyển nhượng {tr(gb)}.\nYêu cầu: thuế TNCN theo thuế suất 2% trên giá chuyển nhượng.", [("Thuế TNCN", round(gb * 0.02 * M), None)], f"2% × {vn(gb)} = {vn(gb*0.02,1)} triệu.", R_TNCN, True

def p8(r):
    l, th, bh, npt = pick(r, 15, 120, 1), pick(r, 5, 150, 1), pick(r, 5, 40, 1), r.choice([0, 1, 2])
    bh = min(bh, l); bhx = round(bh * 0.105, 3); tntt = max(l + th - bhx - 15.5 - 6.2 * npt, 0); thue = luytien(tntt)
    p = f"Tháng 01/2027 cá nhân cư trú nhận lương {tr(l)} và tiền thưởng Tết {tr(th)}. Tiền lương đóng bảo hiểm {tr(bh)} (10,5%), {npt} người phụ thuộc.\nYêu cầu: thu nhập tính thuế và thuế TNCN tạm khấu trừ tháng."
    steps = [("Thu nhập tính thuế", round(tntt * M), 2), ("Thuế TNCN", round(thue * M), 2)]
    sol = f"Thưởng cộng vào thu nhập tháng trả: TNTT = {vn(l)} + {vn(th)} − {vn(bhx,3)} − {vn(15.5+6.2*npt,1)} = {vn(tntt,3)}; thuế = {vn(thue,4)} triệu."
    return "Thuế TNCN lương và thưởng", p, steps, sol, "Điều 9, 10 Luật Thuế TNCN 109/2025/QH15", False

def p9(r):
    ln, bh, npt, da = pick(r, 200, 2500, 10), pick(r, 10, 60, 1), r.choice([0, 1, 2]), 0
    bhn = round(bh * 0.105 * 12, 3); gt = (15.5 + 6.2 * npt) * 12; tntt = max(ln - bhn - gt, 0); thue = luytien(tntt, 12)
    da = round(thue * r.uniform(0.8, 1.1), 1)
    p = (f"Cá nhân cư trú, cả năm 2026 có tổng thu nhập chịu thuế từ tiền lương {tr(ln)}; tiền lương đóng bảo hiểm {tr(bh)}/tháng (10,5%), {npt} người phụ thuộc cả năm; đã tạm khấu trừ {vn(da,1)} triệu.\n"
         "Yêu cầu: thu nhập tính thuế năm, thuế phải nộp cả năm (biểu năm: 120 – 360 – 720 – 1.200 triệu), số nộp thêm (dương) hoặc nộp thừa (âm).")
    steps = [("Thu nhập tính thuế năm", round(tntt * M), 2), ("Thuế TNCN cả năm", round(thue * M), 2), ("Chênh lệch phải nộp thêm (âm là nộp thừa)", round((thue - da) * M), 2)]
    sol = f"• Giảm trừ năm = {vn(gt,1)}; BH năm = {vn(bhn,3)}.\n• TNTT = {vn(tntt,3)}; thuế năm = {vn(thue,4)}; chênh lệch = {vn(thue-da,4)} triệu."
    return "Quyết toán thuế TNCN năm", p, steps, sol, "Điều 9, 10 Luật Thuế TNCN 109/2025/QH15", False

def p10(r):
    lc, ot_gio, he = pick(r, 15, 60, 1), r.choice([10, 20, 30, 40]), r.choice([150, 200, 300])
    gio = lc / 208; tien_ot = ot_gio * gio * he / 100; mien = ot_gio * gio * (he - 100) / 100; ct = lc + tien_ot - mien
    p = f"Người lao động có lương {tr(lc)}/tháng (208 giờ chuẩn). Trong tháng làm thêm {ot_gio} giờ, hưởng {he}% lương giờ.\nYêu cầu: tiền làm thêm, phần được miễn thuế, thu nhập chịu thuế tháng (làm tròn đến đồng)."
    steps = [("Tiền làm thêm giờ", round(tien_ot * M), 2), ("Phần được miễn thuế", round(mien * M), 2), ("Thu nhập chịu thuế", round(ct * M), 2)]
    sol = f"Lương giờ = {vn(lc)}/208. Miễn phần trả cao hơn lương giờ bình thường: {ot_gio} × lương giờ × ({he}% − 100%)."
    return "Tiền lương làm thêm giờ miễn thuế", p, steps, sol, R_TNCN, False

gen(T, "tncn", "bt-p", [p1, p2, p3, p4, p5, p6, p7, p8, p9, p10], 11)

# ---------------- QUẢN LÝ THUẾ ----------------
def dd(d): return d.strftime("%d/%m/%Y")
def q1(r):
    st = pick(r, 5, 2000, 1); base = datetime.date(2026, r.randint(1, 12), 20); late = r.randint(2, 120)
    pay = base + datetime.timedelta(days=late); days = (pay - base).days - 1; tien = st * M * 0.0003 * days
    p = f"Số thuế phải nộp {tr(st)}, hạn nộp ngày {dd(base)} (giả định là ngày làm việc). Người nộp thuế nộp tiền vào ngân sách ngày {dd(pay)}.\nYêu cầu: số ngày chậm nộp và tiền chậm nộp (làm tròn đến đồng)."
    steps = [("Số ngày chậm nộp", days, 0, "ngày"), ("Tiền chậm nộp", round(tien), 2)]
    sol = f"Tính từ ngày tiếp theo ngày hết hạn đến ngày liền kề trước ngày nộp: {days} ngày. Tiền = {vn(st)} triệu × 0,03% × {days}."
    return "Tính tiền chậm nộp", p, steps, sol, "Điều 16 Luật QLT 108/2025/QH15", False

def q2(r):
    qt = pick(r, 200, 3000); tn = round(qt * r.uniform(0.4, 0.79) / 10) * 10; days = r.randint(30, 120)
    thieu = qt * 0.8 - tn; tien = thieu * M * 0.0003 * days
    p = f"Thuế TNDN quyết toán năm {tr(qt)}; tổng 4 quý đã tạm nộp {tr(tn)}. Giả định số ngày tính tiền chậm nộp từ sau hạn tạm nộp quý 4 đến ngày nộp phần thiếu là {days} ngày.\nYêu cầu: phần thiếu so với 80% và tiền chậm nộp."
    steps = [("Phần thiếu so với 80%", round(thieu * M), None), ("Tiền chậm nộp", round(tien), 2)]
    sol = f"Thiếu = 80% × {vn(qt)} − {vn(tn)} = {vn(thieu,1)}; tiền = thiếu × 0,03% × {days}."
    return "Chậm nộp do tạm nộp TNDN chưa đủ 80%", p, steps, sol, "Điều 16 Luật QLT 108/2025/QH15; Điều 24 NĐ 252/2026/NĐ-CP", False

def q3(r):
    tang = pick(r, 5, 500, 1); days = r.randint(15, 700)
    p = f"Người nộp thuế khai bổ sung hồ sơ kỳ trước làm tăng số thuế phải nộp {tr(tang)}. Số ngày chậm nộp tính đến ngày liền kề trước ngày nộp là {days} ngày.\nYêu cầu: số thuế nộp thêm và tiền chậm nộp."
    steps = [("Số thuế nộp thêm", tang * M, None), ("Tiền chậm nộp", round(tang * M * 0.0003 * days), 2)]
    sol = f"Tiền chậm nộp = {vn(tang)} triệu × 0,03% × {days} ngày."
    return "Khai bổ sung làm tăng số thuế", p, steps, sol, "Điều 16 Luật QLT 108/2025/QH15", False

def q4(r):
    a, b, c = pick(r, 10, 300, 1), pick(r, 10, 300, 1), pick(r, 10, 300, 1)
    da, db_, dc = r.randint(5, 60), r.randint(5, 60), r.randint(5, 60)
    ta, tb, tc = a * M * 0.0003 * da, b * M * 0.0003 * db_, c * M * 0.0003 * dc
    p = f"Doanh nghiệp chậm nộp ba khoản thuế: GTGT {tr(a)} chậm {da} ngày; TNCN {tr(b)} chậm {db_} ngày; TNDN tạm nộp {tr(c)} chậm {dc} ngày.\nYêu cầu: tiền chậm nộp từng khoản và tổng."
    steps = [("Tiền chậm nộp thuế GTGT", round(ta), 2), ("Tiền chậm nộp thuế TNCN", round(tb), 2), ("Tiền chậm nộp thuế TNDN", round(tc), 2), ("Tổng tiền chậm nộp", round(ta + tb + tc), 3)]
    return "Tổng hợp tiền chậm nộp", p, steps, "Mỗi khoản = số thuế × 0,03% × số ngày chậm nộp.", "Điều 16 Luật QLT 108/2025/QH15", False

def q5(r):
    y, mth = 2026, r.randint(1, 11); dl = datetime.date(y, mth + 1, 20)
    late = r.randint(1, 40); pay = dl + datetime.timedelta(days=late); st = pick(r, 10, 800, 1)
    days = (pay - dl).days - 1
    p = f"Thuế GTGT tháng {mth}/{y} khai theo tháng, số phải nộp {tr(st)}. Hạn nộp theo khoản 2 Điều 10 NĐ 252/2026 là ngày 20/{mth+1:02d}/{y} (giả định là ngày làm việc). Doanh nghiệp nộp ngày {dd(pay)}.\nYêu cầu: số ngày chậm nộp và tiền chậm nộp."
    steps = [("Số ngày chậm nộp", days, 0, "ngày"), ("Tiền chậm nộp", round(st * M * 0.0003 * days), 2)]
    return "Chậm nộp thuế GTGT khai tháng", p, steps, f"Hạn ngày 20 tháng sau; số ngày = {days}.", "Khoản 2 Điều 10 NĐ 252/2026/NĐ-CP; Điều 16 Luật QLT 108/2025/QH15", False

def q6(r):
    q = r.randint(1, 3); y = 2026; st = pick(r, 10, 800, 1)
    end_month = {1: 4, 2: 7, 3: 10}[q]
    import calendar
    dl = datetime.date(y, end_month, calendar.monthrange(y, end_month)[1])
    late = r.randint(1, 50); pay = dl + datetime.timedelta(days=late); days = (pay - dl).days - 1
    p = f"Thuế GTGT quý {q}/{y} khai theo quý, số phải nộp {tr(st)}. Hạn nộp là ngày cuối cùng của tháng đầu quý sau: {dd(dl)} (giả định là ngày làm việc). Doanh nghiệp nộp ngày {dd(pay)}.\nYêu cầu: số ngày chậm nộp và tiền chậm nộp."
    steps = [("Số ngày chậm nộp", days, 0, "ngày"), ("Tiền chậm nộp", round(st * M * 0.0003 * days), 2)]
    return "Chậm nộp thuế khai quý", p, steps, f"Hạn ngày cuối tháng đầu quý sau; số ngày = {days}.", "Khoản 3 Điều 10 NĐ 252/2026/NĐ-CP; Điều 16 Luật QLT 108/2025/QH15", False

def q7(r):
    no, da = pick(r, 50, 2000, 1), 0
    da = round(no * r.uniform(0.2, 0.9)); days = r.randint(10, 200)
    con = no - da
    p = f"Doanh nghiệp nợ thuế {tr(no)} đã quá hạn. Ngày thứ nhất sau hạn nộp, doanh nghiệp nộp được {tr(da)}; phần còn lại nộp sau {days} ngày tính từ ngày tiếp theo ngày hết hạn.\nYêu cầu: số tiền thuế còn nợ chịu chậm nộp và tiền chậm nộp của phần đó (bỏ qua 1 ngày của phần đã nộp)."
    steps = [("Số tiền còn nợ", con * M, None), ("Tiền chậm nộp của phần còn nợ", round(con * M * 0.0003 * days), 2)]
    return "Chậm nộp khi nộp từng phần", p, steps, f"Tiền chậm nộp tính trên số còn nợ: {vn(con)} triệu × 0,03% × {days}.", "Điều 16 Luật QLT 108/2025/QH15", True

def q8(r):
    st, days = pick(r, 20, 900, 1), r.randint(1, 365)
    p = f"Cơ quan thuế kiểm tra phát hiện doanh nghiệp khai thiếu thuế {tr(st)}. Thời gian chậm nộp tính đến ngày doanh nghiệp nộp là {days} ngày.\nYêu cầu: tiền chậm nộp."
    return "Tiền chậm nộp khi bị truy thu", p, [("Tiền chậm nộp", round(st * M * 0.0003 * days), 2)], f"{vn(st)} triệu × 0,03% × {days}.", "Điều 16 Luật QLT 108/2025/QH15", False

def q9(r):
    st = pick(r, 100, 3000, 10); pct = r.choice([10, 20, 30, 50]); days = r.randint(20, 90)
    a = st * pct / 100
    p = f"Doanh nghiệp có số thuế phải nộp {tr(st)} nhưng chỉ nộp đúng hạn {pct}%, phần còn lại nộp chậm {days} ngày.\nYêu cầu: số nộp chậm và tiền chậm nộp."
    steps = [("Số tiền nộp chậm", round((st - a) * M), None), ("Tiền chậm nộp", round((st - a) * M * 0.0003 * days), 2)]
    return "Nộp thiếu thuế đúng hạn", p, steps, "Tiền chậm nộp chỉ tính trên phần nộp chậm.", "Điều 16 Luật QLT 108/2025/QH15", False

gen(T, "qlt", "bt-q", [q1, q2, q3, q4, q5, q6, q7, q8, q9], 12)

# ---------------- NHÀ THẦU NƯỚC NGOÀI ----------------
NTR = "TT 20/2026/TT-BTC; " + R_GTGT
NT_CASES = [("dịch vụ tư vấn", 5, 5), ("dịch vụ quản lý", 5, 5), ("xây dựng không bao thầu nguyên vật liệu", 5, 2), ("xây dựng có bao thầu nguyên vật liệu", 3, 2),
            ("vận tải", 3, 2), ("cho vay (lãi tiền vay)", 0, 5), ("bản quyền phần mềm", 0, 10), ("dịch vụ quảng cáo trực tuyến", 5, 5)]
def n1(r):
    name, gt, dn = r.choice(NT_CASES); net = pick(r, 50, 5000, 5)
    dtn = net / (1 - dn / 100); tndn = dtn * dn / 100; dtg = dtn / (1 - gt / 100) if gt else 0; vat = dtg * gt / 100
    p = f"Doanh nghiệp Việt Nam trả cho nhà thầu nước ngoài (không đăng ký nộp thuế theo phương pháp kê khai) khoản {name}, hợp đồng net: nhà thầu nhận đủ {tr(net)}. Tỷ lệ GTGT {gt}%, TNDN {dn}% trên doanh thu.\nYêu cầu (làm tròn đến đồng): doanh thu tính thuế TNDN, thuế TNDN, doanh thu tính thuế GTGT, thuế GTGT."
    steps = [("Doanh thu tính thuế TNDN", round(dtn * M), 3), ("Thuế TNDN nộp thay", round(tndn * M), 3), ("Doanh thu tính thuế GTGT", round(dtg * M), 3), ("Thuế GTGT nộp thay", round(vat * M), 3)]
    sol = f"• DT TNDN = {vn(net)}/(1 − {dn}%) = {vn(dtn,4)}; TNDN = × {dn}%.\n• DT GTGT = DT TNDN/(1 − {gt}%){' ' if gt else ' (không chịu GTGT → 0)'}; GTGT = × {gt}% (triệu đồng)."
    return "Thuế nhà thầu hợp đồng net", p, steps, sol, NTR, False

def n2(r):
    name, gt, dn = r.choice(NT_CASES); gross = pick(r, 50, 5000, 5)
    vat = gross * gt / 100; dtn = gross - vat; tndn = dtn * dn / 100
    p = f"Hợp đồng gross: doanh nghiệp Việt Nam trả nhà thầu nước ngoài {tr(gross)} cho {name}, giá đã bao gồm thuế nhà thầu. Tỷ lệ GTGT {gt}%, TNDN {dn}%.\nYêu cầu: thuế GTGT, doanh thu tính thuế TNDN, thuế TNDN, số thực trả cho nhà thầu."
    steps = [("Thuế GTGT", round(vat * M), 2), ("Doanh thu tính thuế TNDN", round(dtn * M), 2), ("Thuế TNDN", round(tndn * M), 2), ("Số thực trả cho nhà thầu", round((gross - vat - tndn) * M), 3)]
    sol = f"• Doanh thu tính thuế GTGT là giá hợp đồng đã gồm thuế: GTGT = {vn(gross)} × {gt}%.\n• Doanh thu tính TNDN = giá hợp đồng − thuế GTGT; TNDN = × {dn}%.\n• Bên Việt Nam khấu trừ hai khoản thuế trước khi thanh toán."
    return "Thuế nhà thầu hợp đồng gross", p, steps, sol, NTR, False

gen(T, "ntnn", "bt-n", [n1, n2], 55)

# ---------------- TTĐB, BVMT, TÀI NGUYÊN ----------------
TTR = "Luật Thuế TTĐB 66/2025/QH15; Luật Thuế BVMT; Luật Thuế tài nguyên"
def k1(r):
    gb, ts, bvmt = pick(r, 100, 5000), r.choice([10, 15, 20, 35, 40, 50, 60, 65, 70, 75]), r.choice([0, 0, 0, 20, 50])
    gtt = (gb - bvmt) / (1 + ts / 100); thue = gtt * ts / 100
    p = f"Cơ sở sản xuất bán hàng chịu thuế TTĐB thuế suất {ts}%, giá bán chưa có thuế GTGT là {tr(gb)} (đã gồm thuế TTĐB" + (f" và thuế BVMT {tr(bvmt)}" if bvmt else "") + ").\nYêu cầu: giá tính thuế TTĐB và thuế TTĐB (làm tròn đến đồng)."
    steps = [("Giá tính thuế TTĐB", round(gtt * M), 3), ("Thuế TTĐB phải nộp", round(thue * M), 3)]
    sol = f"Giá tính thuế = ({vn(gb)} − {vn(bvmt)})/(1 + {ts}%) = {vn(gtt,4)}; thuế = × {ts}%."
    return "Giá tính thuế TTĐB hàng sản xuất trong nước", p, steps, sol, TTR, False

def k2(r):
    cif, tnk, ts = pick(r, 100, 3000), r.choice([5, 10, 20, 30, 50, 70]), r.choice([10, 15, 35, 50, 60, 65])
    nk = cif * tnk / 100; db = (cif + nk) * ts / 100; vat = (cif + nk + db) * 0.1
    p = f"Doanh nghiệp nhập khẩu hàng chịu TTĐB: giá tính thuế nhập khẩu {tr(cif)}, thuế suất NK {tnk}%, TTĐB {ts}%, GTGT 10%.\nYêu cầu: thuế NK, thuế TTĐB, thuế GTGT khâu nhập khẩu."
    steps = [("Thuế nhập khẩu", round(nk * M), 2), ("Thuế TTĐB", round(db * M), 2), ("Thuế GTGT", round(vat * M), 2)]
    return "Thuế TTĐB hàng nhập khẩu", p, steps, "TTĐB = (giá NK + thuế NK) × thuế suất; GTGT = (giá NK + thuế NK + thuế TTĐB) × 10%.", TTR, False

def k3(r):
    ts = r.choice([35, 50, 60, 65]); gtt = pick(r, 500, 5000)
    ra = gtt * ts / 100; nl_da_nop = round(ra * r.uniform(0.1, 0.7)); pn = ra - nl_da_nop
    p = f"Cơ sở sản xuất rượu dùng nguyên liệu là rượu nhập khẩu đã nộp thuế TTĐB khâu nhập khẩu; số thuế TTĐB của nguyên liệu tương ứng với sản phẩm tiêu thụ trong kỳ là {tr(nl_da_nop)}. Giá tính thuế TTĐB của sản phẩm bán ra {tr(gtt)}, thuế suất {ts}%.\nYêu cầu: thuế TTĐB đầu ra và thuế TTĐB phải nộp."
    steps = [("Thuế TTĐB của sản phẩm bán ra", round(ra * M), None), ("Thuế TTĐB phải nộp", round(pn * M), None)]
    return "Khấu trừ thuế TTĐB nguyên liệu", p, steps, "Được khấu trừ số thuế TTĐB đã nộp của nguyên liệu tương ứng với sản phẩm tiêu thụ.", TTR, False

def k4(r):
    sl, muc, ten = r.choice([(r.randint(10, 500) * 1000, 2000, "lít xăng"), (r.randint(10, 500) * 1000, 1000, "lít dầu diesel"), (r.randint(1, 50) * 1000, 50000, "kg túi ni lông thuộc diện chịu thuế"), (r.randint(1, 100), 15000, "tấn than")])
    p = f"Cơ sở nhập khẩu {vn(sl)} {ten}, mức thuế bảo vệ môi trường cho trong đề là {vn(muc)} đồng/đơn vị.\nYêu cầu: thuế BVMT phải nộp."
    return "Thuế bảo vệ môi trường", p, [("Thuế BVMT", sl * muc, None)], f"{vn(sl)} × {vn(muc)} đồng.", "Luật Thuế BVMT 2010 và biểu thuế hiện hành", False

def k5(r):
    sl, gia, ts = r.randint(1, 200) * 100, r.choice([80000, 120000, 250000, 400000, 1_500_000]), r.choice([3, 5, 7, 10, 12, 15])
    t = sl * gia * ts / 100
    p = f"Doanh nghiệp khai thác {vn(sl)} đơn vị tài nguyên, giá tính thuế tài nguyên {vn(gia)} đồng/đơn vị, thuế suất cho trong đề {ts}%.\nYêu cầu: thuế tài nguyên phải nộp."
    return "Thuế tài nguyên", p, [("Thuế tài nguyên", round(t), None)], f"{vn(sl)} × {vn(gia)} × {ts}%.", "Luật Thuế tài nguyên 2009", False

def k6(r):
    gb, ts = pick(r, 50, 2000), r.choice([20, 30, 35, 40])
    gtt = gb / (1 + ts / 100); thue = gtt * ts / 100; vat = gb * 0.1
    p = f"Cơ sở kinh doanh karaoke/mát-xa có doanh thu dịch vụ chưa có thuế GTGT (đã gồm TTĐB) {tr(gb)}, thuế suất TTĐB {ts}%, thuế GTGT 10%.\nYêu cầu: giá tính thuế TTĐB, thuế TTĐB, thuế GTGT đầu ra."
    steps = [("Giá tính thuế TTĐB", round(gtt * M), 3), ("Thuế TTĐB", round(thue * M), 3), ("Thuế GTGT đầu ra", round(vat * M), None)]
    return "Thuế TTĐB dịch vụ", p, steps, "Giá tính TTĐB = doanh thu chưa GTGT/(1 + thuế suất TTĐB); GTGT tính trên giá chưa GTGT (đã gồm TTĐB).", TTR, False

gen(T, "khac", "bt-k", [k1, k2, k3, k4, k5, k6], 18)

# ---------------- HỘ KINH DOANH ----------------
HKR = "NĐ 68/2026/NĐ-CP (sđ bởi NĐ 141/2026/NĐ-CP); Luật 09/2026/QH16"
HK_CASES = [("phân phối, cung cấp hàng hóa", 1, 0.5), ("dịch vụ, xây dựng không bao thầu nguyên vật liệu", 5, 2), ("sản xuất, vận tải, dịch vụ có gắn với hàng hóa, xây dựng có bao thầu nguyên vật liệu", 3, 1.5), ("hoạt động kinh doanh khác", 2, 1)]
def h1(r):
    name, g, c = r.choice(HK_CASES); dt = pick(r, 1010, 3000, 10)
    p = f"Hộ kinh doanh ngành {name} có doanh thu năm {tr(dt)} (trên ngưỡng 1 tỷ đồng không chịu thuế). Áp dụng tỷ lệ cho trong đề: GTGT {vn(g,1)}%, TNCN {vn(c,1)}%.\nYêu cầu: thuế GTGT, thuế TNCN và tổng."
    tn = (dt - 1000) * c / 100
    steps = [("Thuế GTGT", round(dt * g / 100 * M), None), ("Thuế TNCN", round(tn * M), None), ("Tổng thuế", round((dt * g / 100 + tn) * M), None)]
    return "Thuế hộ kinh doanh theo tỷ lệ trên doanh thu", p, steps, f"• GTGT tính trên toàn bộ doanh thu: {vn(dt)} × {vn(g,1)}%.\n• TNCN tính trên phần doanh thu vượt 1 tỷ đồng: ({vn(dt)} − 1.000) × {vn(c,1)}% = {vn(tn,2)} triệu.", HKR, True

def h2(r):
    a, b = r.sample(HK_CASES, 2); da, dbb = pick(r, 600, 1500, 10), pick(r, 600, 1500, 10)
    g = da * a[1] / 100 + dbb * b[1] / 100
    p = f"Hộ kinh doanh có hai hoạt động: {a[0]} doanh thu {tr(da)}; {b[0]} doanh thu {tr(dbb)} (tổng doanh thu trên ngưỡng 1 tỷ đồng). Tỷ lệ GTGT cho trong đề: hoạt động 1 {vn(a[1],1)}%, hoạt động 2 {vn(b[1],1)}%.\nYêu cầu: tổng thuế GTGT."
    steps = [("Tổng thuế GTGT", round(g * M), None)]
    return "Hộ kinh doanh nhiều ngành nghề", p, steps, "Thuế GTGT tính riêng theo từng nhóm ngành trên toàn bộ doanh thu rồi cộng lại.", HKR, True

def h3(r):
    ts, dt = r.choice([(5, 2), (5, 2)]), pick(r, 1010, 5000, 10)
    p = f"Cá nhân cho thuê nhà có doanh thu cho thuê năm {tr(dt)} (trên ngưỡng 1 tỷ đồng). Áp dụng tỷ lệ cho trong đề: GTGT 5%, TNCN 5%.\nYêu cầu: thuế GTGT và thuế TNCN."
    steps = [("Thuế GTGT", round(dt * 0.05 * M), None), ("Thuế TNCN", round((dt - 1000) * 0.05 * M), None)]
    return "Cá nhân cho thuê tài sản", p, steps, f"• GTGT = {vn(dt)} × 5% (toàn bộ doanh thu).\n• TNCN = ({vn(dt)} − 1.000) × 5% (trừ 1 tỷ đồng/năm).", HKR, True

gen(T, "hkd", "bt-h", [h1, h2, h3], 35)
