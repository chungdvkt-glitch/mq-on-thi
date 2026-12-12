# Bộ sinh bài tập kế toán: định khoản (nhập số hiệu tài khoản cấp 1 hoặc cấp 2 thông dụng) và tính toán.
A99 = R_99
def TK(label, so): return (label, so, 0, "TK")

def a1(r):
    g, ts, tt = pick(r, 10, 900), r.choice([5, 10]), r.choice([("chưa thanh toán", 331), ("trả bằng chuyển khoản", 112), ("trả bằng tiền mặt", 111)])
    if tt[1] == 111 and g * (1 + ts / 100) >= 5: tt = ("chưa thanh toán", 331)
    loai = r.choice([("nguyên vật liệu", 152), ("công cụ dụng cụ", 153), ("hàng hóa", 156)])
    p = f"Doanh nghiệp (khấu trừ thuế GTGT) mua {loai[0]} nhập kho, giá chưa thuế {tr(g)}, thuế GTGT {ts}%, {tt[0]}.\nYêu cầu: định khoản (nhập số hiệu tài khoản) và số tiền."
    steps = [TK("TK ghi Nợ (hàng nhập kho)", loai[1]), ("Số tiền ghi Nợ TK hàng", g * M, 0), TK("TK ghi Nợ (thuế được khấu trừ)", 133), ("Số tiền thuế", round(g * ts / 100 * M), 0), TK("TK ghi Có", tt[1]), ("Tổng số tiền ghi Có", round(g * (1 + ts / 100) * M), 0)]
    return "Định khoản mua hàng nhập kho", p, steps, f"Nợ {loai[1]}: {vn(g)} tr; Nợ 133: {vn(g*ts/100,2)} tr / Có {tt[1]}: {vn(g*(1+ts/100),2)} tr.", A99, False

def a2(r):
    gb, gv, kh = pick(r, 20, 2000), 0, r.choice([("chưa thu tiền", 131), ("thu chuyển khoản", 112)])
    gv = round(gb * r.uniform(0.55, 0.9))
    p = f"Doanh nghiệp (khấu trừ) xuất kho thành phẩm bán cho khách, giá vốn {tr(gv)}, giá bán chưa thuế {tr(gb)}, thuế GTGT 10%, {kh[0]}.\nYêu cầu: định khoản ghi nhận doanh thu và giá vốn."
    steps = [TK("Doanh thu – TK ghi Nợ", kh[1]), ("Tổng tiền thanh toán", round(gb * 1.1 * M), 0), TK("TK ghi Có doanh thu", 511), TK("TK ghi Có thuế GTGT đầu ra", 3331), ("Thuế GTGT đầu ra", round(gb * 0.1 * M), 0),
             TK("Giá vốn – TK ghi Nợ", 632), TK("Giá vốn – TK ghi Có", 155), ("Giá vốn", gv * M, 0)]
    return "Định khoản bán thành phẩm", p, steps, f"Nợ {kh[1]} / Có 511, Có 3331; đồng thời Nợ 632 / Có 155: {vn(gv)} tr.", A99, False

def a3(r):
    bp = r.choice([("công nhân trực tiếp sản xuất", 622), ("nhân viên quản lý phân xưởng", 627), ("nhân viên bán hàng", 641), ("nhân viên quản lý doanh nghiệp", 642)])
    l = pick(r, 30, 900); bh = round(l * r.uniform(0.6, 1.0))
    dn, nld = bh * 0.235, bh * 0.105
    p = f"Tiền lương phải trả {bp[0]} trong tháng {tr(l)}; tiền lương đóng bảo hiểm {tr(bh)}. Tỷ lệ: DN đóng bảo hiểm 21,5% + KPCĐ 2%; NLĐ đóng 10,5%.\nYêu cầu: định khoản tiền lương và các khoản trích theo lương."
    steps = [TK("Tiền lương – TK ghi Nợ", bp[1]), TK("Tiền lương – TK ghi Có", 334), ("Tiền lương", l * M, 0), ("Số DN trích vào chi phí (23,5%)", round(dn * M), 2),
             TK("Phần NLĐ đóng – TK ghi Nợ", 334), TK("Phần NLĐ đóng – TK ghi Có", 338), ("Số trừ lương NLĐ (10,5%)", round(nld * M), 2)]
    return "Định khoản tiền lương và trích theo lương", p, steps, f"Nợ {bp[1]} / Có 334: {vn(l)}; Nợ {bp[1]} / Có 338: {vn(dn,3)}; Nợ 334 / Có 338: {vn(nld,3)} (triệu).", A99 + "; Luật BHXH 41/2024/QH15", False

