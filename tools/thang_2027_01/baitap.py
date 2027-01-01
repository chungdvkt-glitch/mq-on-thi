# Cập nhật tháng 01/2027 – bài tập tính toán. Đáp số tính bằng code.
from datetime import date, timedelta

def ngay_cham(han, nop):
    """Số ngày chậm nộp: từ ngày sau hạn đến ngày liền trước ngày nộp."""
    return (nop - han).days - 1

def vn(x):
    return f"{x:,.0f}".replace(",", ".")

def lui_ngay_nghi(d):
    while d.weekday() >= 5: d += timedelta(days=1)
    return d

XS = []
def X(old, topic, title, prompt, steps, solution, ref):
    XS.append(dict(_old=old, topic=topic, title=title, prompt=prompt, steps=[dict(label=l, answer=round(a), unit=u, tol=(0 if u == "ngày" else 2)) for l, a, u in steps], solution=solution, ref=ref))

# 1. thay bt-p-05-003 (TNCN cổ tức)
lai, ct = 64_000_000, 36_000_000
X("bt-p-05-003", "tncn", "Thuế TNCN từ đầu tư vốn: lãi trái phiếu và cổ tức",
  "Năm 2026, cá nhân cư trú nhận lãi trái phiếu doanh nghiệp 64 triệu đồng và cổ tức bằng tiền 36 triệu đồng.\nYêu cầu: thuế TNCN từng khoản và tổng số thuế.",
  [("Thuế TNCN lãi trái phiếu", lai * .05, "đồng"), ("Thuế TNCN cổ tức", ct * .05, "đồng"), ("Tổng thuế TNCN", (lai + ct) * .05, "đồng")],
  "Lãi trái phiếu doanh nghiệp (không phải trái phiếu Chính phủ) và cổ tức đều là thu nhập từ đầu tư vốn, thuế suất 5% trên từng lần nhận: 64 × 5% = 3,2 triệu; 36 × 5% = 1,8 triệu; tổng 5 triệu.",
  "Luật Thuế TNCN 109/2025/QH15 (sđ Luật 09/2026/QH16); NĐ 253/2026/NĐ-CP; TT 87/2026/TT-BTC")

# 2. thay bt-q-06-004 (chậm nộp khai quý, hạn rơi thứ Bảy)
han0 = date(2026, 10, 31); assert han0.weekday() == 5
han = lui_ngay_nghi(han0); assert han == date(2026, 11, 2)
nop = date(2026, 11, 12); n = ngay_cham(han, nop); st = 150_000_000
X("bt-q-06-004", "qlt", "Chậm nộp thuế khai quý, hạn nộp rơi vào ngày nghỉ",
  "Thuế GTGT quý 3/2026 khai theo quý, số phải nộp 150 triệu đồng. Hạn nộp là ngày cuối cùng của tháng đầu quý sau (31/10/2026 là thứ Bảy). Doanh nghiệp nộp tiền ngày 12/11/2026.\nYêu cầu: số ngày chậm nộp và tiền chậm nộp.",
  [("Số ngày chậm nộp", n, "ngày"), ("Tiền chậm nộp", st * .0003 * n, "đồng")],
  f"Hạn nộp 31/10/2026 là thứ Bảy nên lùi sang thứ Hai 02/11/2026. Tính từ 03/11 đến 11/11: {n} ngày. Tiền chậm nộp = 150 triệu × 0,03% × {n} = {vn(st*.0003*n)} đồng.",
  "Khoản 3, khoản 7 Điều 10 NĐ 252/2026/NĐ-CP; Điều 16 Luật QLT 108/2025/QH15")