def a4(r):
    ng, n = pick(r, 60, 6000), r.choice([3, 4, 5, 6, 8, 10, 15, 20])
    bp = r.choice([("phân xưởng sản xuất", 627), ("bộ phận bán hàng", 641), ("bộ phận quản lý", 642)]); th = r.randint(1, 12)
    nam = ng / n; thang = nam / 12; nam1 = thang * (13 - th)
    p = f"TSCĐ dùng ở {bp[0]} nguyên giá {tr(ng)}, thời gian khấu hao {n} năm, đường thẳng, đưa vào sử dụng từ đầu tháng {th}/2026 (trích tròn tháng).\nYêu cầu: khấu hao năm, khấu hao tháng, khấu hao năm 2026, định khoản."
    steps = [("Khấu hao năm", round(nam * M), 2), ("Khấu hao tháng", round(thang * M), 2), ("Khấu hao năm 2026", round(nam1 * M), 3), TK("TK ghi Nợ", bp[1]), TK("TK ghi Có", 214)]
    return "Khấu hao TSCĐ đường thẳng", p, steps, f"Năm = {vn(ng)}/{n}; tháng = năm/12; năm 2026 = tháng × {13-th}. Nợ {bp[1]} / Có 214.", "TT 45/2013/TT-BTC; " + A99, False

def a5(r):
    q0, p0 = r.randint(1, 50) * 10, r.choice([10000, 12000, 15000, 20000, 25000])
    q1, p1_ = r.randint(1, 50) * 10, p0 + r.choice([500, 1000, 2000, 3000])
    xu = r.randint(1, (q0 + q1) // 10) * 10
    fifo = min(xu, q0) * p0 + max(xu - q0, 0) * p1_
    bq = (q0 * p0 + q1 * p1_) / (q0 + q1)
    p = f"Vật liệu tồn đầu kỳ {q0} kg × {vn(p0)} đ; nhập trong kỳ {q1} kg × {vn(p1_)} đ; xuất trong kỳ {xu} kg (sau khi nhập).\nYêu cầu: trị giá xuất theo FIFO, đơn giá bình quân cuối kỳ, trị giá xuất theo bình quân (làm tròn đến đồng)."
    steps = [("Trị giá xuất FIFO", fifo, 0), ("Đơn giá bình quân", round(bq), 1, "đ/kg"), ("Trị giá xuất bình quân", round(bq * xu), 2 * xu // 10 + 2)]
    return "Tính giá xuất kho", p, steps, f"FIFO: xuất hết lô đầu kỳ rồi đến lô nhập. BQ = ({q0}×{vn(p0)} + {q1}×{vn(p1_)})/({q0+q1}).", "VAS 02", False

def a6(r):
    ng = pick(r, 100, 3000); hm = round(ng * r.uniform(0.3, 1.0)); ban = pick(r, 0, 800); cp = pick(r, 0, 50)
    gtcl = ng - hm; lai = ban - gtcl - cp
    p = f"Thanh lý TSCĐ nguyên giá {tr(ng)}, hao mòn lũy kế {tr(hm)}; tiền thu thanh lý chưa thuế {tr(ban)}; chi phí thanh lý {tr(cp)}.\nYêu cầu: giá trị còn lại, chi phí khác, lãi (lỗ) thanh lý (âm nếu lỗ), tài khoản ghi nhận giá trị còn lại và tiền thu."
    steps = [("Giá trị còn lại", gtcl * M, 0), ("Tổng chi phí khác", (gtcl + cp) * M, 0), ("Lãi (lỗ) thanh lý", lai * M, 0), TK("TK ghi nhận giá trị còn lại", 811), TK("TK ghi nhận tiền thu thanh lý", 711)]
    return "Thanh lý TSCĐ", p, steps, f"GTCL = {vn(ng)} − {vn(hm)}; chi phí khác = GTCL + chi phí thanh lý; lãi = {vn(ban)} − chi phí khác.", A99, False

def a7(r):
    no, th = pick(r, 10, 900), r.choice([(4, 0), (7, 30), (11, 30), (14, 50), (20, 50), (26, 70), (32, 70), (40, 100)])
    dp = no * th[1] / 100
    p = f"Khoản nợ phải thu {tr(no)} quá hạn thanh toán {th[0]} tháng, doanh nghiệp đã đòi nhiều lần chưa thu được.\nYêu cầu: tỷ lệ trích dự phòng (%), số dự phòng, định khoản."
    steps = [("Tỷ lệ trích", th[1], 0, "%"), ("Số dự phòng", round(dp * M), 0), TK("TK ghi Nợ", 642), TK("TK ghi Có", 2293)]
    return "Dự phòng nợ phải thu khó đòi", p, steps, "Dưới 6 tháng: chưa trích; 6 tháng–dưới 1 năm 30%; 1–dưới 2 năm 50%; 2–dưới 3 năm 70%; từ 3 năm 100%.", "TT 48/2019/TT-BTC; " + A99, False

def a8(r):
    tong, ky, th = pick(r, 12, 600, 12), r.choice([6, 12, 24]), r.randint(1, 12)
    thang = tong / ky; n = min(13 - th, ky)
    p = f"Ngày 01/{th:02d}/2026 doanh nghiệp trả trước tiền thuê văn phòng {ky} tháng, tổng {tr(tong)} (chưa thuế), dùng cho bộ phận quản lý.\nYêu cầu: chi phí mỗi tháng, chi phí năm 2026, số còn lại trên TK chờ phân bổ cuối năm, TK theo dõi."
    steps = [("Chi phí mỗi tháng", round(thang * M), 2), ("Chi phí năm 2026", round(thang * n * M), 2), ("Số còn lại cuối năm", round((tong - thang * n) * M), 2), TK("TK theo dõi chi phí chờ phân bổ", 242)]
    return "Phân bổ chi phí trả trước", p, steps, f"Phân bổ đều {ky} tháng; năm 2026 có {n} tháng. Nợ 242 / Có 112 khi trả; hằng tháng Nợ 642 / Có 242.", A99, False

def a9(r):
    tong, ky, th = pick(r, 12, 900, 12), r.choice([3, 6, 12, 24, 36]), r.randint(1, 12)
    thang = tong / ky; n = min(13 - th, ky)
    p = f"Ngày 01/{th:02d}/2026 doanh nghiệp nhận trước tiền cho thuê tài sản {ky} tháng, tổng {tr(tong)} (chưa thuế), ghi nhận doanh thu theo thời gian.\nYêu cầu: doanh thu năm 2026, số còn trên TK doanh thu chờ phân bổ, số hiệu TK đó."
    steps = [("Doanh thu năm 2026", round(thang * n * M), 2), ("Số còn chờ phân bổ cuối năm", round((tong - thang * n) * M), 2), TK("TK doanh thu chờ phân bổ", 3387)]
    return "Doanh thu nhận trước", p, steps, "Nhận tiền: Nợ 112 / Có 3387 (và 3331); hằng tháng Nợ 3387 / Có 511.", A99, False

def a10(r):
    usd, tg0, tg1 = r.randint(1, 100) * 1000, r.choice([24800, 25000, 25200, 25400]), 0
    tg1 = tg0 + r.choice([-300, -200, -100, 100, 200, 300, 400])
    cl = usd * (tg1 - tg0)
    p = f"Doanh nghiệp nợ nhà cung cấp {vn(usd)} USD, đã ghi sổ theo tỷ giá {vn(tg0)} đ/USD. Khi thanh toán, tỷ giá chuyển khoản là {vn(tg1)} đ/USD.\nYêu cầu: số VND chi ra, chênh lệch tỷ giá (dương là lỗ, âm là lãi), TK ghi nhận."
    steps = [("Số VND chi ra", usd * tg1, 0), ("Chênh lệch (dương lỗ, âm lãi)", cl, 0), TK("TK ghi nhận", 635 if cl > 0 else 515)]
    return "Chênh lệch tỷ giá khi thanh toán nợ", p, steps, "Lỗ tỷ giá ghi TK 635; lãi ghi TK 515.", "VAS 10; " + A99, False

def a11(r):
    dt = pick(r, 500, 20000); gt = pick(r, 0, 300); gv = round((dt - gt) * r.uniform(0.5, 0.8))
    dttc, cptc, cpbh, cpql, tnk, cpk = pick(r, 0, 200), pick(r, 0, 300), pick(r, 20, 900), pick(r, 50, 1200), pick(r, 0, 100), pick(r, 0, 80)
    dtt = dt - gt; lng = dtt - gv; lnt = lng + dttc - cptc - cpbh - cpql; lnk = tnk - cpk; lntt = lnt + lnk
    p = (f"Số liệu năm (triệu đồng): doanh thu bán hàng {vn(dt)}; giảm trừ {vn(gt)}; giá vốn {vn(gv)}; DT tài chính {vn(dttc)}; CP tài chính {vn(cptc)}; CP bán hàng {vn(cpbh)}; "
         f"CP quản lý {vn(cpql)}; thu nhập khác {vn(tnk)}; chi phí khác {vn(cpk)}.\nYêu cầu (nhập theo đồng): doanh thu thuần, lợi nhuận gộp, LN thuần HĐKD, lợi nhuận khác, LN kế toán trước thuế.")
    steps = [("Doanh thu thuần", dtt * M, 0), ("Lợi nhuận gộp", lng * M, 0), ("LN thuần từ HĐKD", lnt * M, 0), ("Lợi nhuận khác", lnk * M, 0), ("LN kế toán trước thuế", lntt * M, 0)]
    return "Lập báo cáo kết quả kinh doanh", p, steps, "DTT = DT − giảm trừ; LN gộp = DTT − giá vốn; LN thuần = LN gộp + DTTC − CPTC − CPBH − CPQL; LN khác = TN khác − CP khác.", A99, False

def a12(r):
    ln, kh, pt, htk, ptra, dp = pick(r, -200, 3000), pick(r, 10, 500), pick(r, -300, 300), pick(r, -300, 300), pick(r, -300, 300), pick(r, 0, 100)
    lc = ln + kh + dp - pt - htk + ptra
    def bd(x): return ("tăng " if x >= 0 else "giảm ") + vn(abs(x))
    p = f"Lập LCTT theo phương pháp gián tiếp (triệu đồng): lợi nhuận trước thuế {vn(ln)}; khấu hao {vn(kh)}; trích lập dự phòng {vn(dp)}; phải thu {bd(pt)}; hàng tồn kho {bd(htk)}; phải trả (không gồm lãi vay, thuế) {bd(ptra)}. Bỏ qua các yếu tố khác.\nYêu cầu (theo đồng): lưu chuyển tiền thuần từ hoạt động kinh doanh."
    return "Lưu chuyển tiền tệ gián tiếp", p, [("LCTT thuần từ HĐKD", lc * M, 0)], "Cộng khấu hao, dự phòng; trừ tăng phải thu và tồn kho; cộng tăng phải trả (giảm thì ngược lại).", "VAS 24; " + A99, False

def a13(r):
    dd0, cp, dd1, sl = pick(r, 0, 300), pick(r, 300, 5000), pick(r, 0, 400), r.randint(1, 200) * 100
    gt = dd0 + cp - dd1
    p = f"Chi phí sản xuất dở dang đầu kỳ {tr(dd0)}; chi phí sản xuất phát sinh trong kỳ (621, 622, 627) {tr(cp)}; dở dang cuối kỳ {tr(dd1)}. Hoàn thành nhập kho {vn(sl)} sản phẩm.\nYêu cầu: tổng giá thành, giá thành đơn vị (làm tròn đồng), định khoản nhập kho."
    steps = [("Tổng giá thành", gt * M, 0), ("Giá thành đơn vị", round(gt * M / sl), 1, "đ/sp"), TK("TK ghi Nợ", 155), TK("TK ghi Có", 154)]
    return "Tính giá thành sản phẩm", p, steps, "Tổng giá thành = DD đầu + CP phát sinh − DD cuối; Nợ 155 / Có 154.", A99, False

def a14(r):
    g, ck, vc, ts = pick(r, 50, 3000), r.choice([0, 1, 2, 3, 5]), pick(r, 0, 60), r.choice([0, 0, 2])
    ngc = g * (1 - ck / 100) + vc + g * ts / 100
    p = f"Mua máy móc giá chưa thuế GTGT {tr(g)}, chiết khấu thương mại {ck}% trên giá mua, chi phí vận chuyển lắp đặt chưa thuế {tr(vc)}" + (f", lệ phí/thuế không hoàn lại {ts}% trên giá mua" if ts else "") + "; doanh nghiệp khấu trừ thuế GTGT.\nYêu cầu: nguyên giá TSCĐ và TK ghi Nợ."
    steps = [("Nguyên giá TSCĐ", round(ngc * M), 0), TK("TK ghi Nợ", 211)]
    return "Xác định nguyên giá TSCĐ", p, steps, "Nguyên giá = giá mua − chiết khấu thương mại + chi phí trực tiếp + thuế không hoàn lại; không gồm thuế GTGT được khấu trừ.", "VAS 03; " + A99, False

gen(K, "nghiepvu", "bt-a", [a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a13, a14], 10)
gen(K, "bctc", "bt-b", [a11, a12], 15)