# 3. thay x1 (chậm nộp do khai bổ sung tăng)
han0 = date(2026, 9, 20); assert han0.weekday() == 6
han = lui_ngay_nghi(han0); nop = date(2026, 10, 5); n = ngay_cham(han, nop); st = 40_000_000
X("x1", "qlt", "Tiền chậm nộp khi khai bổ sung làm tăng thuế",
  "Tờ khai thuế GTGT tháng 8/2026 (hạn nộp 20/9/2026 là Chủ nhật). Ngày 05/10/2026 doanh nghiệp tự phát hiện sai sót, khai bổ sung làm tăng số thuế phải nộp 40 triệu đồng và nộp ngay số tăng thêm trong ngày.\nYêu cầu: số ngày chậm nộp và tiền chậm nộp.",
  [("Số ngày chậm nộp", n, "ngày"), ("Tiền chậm nộp", st * .0003 * n, "đồng")],
  f"Hạn nộp lùi sang thứ Hai 21/9/2026. Khai bổ sung tăng thuế phải nộp tiền chậm nộp trên số tăng, tính từ 22/9 đến 04/10: {n} ngày. Tiền = 40 triệu × 0,03% × {n} = {vn(st*.0003*n)} đồng.",
  "Khoản 5 Điều 12, Điều 16 Luật QLT 108/2025/QH15; Điều 10 NĐ 252/2026/NĐ-CP")

# 4. thay bt-q-01-001 (chậm nộp nộp nhiều lần, hạn rơi Chủ nhật)
han0 = date(2026, 12, 20); assert han0.weekday() == 6
han = lui_ngay_nghi(han0); n1 = ngay_cham(han, date(2026, 12, 28)); n2 = ngay_cham(han, date(2027, 1, 8))
t1, t2 = 30_000_000 * .0003 * n1, 50_000_000 * .0003 * n2
X("bt-q-01-001", "qlt", "Tiền chậm nộp khi nộp thuế thành nhiều lần",
  "Thuế TNCN tháng 11/2026 doanh nghiệp phải nộp 80 triệu đồng, hạn nộp 20/12/2026 là Chủ nhật. Doanh nghiệp nộp 30 triệu ngày 28/12/2026 và nộp 50 triệu còn lại ngày 08/01/2027.\nYêu cầu: số ngày chậm nộp của từng lần và tổng tiền chậm nộp.",
  [("Số ngày chậm nộp lần 1", n1, "ngày"), ("Số ngày chậm nộp lần 2", n2, "ngày"), ("Tổng tiền chậm nộp", t1 + t2, "đồng")],
  f"Hạn nộp lùi sang thứ Hai 21/12/2026. Lần 1: 22/12 đến 27/12 = {n1} ngày; 30 triệu × 0,03% × {n1} = {vn(t1)} đồng. Lần 2: 22/12/2026 đến 07/01/2027 = {n2} ngày; 50 triệu × 0,03% × {n2} = {vn(t2)} đồng. Tổng {vn(t1+t2)} đồng.",
  "Điều 16 Luật QLT 108/2025/QH15; khoản 2, khoản 7 Điều 10 NĐ 252/2026/NĐ-CP")

# 5. thay bt-g-05-003 (GTGT phân bổ đầu vào dùng chung)
dt_ct, dt_kct, dv_rieng, dv_chung = 1000e6, 250e6, 35e6, 50e6
dra = dt_ct * .1; kt = dv_rieng + dv_chung * dt_ct / (dt_ct + dt_kct)
X("bt-g-05-003", "gtgt", "Khấu trừ thuế đầu vào dùng chung cho hàng chịu thuế và không chịu thuế",
  "Tháng 10/2026, công ty E (khấu trừ):\n• Doanh thu hàng chịu thuế 10% (chưa thuế) 1.000 triệu; doanh thu hàng không chịu thuế GTGT 250 triệu.\n• Thuế GTGT đầu vào dùng riêng cho hàng chịu thuế 35 triệu; đầu vào dùng chung cho cả hai loại 50 triệu (không hạch toán riêng được).\nYêu cầu: thuế đầu ra, thuế đầu vào được khấu trừ, thuế GTGT phải nộp.",
  [("Thuế GTGT đầu ra", dra, "đồng"), ("Thuế đầu vào được khấu trừ", kt, "đồng"), ("Thuế GTGT phải nộp", dra - kt, "đồng")],
  "Đầu ra = 1.000 × 10% = 100 triệu. Đầu vào dùng chung phân bổ theo tỷ lệ doanh thu chịu thuế: 50 × 1.000/1.250 = 40; cộng đầu vào riêng 35 → 75 triệu. Phải nộp = 100 − 75 = 25 triệu.",
  "Điều 14 Luật Thuế GTGT 48/2024/QH15; NĐ 181/2025/NĐ-CP (VBHN 67/2026)")

# ---- Bài mới theo văn bản mới ----
sl, gia = 300_000, 15_000
X(None, "khac", "Thuế khâu nhập khẩu xăng trong quý I/2027",
  "Ngày 15/01/2027, doanh nghiệp đầu mối nhập khẩu 300.000 lít xăng RON95 không pha etanol, trị giá tính thuế nhập khẩu 15.000 đồng/lít. Thuế suất GTGT 10%. Áp dụng chính sách thuế xăng dầu hiện hành trong quý I/2027.\nYêu cầu: thuế nhập khẩu, thuế TTĐB, thuế BVMT, thuế GTGT khâu nhập khẩu.",
  [("Thuế nhập khẩu", 0, "đồng"), ("Thuế TTĐB", 0, "đồng"), ("Thuế BVMT", 0, "đồng"), ("Thuế GTGT khâu nhập khẩu", sl * gia * .1, "đồng")],
  "Đến hết 31/3/2027: thuế nhập khẩu ưu đãi xăng 0% (NĐ 72/2026, kéo dài bởi NQ 54/2026/NQ-CP); TTĐB xăng 0% (NQ 45/2026/NQ-CP); BVMT 0 đồng/lít (NQ 19/2026/QH16, kéo dài bởi NQ 54/2026/NQ-CP). Thuế GTGT tính theo Luật Thuế GTGT: (4.500 triệu + 0 + 0 + 0) × 10% = 450 triệu.",
  "NQ 19/2026/QH16; NQ 45/2026/NQ-CP; NQ 54/2026/NQ-CP; Luật Thuế GTGT 48/2024/QH15")
X(None, "gtgt", "Thuế suất GTGT trước và sau khi hết giảm thuế 8%",
  "Công ty bán đồ nội thất (thuộc diện giảm thuế năm 2026, thuế suất thông thường 10%):\n• Lô 1 giao hàng, lập hóa đơn ngày 28/12/2026, giá chưa thuế 500 triệu.\n• Lô 2 giao hàng, lập hóa đơn ngày 04/01/2027, giá chưa thuế 300 triệu.\nYêu cầu: thuế GTGT đầu ra từng lô và tổng.",
  [("Thuế GTGT lô 1", 500e6 * .08, "đồng"), ("Thuế GTGT lô 2", 300e6 * .10, "đồng"), ("Tổng thuế GTGT đầu ra", 500e6 * .08 + 300e6 * .10, "đồng")],
  "Lô 1 thuộc thời gian giảm thuế (đến hết 31/12/2026): 500 × 8% = 40 triệu. Lô 2 từ 01/01/2027 không còn giảm: 300 × 10% = 30 triệu. Tổng 70 triệu.",
  "Khoản 1 Điều 1 NQ 204/2025/QH15; NĐ 174/2025/NĐ-CP; Luật Thuế GTGT 48/2024/QH15")
X(None, "hkd", "Hộ kinh doanh tính GTGT theo tỷ lệ % khi hết giảm 20%",
  "Hộ kinh doanh bán hàng hóa, doanh thu năm trên 01 tỷ đồng, tỷ lệ % tính thuế GTGT là 1%. Doanh thu quý 4/2026 là 900 triệu, quý 1/2027 là 900 triệu.\nYêu cầu: thuế GTGT từng quý.",
  [("Thuế GTGT quý 4/2026", 900e6 * .01 * .8, "đồng"), ("Thuế GTGT quý 1/2027", 900e6 * .01, "đồng")],
  "Năm 2026 được giảm 20% mức tỷ lệ %: 900 × 1% × 80% = 7,2 triệu. Từ 01/01/2027 hết giảm: 900 × 1% = 9 triệu.",
  "NQ 204/2025/QH15; NĐ 174/2025/NĐ-CP; NĐ 68/2026/NĐ-CP")
