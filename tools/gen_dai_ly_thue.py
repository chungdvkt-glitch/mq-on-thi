# Sinh gói nội dung "Đại lý thuế" cho MQ Ôn Thi. Chạy: python3 gen_dai_ly_thue.py <thư mục data>
import json, sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bank_util import add_batch
HERE = os.path.dirname(os.path.abspath(__file__))

OUT = sys.argv[1]
os.makedirs(os.path.join(OUT, "dai-ly-thue"), exist_ok=True)

def pack(sid, name, topics):
    return {"id": sid, "name": name, "version": "2026.12.14", "topics": [{"id": a, "name": b} for a, b in topics],
            "notes": [], "cards": [], "questions": [], "exercises": []}

def mk(p):
    c = {"n": 0, "c": 0, "q": 0, "x": 0}
    def N(t, title, body, ref, review=False):
        c["n"] += 1; p["notes"].append({"id": f"n{c['n']}", "topic": t, "title": title, "body": body, "ref": ref, **({"review": True} if review else {})})
    def C(t, front, back, ref, review=False):
        c["c"] += 1; p["cards"].append({"id": f"c{c['c']}", "topic": t, "front": front, "back": back, "ref": ref, **({"review": True} if review else {})})
    def Q(t, q, opts, ans, explain, ref, review=False):
        c["q"] += 1; p["questions"].append({"id": f"q{c['q']}", "topic": t, "q": q, "options": opts, "answer": "ABCD".index(ans), "explain": explain, "ref": ref, **({"review": True} if review else {})})
    def X(t, title, prompt, steps, solution, ref, review=False):
        c["x"] += 1; p["exercises"].append({"id": f"x{c['x']}", "topic": t, "title": title, "prompt": prompt,
            "steps": [{"label": a, "answer": b, "unit": "đồng", **({"tol": tol} if tol else {})} for a, b, tol in steps],
            "solution": solution, "ref": ref, **({"review": True} if review else {})})
    return N, C, Q, X

# ======================= MÔN PHÁP LUẬT VỀ THUẾ =======================
T = pack("thue", "Pháp luật về thuế", [
    ("qlt", "Quản lý thuế và đại lý thuế"), ("hoadon", "Hóa đơn điện tử"), ("gtgt", "Thuế GTGT"),
    ("tndn", "Thuế TNDN"), ("tncn", "Thuế TNCN"), ("hkd", "Hộ, cá nhân kinh doanh"), ("ntnn", "Thuế nhà thầu nước ngoài"), ("khac", "Thuế TTĐB, BVMT, tài nguyên, lệ phí")])
N, C, Q, X = mk(T)
R_QLT = "Luật Quản lý thuế 108/2025/QH15; NĐ 252/2026/NĐ-CP"
R_HD = "NĐ 254/2026/NĐ-CP; TT 91/2026/TT-BTC"
R_GTGT = "Luật Thuế GTGT (VBHN 114/VBHN-VPQH); NĐ hướng dẫn (VBHN 18/VBHN-BTC); TT 69/2025/TT-BTC"
R_TNDN = "Luật Thuế TNDN 67/2025/QH15; NĐ 320/2025/NĐ-CP (sđ NĐ 141/2026); TT 20/2026/TT-BTC"
R_TNCN = "Luật Thuế TNCN 109/2025/QH15 (sđ Luật 09/2026/QH16); NĐ 253/2026/NĐ-CP; TT 87/2026/TT-BTC"

# --- Quản lý thuế ---
N("qlt", "Khung văn bản quản lý thuế mới",
  "• Luật Quản lý thuế 108/2025/QH15 hiệu lực 01/07/2026, thay Luật 38/2019/QH14.\n• Riêng quy định khai thuế TMĐT và hóa đơn điện tử của hộ, cá nhân kinh doanh hiệu lực sớm từ 01/01/2026.\n• NĐ 252/2026/NĐ-CP thay NĐ 126/2020, NĐ 91/2022.\n• TT 89/2026/TT-BTC (thủ tục, mẫu biểu, thay TT 80/2021); TT 90/2026/TT-BTC (đăng ký thuế, thay TT 86/2024).",
  R_QLT)
N("qlt", "Nguyên tắc quản lý thuế",
  "1. Công khai, minh bạch, bình đẳng, lấy người nộp thuế làm trung tâm.\n2. Bản chất hoạt động quyết định nghĩa vụ thuế; nguyên tắc giao dịch độc lập.\n3. Quản lý rủi ro.\n4. Quản lý tuân thủ.\n5. Phù hợp thông lệ quốc tế.", "Luật QLT 108/2025/QH15")
N("qlt", "Công khai thông tin người nộp thuế",
  "Cơ quan thuế được công khai khi NNT:\n• Trốn thuế, chây ỳ không nộp tiền thuế, tiền phạt, tiền chậm nộp.\n• Nợ tiền thuế, tiền phạt, tiền chậm nộp quá 90 ngày kể từ hết hạn nộp.\n• Vi phạm ảnh hưởng quyền lợi, nghĩa vụ thuế của người khác.\n• Không thực hiện yêu cầu của cơ quan quản lý thuế.\nKhi công khai NNT bỏ địa chỉ: chỉ hiện họ tên và 4 ký tự cuối số định danh.", "Điều 4 NĐ 252/2026/NĐ-CP")
N("qlt", "Chế độ ưu tiên cho NNT tuân thủ tốt",
  "Điều kiện: xếp hạng tuân thủ tốt, rủi ro thấp tối thiểu 02 năm liên tục liền kề; kết nối dữ liệu điện tử; có kiểm soát nội bộ.\nƯu tiên: hoàn thuế trước, kiểm tra sau; thủ tục tự động; không đưa vào kế hoạch kiểm tra tại trụ sở (trừ dấu hiệu rủi ro cao).", "Điều 34 Luật 108/2025; Điều 48 NĐ 252/2026")
N("qlt", "Đại lý thuế",
  "• Doanh nghiệp có tối thiểu 02 người có chứng chỉ hành nghề dịch vụ làm thủ tục về thuế, làm việc toàn thời gian.\n• Dịch vụ: đăng ký, khai, nộp, quyết toán thuế; miễn, giảm, hoàn thuế thay NNT; tư vấn thuế; dịch vụ kế toán.\n• Điểm mới: được cung cấp dịch vụ kế toán cho doanh nghiệp siêu nhỏ, hộ và cá nhân kinh doanh khi có ít nhất 01 người có chứng chỉ kế toán viên (Điều 70a Luật Kế toán bổ sung).\n• TT 109/2026/TT-BTC thay TT 10/2021: chuyển từ thi cấp chứng chỉ sang đánh giá năng lực do tổ chức xã hội nghề nghiệp thực hiện.",
  "Điều 40, 51 Luật 108/2025; Điều 64 NĐ 252/2026; TT 109/2026/TT-BTC")
N("qlt", "Thời hạn nộp hồ sơ khai thuế (Điều 10 NĐ 252/2026/NĐ-CP)",
  "• Khoản 1 – khai theo từng lần phát sinh: chậm nhất là ngày thứ 10 kể từ ngày tiếp theo ngày phát sinh nghĩa vụ thuế.\n• Khoản 2 – khai theo tháng: chậm nhất là ngày thứ 20 của tháng tiếp theo tháng phát sinh nghĩa vụ thuế.\n• Khoản 3 – khai theo quý: chậm nhất là ngày cuối cùng của tháng đầu của quý tiếp theo quý phát sinh nghĩa vụ thuế.\n• Khoản 4 – khai theo năm: chậm nhất là ngày cuối cùng của tháng đầu tiên của năm dương lịch hoặc năm tài chính tiếp theo.\n• Khoản 5 điểm a – quyết toán năm: chậm nhất là ngày cuối cùng của tháng thứ 03 kể từ ngày kết thúc kỳ quyết toán thuế.\n• Khoản 5 điểm b – chấm dứt hoạt động, giải thể, phá sản…: chậm nhất là ngày thứ 45 kể từ ngày có quyết định về việc chấm dứt hoạt động, giải thể.\n• Khoản 5 điểm c – cá nhân trực tiếp quyết toán TNCN từ tiền lương, tiền công: chậm nhất là ngày cuối cùng của tháng thứ 04 kể từ ngày kết thúc năm dương lịch.\n• Ngày cuối cùng của thời hạn trùng ngày nghỉ thì tính là ngày làm việc tiếp theo (khoản 7 Điều 3 NĐ 252/2026/NĐ-CP).",
  "Điều 10, khoản 7 Điều 3 NĐ 252/2026/NĐ-CP; Luật QLT 108/2025/QH15")
N("qlt", "Tiền chậm nộp",
  "• Mức tính tiền chậm nộp bằng 0,03%/ngày tính trên số tiền thuế chậm nộp (khoản 2 Điều 16 Luật QLT 108/2025/QH15).\n• Tiền chậm nộp = Số tiền thuế chậm nộp × 0,03% × Số ngày chậm nộp.\n• Số ngày chậm nộp tính liên tục từ ngày tiếp theo ngày hết thời hạn nộp đến ngày liền kề trước ngày nộp tiền vào ngân sách.\n• Tạm nộp thuế TNDN theo quý: tổng 4 quý không thấp hơn 80% số thuế phải nộp theo quyết toán năm, nếu thấp hơn thì phần chênh lệch bị tính tiền chậm nộp (Điều 24 NĐ 252/2026/NĐ-CP).",
  "Điều 16 Luật QLT 108/2025/QH15; Điều 24 NĐ 252/2026/NĐ-CP")
N("qlt", "Khai bổ sung",
  "Được khai bổ sung trong 05 năm kể từ ngày hết hạn nộp hồ sơ khai thuế của kỳ có sai sót, nhưng trước khi cơ quan thuế công bố quyết định thanh tra, kiểm tra tại trụ sở NNT.", R_QLT)

C("qlt", "Luật Quản lý thuế 108/2025/QH15 có hiệu lực từ ngày nào?", "01/07/2026. Riêng khai thuế TMĐT và hóa đơn điện tử của hộ, cá nhân kinh doanh áp dụng từ 01/01/2026.", "Luật 108/2025/QH15")
C("qlt", "NNT nợ thuế quá bao nhiêu ngày thì bị công khai thông tin?", "Quá 90 ngày kể từ ngày hết thời hạn nộp.", "Điều 4 NĐ 252/2026")
C("qlt", "Điều kiện thời gian để hưởng chế độ ưu tiên quản lý thuế?", "Tuân thủ tốt và rủi ro thấp tối thiểu 02 năm liên tục liền kề trước năm đề nghị.", "Điều 48 NĐ 252/2026")
C("qlt", "Đại lý thuế phải có tối thiểu bao nhiêu người có chứng chỉ?", "02 người, làm việc toàn thời gian tại doanh nghiệp.", "Luật 108/2025; NĐ 252/2026")
C("qlt", "Đại lý thuế được làm dịch vụ kế toán cho ai, cần điều kiện gì?", "DN siêu nhỏ, hộ kinh doanh, cá nhân kinh doanh; cần ít nhất 01 người có chứng chỉ kế toán viên.", "Điều 51 Luật 108/2025 (Điều 70a Luật Kế toán)")
C("qlt", "Thời hạn khai bổ sung hồ sơ khai thuế?", "05 năm kể từ ngày hết hạn nộp hồ sơ khai thuế của kỳ có sai sót (trước khi công bố quyết định thanh tra, kiểm tra tại trụ sở).", R_QLT)
C("qlt", "Mã số thuế của cá nhân, hộ kinh doanh hiện nay là gì?", "Số định danh cá nhân.", "TT 90/2026/TT-BTC")
C("qlt", "Mã số thuế 10 số và 13 số dùng cho đối tượng nào?", "10 số: doanh nghiệp, tổ chức. 13 số: đơn vị phụ thuộc, chi nhánh.", "TT 90/2026/TT-BTC")
C("qlt", "Mức tính tiền chậm nộp thuế?", "0,03%/ngày tính trên số tiền thuế chậm nộp (khoản 2 Điều 16 Luật QLT 108/2025/QH15).", "Điều 16 Luật QLT 108/2025/QH15")
C("qlt", "Thời hạn nộp hồ sơ khai thuế theo tháng?", "Chậm nhất là ngày thứ 20 của tháng tiếp theo tháng phát sinh nghĩa vụ thuế.", "Khoản 2 Điều 10 NĐ 252/2026/NĐ-CP")
C("qlt", "Thời hạn nộp hồ sơ khai thuế theo quý?", "Chậm nhất là ngày cuối cùng của tháng đầu của quý tiếp theo quý phát sinh nghĩa vụ thuế.", "Khoản 3 Điều 10 NĐ 252/2026/NĐ-CP")
C("qlt", "Thời hạn nộp hồ sơ khai thuế theo từng lần phát sinh?", "Chậm nhất là ngày thứ 10 kể từ ngày tiếp theo ngày phát sinh nghĩa vụ thuế.", "Khoản 1 Điều 10 NĐ 252/2026/NĐ-CP")
C("qlt", "Thời hạn nộp hồ sơ quyết toán thuế năm?", "Chậm nhất là ngày cuối cùng của tháng thứ 03 kể từ ngày kết thúc kỳ quyết toán thuế.", "Điểm a khoản 5 Điều 10 NĐ 252/2026/NĐ-CP")
C("qlt", "Thời hạn cá nhân trực tiếp quyết toán TNCN từ tiền lương, tiền công?", "Chậm nhất là ngày cuối cùng của tháng thứ 04 kể từ ngày kết thúc năm dương lịch.", "Điểm c khoản 5 Điều 10 NĐ 252/2026/NĐ-CP")
C("qlt", "Thời hạn nộp hồ sơ khai thuế khi chấm dứt hoạt động, giải thể?", "Chậm nhất là ngày thứ 45 kể từ ngày có quyết định về việc chấm dứt hoạt động, giải thể.", "Điểm b khoản 5 Điều 10 NĐ 252/2026/NĐ-CP")
C("qlt", "Hạn nộp hồ sơ trùng ngày nghỉ thì sao?", "Ngày hết hạn là ngày làm việc tiếp theo ngày nghỉ đó.", "Khoản 7 Điều 3 NĐ 252/2026/NĐ-CP")

Q("qlt", "Luật Quản lý thuế số 108/2025/QH15 có hiệu lực thi hành chung từ ngày nào?",
  ["01/01/2026", "01/07/2026", "01/01/2027", "01/07/2025"], "B",
  "Luật 108/2025/QH15 hiệu lực từ 01/07/2026. Riêng quy định về TMĐT và hóa đơn của hộ kinh doanh áp dụng sớm từ 01/01/2026, đây là bẫy hay gặp.", "Luật 108/2025/QH15")
Q("qlt", "Cơ quan thuế được công khai thông tin NNT nợ tiền thuế khi khoản nợ đã quá hạn bao lâu?",
  ["Quá 30 ngày", "Quá 60 ngày", "Quá 90 ngày", "Quá 120 ngày"], "C", "Mốc công khai là nợ quá 90 ngày kể từ ngày hết hạn nộp.", "Điều 4 NĐ 252/2026/NĐ-CP")
Q("qlt", "Khi công khai thông tin người đại diện của NNT không hoạt động tại địa chỉ đăng ký, số định danh cá nhân được thể hiện thế nào?",
  ["Hiển thị đầy đủ", "Che toàn bộ", "Hiển thị 4 ký tự đầu", "Hiển thị 4 ký tự cuối, che các ký tự còn lại"], "D",
  "NĐ 252 yêu cầu chỉ hiển thị họ tên và 04 ký tự cuối của số định danh để bảo vệ dữ liệu cá nhân.", "Điều 4 NĐ 252/2026/NĐ-CP")
Q("qlt", "Điều kiện về lịch sử tuân thủ để NNT được áp dụng chế độ ưu tiên trong quản lý thuế là:",
  ["Tuân thủ tốt, rủi ro thấp ít nhất 01 năm", "Tuân thủ tốt, rủi ro thấp tối thiểu 02 năm liên tục liền kề", "Không bị xử phạt trong 05 năm", "Tuân thủ trung bình trở lên trong 03 năm"], "B",
  "Điều kiện là 02 năm liên tục liền kề trước năm đề nghị, kèm kết nối dữ liệu điện tử và có kiểm soát nội bộ.", "Điều 48 NĐ 252/2026/NĐ-CP")
Q("qlt", "Theo quy định mới, đại lý thuế được cung cấp dịch vụ kế toán cho đối tượng nào?",
  ["Mọi doanh nghiệp", "Doanh nghiệp nhỏ và vừa", "Doanh nghiệp siêu nhỏ, hộ và cá nhân kinh doanh, khi có ít nhất 01 người có chứng chỉ kế toán viên", "Chỉ hộ kinh doanh"], "C",
  "Luật 108/2025 bổ sung Điều 70a Luật Kế toán: chỉ DN siêu nhỏ, hộ, cá nhân kinh doanh và cần 01 người có chứng chỉ kế toán viên.", "Điều 51 Luật 108/2025/QH15")
Q("qlt", "Doanh nghiệp kinh doanh dịch vụ làm thủ tục về thuế phải có tối thiểu bao nhiêu người có chứng chỉ hành nghề làm việc toàn thời gian?",
  ["01 người", "02 người", "03 người", "05 người"], "B", "Tối thiểu 02 người có chứng chỉ, làm việc toàn thời gian.", "Luật QLT; NĐ 252/2026/NĐ-CP")
Q("qlt", "Người nộp thuế phát hiện sai sót trên hồ sơ khai thuế được khai bổ sung trong thời hạn:",
  ["02 năm", "03 năm", "05 năm", "10 năm"], "C",
  "Thời hạn khai bổ sung là 05 năm kể từ ngày hết hạn nộp hồ sơ của kỳ có sai sót, trước khi có quyết định thanh tra, kiểm tra tại trụ sở.", R_QLT)
Q("qlt", "Đối với loại thuế khai theo tháng, thời hạn nộp hồ sơ khai thuế là:",
  ["Chậm nhất là ngày thứ 10 của tháng tiếp theo tháng phát sinh nghĩa vụ thuế", "Chậm nhất là ngày thứ 20 của tháng tiếp theo tháng phát sinh nghĩa vụ thuế", "Chậm nhất là ngày thứ 30 của tháng tiếp theo", "Chậm nhất là ngày cuối cùng của tháng tiếp theo"], "B", "Khoản 2 Điều 10 NĐ 252/2026: chậm nhất là ngày thứ 20 của tháng tiếp theo tháng phát sinh nghĩa vụ thuế.", "Khoản 2 Điều 10 NĐ 252/2026/NĐ-CP")
Q("qlt", "Hồ sơ quyết toán thuế TNDN năm phải nộp chậm nhất vào:",
  ["Ngày 31/01 năm sau", "Ngày cuối cùng của tháng thứ 03 kể từ ngày kết thúc kỳ quyết toán thuế", "Ngày cuối cùng của tháng thứ 04", "Ngày 30/6 năm sau"], "B",
  "Điểm a khoản 5 Điều 10 NĐ 252/2026: ngày cuối cùng của tháng thứ 03 kể từ ngày kết thúc kỳ quyết toán thuế. Cá nhân tự quyết toán TNCN là tháng thứ 04.", "Điểm a khoản 5 Điều 10 NĐ 252/2026/NĐ-CP")
Q("qlt", "Đối với loại thuế khai theo quý, thời hạn nộp hồ sơ khai thuế là:",
  ["Chậm nhất là ngày thứ 20 của tháng đầu của quý tiếp theo", "Chậm nhất là ngày cuối cùng của tháng đầu của quý tiếp theo quý phát sinh nghĩa vụ thuế", "Chậm nhất là ngày cuối cùng của quý tiếp theo", "Chậm nhất là ngày thứ 30 kể từ ngày kết thúc quý"], "B", "Khoản 3 Điều 10 NĐ 252/2026/NĐ-CP.", "Khoản 3 Điều 10 NĐ 252/2026/NĐ-CP")
Q("qlt", "Đối với loại thuế khai theo từng lần phát sinh, thời hạn nộp hồ sơ khai thuế chậm nhất là:",
  ["Ngày thứ 05 kể từ ngày phát sinh", "Ngày thứ 10 kể từ ngày tiếp theo ngày phát sinh nghĩa vụ thuế", "Ngày thứ 20 của tháng tiếp theo", "Ngày thứ 30 kể từ ngày phát sinh"], "B", "Khoản 1 Điều 10 NĐ 252/2026/NĐ-CP.", "Khoản 1 Điều 10 NĐ 252/2026/NĐ-CP")
Q("qlt", "Doanh nghiệp có quyết định giải thể. Thời hạn nộp hồ sơ khai thuế, hồ sơ quyết toán thuế là:",
  ["Chậm nhất ngày thứ 30 kể từ ngày có quyết định", "Chậm nhất ngày thứ 45 kể từ ngày có quyết định về việc chấm dứt hoạt động, giải thể", "Chậm nhất ngày thứ 90", "Cuối năm dương lịch"], "B", "Điểm b khoản 5 Điều 10 NĐ 252/2026: ngày thứ 45.", "Điểm b khoản 5 Điều 10 NĐ 252/2026/NĐ-CP")
Q("qlt", "Cá nhân có thu nhập từ tiền lương, tiền công trực tiếp quyết toán thuế TNCN với cơ quan thuế, thời hạn nộp hồ sơ là:",
  ["Ngày cuối cùng của tháng thứ 03 kể từ ngày kết thúc năm dương lịch", "Ngày cuối cùng của tháng thứ 04 kể từ ngày kết thúc năm dương lịch", "Ngày 30/6 năm sau", "Ngày 31/12 năm sau"], "B", "Điểm c khoản 5 Điều 10 NĐ 252/2026/NĐ-CP.", "Điểm c khoản 5 Điều 10 NĐ 252/2026/NĐ-CP")
Q("qlt", "Mức tính tiền chậm nộp theo Luật Quản lý thuế 108/2025/QH15 là:",
  ["0,02%/ngày", "0,03%/ngày tính trên số tiền thuế chậm nộp", "0,05%/ngày", "0,07%/ngày"], "B", "Khoản 2 Điều 16 Luật QLT 108/2025/QH15.", "Điều 16 Luật QLT 108/2025/QH15")
Q("qlt", "Hạn nộp tờ khai thuế quý trùng ngày Chủ nhật thì:",
  ["Phải nộp trước đó một ngày", "Ngày hết hạn là ngày làm việc tiếp theo", "Bị tính chậm nộp từ ngày Chủ nhật", "Được gia hạn 10 ngày"], "B", "Khoản 7 Điều 3 NĐ 252/2026: ngày cuối cùng của thời hạn trùng ngày nghỉ thì tính là ngày làm việc tiếp theo.", "Khoản 7 Điều 3 NĐ 252/2026/NĐ-CP")
Q("qlt", "Tổng số thuế TNDN tạm nộp của 4 quý không được thấp hơn bao nhiêu % số thuế phải nộp theo quyết toán năm để không bị tính tiền chậm nộp phần chênh lệch?",
  ["70%", "75%", "80%", "90%"], "C", "Tổng 4 quý tạm nộp không thấp hơn 80% số thuế quyết toán.", "Điều 24 NĐ 252/2026/NĐ-CP")
X("qlt", "Tính tiền chậm nộp",
  "Công ty H phải nộp thuế GTGT tháng 3/2026 là 100.000.000 đồng, hạn nộp ngày 20/4/2026 (thứ Hai). Công ty nộp tiền vào ngày 30/4/2026.\nYêu cầu: xác định số ngày chậm nộp và tiền chậm nộp.",
  [("Số ngày chậm nộp", 9, None), ("Tiền chậm nộp", 270_000, None)],
  "• Số ngày chậm nộp tính từ ngày tiếp theo ngày hết hạn (21/4) đến ngày liền kề trước ngày nộp (29/4): 9 ngày.\n• Tiền chậm nộp = 100.000.000 × 0,03% × 9 = 270.000 đồng.", "Điều 16 Luật QLT 108/2025/QH15; khoản 2 Điều 10 NĐ 252/2026/NĐ-CP", review=True)
Q("qlt", "Đối với cá nhân, hộ kinh doanh, mã số thuế được sử dụng là:",
  ["Mã số do cơ quan thuế cấp 10 chữ số", "Mã số 13 chữ số", "Số định danh cá nhân", "Số hộ chiếu"], "C", "Cá nhân, hộ gia đình, hộ và cá nhân kinh doanh dùng số định danh cá nhân làm mã số thuế.", "TT 90/2026/TT-BTC")
Q("qlt", "Ưu tiên nào sau đây thuộc chế độ ưu tiên dành cho NNT tuân thủ tốt?",
  ["Miễn toàn bộ tiền chậm nộp", "Hoàn thuế trước, kiểm tra sau", "Được gia hạn nộp thuế 12 tháng", "Không phải nộp báo cáo tài chính"], "B",
  "Các ưu tiên gồm thủ tục tự động, hoàn thuế trước kiểm tra sau, kiểm tra từ xa thay cho kiểm tra tại trụ sở.", "Điều 34 Luật 108/2025")

# --- Hóa đơn ---
N("hoadon", "Thời điểm lập hóa đơn",
  "• Bán hàng hóa: thời điểm chuyển giao quyền sở hữu, quyền sử dụng, không phân biệt đã thu tiền hay chưa.\n• Xuất khẩu: chậm nhất ngày làm việc tiếp theo kể từ ngày thông quan.\n• Dịch vụ: khi hoàn thành cung cấp dịch vụ; nếu thu tiền trước hoặc trong khi cung cấp thì lập khi thu tiền (trừ tiền đặt cọc).\n• Xây dựng, lắp đặt: khi nghiệm thu, bàn giao công trình, hạng mục, khối lượng hoàn thành.\n• Bán lẻ xăng dầu: khi kết thúc từng lần bán.\n• Dịch vụ cần đối soát (viễn thông, ngân hàng…): khi hoàn thành đối soát, chậm nhất ngày 07 tháng sau.", R_HD)
N("hoadon", "Ký hiệu hóa đơn",
  "Mẫu số (1 ký tự): 1 GTGT; 2 bán hàng; 3 bán tài sản công; 4 bán hàng dự trữ quốc gia; 5 tem, vé, thẻ; 6 phiếu xuất kho kiêm vận chuyển nội bộ, gửi bán đại lý; 7 hóa đơn thương mại điện tử.\nKý hiệu (6 ký tự): ký tự 1 C (có mã) / K (không mã); ký tự 2-3 năm lập (26); ký tự 4 loại: T đăng ký sử dụng, D tài sản công/đặc thù, L cấp từng lần, M máy tính tiền, N phiếu XK nội bộ, B phiếu XK gửi đại lý, X TMĐT; ký tự 5-6 do người bán tự đặt.", R_HD)
N("hoadon", "Xử lý hóa đơn có sai sót",
  "• Sai tên, địa chỉ người mua nhưng đúng MST và đúng số tiền: thông báo người mua, gửi Mẫu 04/SS-HĐĐT, không phải lập lại hóa đơn.\n• Sai MST, số lượng, đơn giá, thuế suất, tiền thuế…: lập hóa đơn điều chỉnh (ghi dương hoặc âm) hoặc hóa đơn thay thế, ghi rõ điều chỉnh/thay thế cho hóa đơn số… ngày….\n• Trả lại hàng: người bán lập hóa đơn điều chỉnh (hoặc người mua lập hóa đơn trả lại nếu có thỏa thuận).", R_HD)
N("hoadon", "Trường hợp không phải lập hóa đơn",
  "• Góp vốn bằng tài sản; điều chuyển tài sản nội bộ, khi chia, tách, sáp nhập, chuyển đổi loại hình.\n• Hàng hóa, dịch vụ tiêu dùng nội bộ để tiếp tục sản xuất kinh doanh.\n• Khoản thu không gắn với bán hàng: bồi thường, tiền thưởng, thu hộ, chi hộ.\n• Máy móc cho mượn không thu tiền.", "Điều 7 NĐ 254/2026/NĐ-CP")

C("hoadon", "Thời điểm lập hóa đơn khi cung cấp dịch vụ có thu tiền trước?", "Thời điểm thu tiền (không tính tiền đặt cọc bảo đảm thực hiện hợp đồng).", R_HD)
C("hoadon", "Thời điểm lập hóa đơn hoạt động xây dựng, lắp đặt?", "Thời điểm nghiệm thu, bàn giao công trình, hạng mục, khối lượng hoàn thành, không phân biệt đã thu tiền hay chưa.", R_HD)
C("hoadon", "Hóa đơn xuất khẩu lập chậm nhất khi nào?", "Chậm nhất ngày làm việc tiếp theo kể từ ngày thông quan.", R_HD)
C("hoadon", "Ký tự đầu C và K trong ký hiệu hóa đơn nghĩa là gì?", "C: hóa đơn có mã của cơ quan thuế. K: hóa đơn không có mã.", R_HD)
C("hoadon", "Ký tự thứ 4 là M trong ký hiệu hóa đơn?", "Hóa đơn điện tử khởi tạo từ máy tính tiền.", R_HD)
C("hoadon", "Mẫu số hóa đơn 1 và 2?", "1: hóa đơn GTGT (phương pháp khấu trừ). 2: hóa đơn bán hàng (phương pháp trực tiếp, khu phi thuế quan).", R_HD)
C("hoadon", "Hóa đơn sai tên, địa chỉ người mua nhưng đúng MST, đúng tiền xử lý thế nào?", "Thông báo người mua, gửi Mẫu 04/SS-HĐĐT cho cơ quan thuế; không phải lập lại hóa đơn.", R_HD)
C("hoadon", "Dịch vụ viễn thông, ngân hàng cần đối soát lập hóa đơn khi nào?", "Khi hoàn thành đối soát dữ liệu, chậm nhất ngày 07 của tháng sau tháng phát sinh.", R_HD)

Q("hoadon", "Doanh nghiệp cung cấp dịch vụ tư vấn, khách hàng trả trước 50% giá trị hợp đồng ngày 05/03, dịch vụ hoàn thành ngày 20/04. Thời điểm lập hóa đơn cho khoản tiền 50% là:",
  ["Ngày 05/03", "Ngày 20/04", "Ngày 31/03", "Không phải lập hóa đơn cho khoản trả trước"], "A",
  "Với dịch vụ, nếu thu tiền trước hoặc trong khi cung cấp thì lập hóa đơn tại thời điểm thu tiền (trừ tiền đặt cọc).", R_HD)
Q("hoadon", "Thời điểm lập hóa đơn đối với hoạt động xây dựng, lắp đặt là:",
  ["Khi ký hợp đồng", "Khi nhận tiền tạm ứng", "Khi nghiệm thu, bàn giao công trình, hạng mục, khối lượng hoàn thành", "Cuối mỗi quý"], "C", "Xây dựng, lắp đặt lập hóa đơn khi nghiệm thu, bàn giao, không phân biệt đã thu tiền hay chưa.", R_HD)
Q("hoadon", "Ký hiệu hóa đơn C26TAB cho biết:",
  ["Hóa đơn không có mã, lập năm 2026", "Hóa đơn có mã của cơ quan thuế, lập năm 2026, do doanh nghiệp đăng ký sử dụng", "Hóa đơn từ máy tính tiền năm 2026", "Hóa đơn cấp theo từng lần phát sinh"], "B",
  "C = có mã; 26 = năm 2026; T = loại do DN, tổ chức, hộ đăng ký sử dụng; AB do người bán tự đặt.", R_HD)
Q("hoadon", "Hóa đơn đã lập sai tên người mua nhưng đúng mã số thuế và đúng các chỉ tiêu tiền. Người bán xử lý thế nào?",
  ["Lập hóa đơn thay thế", "Lập hóa đơn điều chỉnh giảm", "Thông báo người mua và gửi Mẫu 04/SS-HĐĐT, không phải lập lại hóa đơn", "Hủy hóa đơn và lập hóa đơn mới"], "C",
  "Sai sót không ảnh hưởng số tiền và MST thì chỉ thông báo, không phải lập lại hóa đơn.", R_HD)
Q("hoadon", "Hóa đơn sai đơn giá, người bán có thể xử lý bằng cách nào?",
  ["Chỉ gửi Mẫu 04/SS-HĐĐT", "Lập hóa đơn điều chỉnh hoặc hóa đơn thay thế", "Không cần xử lý nếu người mua đồng ý", "Lập phiếu thu bổ sung"], "B", "Sai số tiền, đơn giá, thuế suất phải lập hóa đơn điều chỉnh hoặc thay thế.", R_HD)
Q("hoadon", "Trường hợp nào sau đây KHÔNG phải lập hóa đơn?",
  ["Bán thanh lý tài sản cố định", "Góp vốn bằng tài sản vào công ty khác", "Xuất hàng biếu tặng khách hàng", "Bán phế liệu"], "B", "Góp vốn bằng tài sản thuộc trường hợp không phải lập hóa đơn. Biếu tặng vẫn phải lập hóa đơn.", "Điều 7 NĐ 254/2026/NĐ-CP")
Q("hoadon", "Thời điểm lập hóa đơn đối với hàng hóa xuất khẩu là:",
  ["Ngày ký hợp đồng", "Chậm nhất ngày làm việc tiếp theo kể từ ngày thông quan", "Ngày nhận tiền", "Ngày hàng đến cảng nước ngoài"], "B", "Hóa đơn xuất khẩu lập chậm nhất ngày làm việc tiếp theo kể từ ngày thông quan.", R_HD)
Q("hoadon", "Mẫu số hóa đơn 6 dùng cho chứng từ nào?",
  ["Hóa đơn bán tài sản công", "Tem, vé, thẻ", "Phiếu xuất kho kiêm vận chuyển nội bộ, phiếu xuất kho gửi bán đại lý", "Hóa đơn thương mại điện tử"], "C", "Mẫu số 6: phiếu XK kiêm vận chuyển nội bộ và phiếu XK hàng gửi bán đại lý điện tử.", R_HD)

# --- GTGT ---
N("gtgt", "Thuế suất GTGT",
  "• 0%: hàng hóa, dịch vụ xuất khẩu; vận tải quốc tế. Không áp dụng 0% cho: chuyển giao công nghệ, quyền SHTT ra nước ngoài; cấp tín dụng; chuyển nhượng vốn; thuốc lá, rượu, bia NK rồi XK; xăng dầu NK rồi bán vào khu phi thuế quan; ô tô bán vào khu phi thuế quan…\n• Điều kiện 0%: hợp đồng; chứng từ thanh toán không dùng tiền mặt; tờ khai hải quan (hàng hóa).\n• 5%: nước sạch, phân bón, thiết bị y tế, thuốc chữa bệnh, sách, đồ chơi trẻ em, nhà ở xã hội…\n• 10%: còn lại. Không xác định được thì tính theo mức cao nhất.\n• Giảm 2% (10% còn 8%) theo nghị quyết của Quốc hội trong thời hạn áp dụng.",
  R_GTGT)
N("gtgt", "Điều kiện khấu trừ thuế GTGT đầu vào",
  "• Có hóa đơn GTGT hợp pháp hoặc chứng từ nộp thuế khâu nhập khẩu / nộp thay nhà thầu nước ngoài.\n• Có chứng từ thanh toán không dùng tiền mặt với hàng hóa, dịch vụ mua từng lần từ 5 triệu đồng trở lên (giá đã có thuế).\n• Mua trả chậm từ 5 triệu: chưa đến hạn vẫn khấu trừ; đến hạn không có chứng từ thì kê khai điều chỉnh giảm.\n• Ô tô chở người từ 9 chỗ trở xuống (không kinh doanh vận tải, du lịch, khách sạn): chỉ khấu trừ thuế tương ứng phần giá trị đến 1,6 tỷ đồng.\n• Dùng chung cho chịu thuế và không chịu thuế: khấu trừ theo tỷ lệ doanh thu chịu thuế / tổng doanh thu nếu không hạch toán riêng.",
  R_GTGT)
N("gtgt", "Phương pháp tính thuế",
  "• Khấu trừ: thuế phải nộp = thuế đầu ra − thuế đầu vào được khấu trừ. Áp dụng với cơ sở có doanh thu năm từ 1 tỷ đồng trở lên hoặc đăng ký tự nguyện.\n• Trực tiếp trên GTGT: mua bán, chế tác vàng, bạc, đá quý.\n• Trực tiếp theo tỷ lệ % trên doanh thu: phân phối, cung cấp hàng hóa 1%; dịch vụ, xây dựng không bao thầu NVL 5%; sản xuất, vận tải, dịch vụ gắn hàng hóa, xây dựng có bao thầu NVL 3%; hoạt động khác 2%.",
  R_GTGT)
N("gtgt", "Hoàn thuế GTGT",
  "• Xuất khẩu: thuế đầu vào chưa khấu trừ hết từ 300 triệu đồng trở lên; số hoàn không vượt 10% doanh thu xuất khẩu của kỳ, phần vượt chuyển kỳ sau.\n• Dự án đầu tư: sau khi bù trừ với thuế phải nộp của hoạt động SXKD, còn từ 300 triệu trở lên.\n• Chỉ sản xuất hàng hóa, dịch vụ chịu thuế 5%: còn từ 300 triệu sau 12 tháng hoặc 4 quý liên tục.",
  R_GTGT)
N("gtgt", "Giá tính thuế các trường hợp đặc biệt",
  "• Hàng khuyến mại theo pháp luật thương mại: giá tính thuế bằng 0.\n• Biếu, tặng, trao đổi, tiêu dùng nội bộ: giá của hàng cùng loại tại thời điểm phát sinh. Tiêu dùng nội bộ để tiếp tục sản xuất kinh doanh thì không phải tính thuế.\n• Bất động sản: giá bán chưa thuế trừ giá đất được trừ.\n• Gia công: giá gia công gồm tiền công, nhiên liệu, vật liệu phụ.\n• Xây dựng: giá trị công trình, hạng mục bàn giao chưa thuế.\n• Nhập khẩu: giá tính thuế NK + thuế NK + thuế TTĐB + thuế BVMT (nếu có).",
  R_GTGT)

C("gtgt", "Ngưỡng thanh toán không dùng tiền mặt để được khấu trừ thuế GTGT đầu vào?", "Hàng hóa, dịch vụ mua từng lần từ 5 triệu đồng trở lên (giá đã có thuế GTGT).", R_GTGT)
C("gtgt", "Ô tô chở người từ 9 chỗ trở xuống được khấu trừ thuế GTGT đầu vào tối đa phần giá trị bao nhiêu?", "Phần tương ứng giá trị đến 1,6 tỷ đồng (trừ xe dùng kinh doanh vận tải, du lịch, khách sạn).", R_GTGT)
C("gtgt", "Ngưỡng doanh thu bắt buộc áp dụng phương pháp khấu trừ thuế GTGT?", "Doanh thu năm từ 1 tỷ đồng trở lên (hoặc đăng ký tự nguyện).", R_GTGT)
C("gtgt", "Tỷ lệ % tính thuế GTGT trực tiếp trên doanh thu?", "Phân phối, cung cấp hàng hóa 1%; dịch vụ, xây dựng không bao thầu NVL 5%; sản xuất, vận tải, xây dựng có bao thầu NVL 3%; khác 2%.", R_GTGT)
C("gtgt", "Điều kiện và trần hoàn thuế GTGT hàng xuất khẩu?", "Thuế đầu vào chưa khấu trừ hết từ 300 triệu đồng; số hoàn không vượt 10% doanh thu xuất khẩu của kỳ.", R_GTGT)
C("gtgt", "Giá tính thuế GTGT của hàng khuyến mại theo pháp luật thương mại?", "Bằng 0.", R_GTGT)
C("gtgt", "Ba điều kiện áp dụng thuế suất 0% cho hàng hóa xuất khẩu?", "Hợp đồng; chứng từ thanh toán không dùng tiền mặt; tờ khai hải quan.", R_GTGT)
C("gtgt", "Thời điểm xác định thuế GTGT với hàng hóa?", "Thời điểm chuyển giao quyền sở hữu hoặc quyền sử dụng (hoặc thời điểm lập hóa đơn), không phân biệt đã thu tiền hay chưa.", R_GTGT)

Q("gtgt", "Doanh nghiệp mua hàng hóa trị giá 4,8 triệu đồng chưa thuế, thuế GTGT 10%, thanh toán bằng tiền mặt. Thuế GTGT đầu vào:",
  ["Không được khấu trừ vì thanh toán tiền mặt", "Được khấu trừ vì giá trị thanh toán dưới 5 triệu đồng", "Được khấu trừ 50%", "Không được khấu trừ vì giá trị thanh toán từ 5 triệu đồng trở lên"], "D",
  "Giá thanh toán đã có thuế là 4,8 + 0,48 = 5,28 triệu, từ 5 triệu trở lên nên phải thanh toán không dùng tiền mặt mới được khấu trừ. Bẫy: so ngưỡng với giá đã có thuế.", R_GTGT)
Q("gtgt", "Hàng hóa nào sau đây áp dụng thuế suất GTGT 5%?",
  ["Nước sạch phục vụ sản xuất và sinh hoạt", "Dịch vụ tư vấn pháp luật", "Xe máy", "Dịch vụ cho thuê văn phòng"], "A", "Nước sạch thuộc nhóm 5%. Các trường hợp còn lại 10% (hoặc 8% nếu đang được giảm).", R_GTGT)
Q("gtgt", "Doanh nghiệp mua ô tô 7 chỗ dùng cho quản lý, giá chưa thuế 2 tỷ đồng, thuế GTGT 200 triệu. Số thuế GTGT đầu vào được khấu trừ là:",
  ["200 triệu", "160 triệu", "100 triệu", "0 đồng"], "B", "Chỉ khấu trừ phần tương ứng giá trị 1,6 tỷ: 1,6 tỷ × 10% = 160 triệu.", R_GTGT)
Q("gtgt", "Điều kiện hoàn thuế GTGT đối với hàng hóa xuất khẩu là số thuế đầu vào chưa được khấu trừ hết từ:",
  ["100 triệu đồng", "200 triệu đồng", "300 triệu đồng", "500 triệu đồng"], "C", "Ngưỡng 300 triệu đồng; số hoàn không vượt 10% doanh thu xuất khẩu.", R_GTGT)
Q("gtgt", "Giá tính thuế GTGT đối với hàng hóa dùng để khuyến mại theo quy định pháp luật thương mại là:",
  ["Giá vốn", "Giá bán của hàng cùng loại", "Bằng 0", "50% giá bán"], "C", "Hàng khuyến mại đúng pháp luật thương mại có giá tính thuế bằng 0. Biếu tặng thì tính theo giá hàng cùng loại.", R_GTGT)
Q("gtgt", "Tỷ lệ % tính thuế GTGT theo phương pháp trực tiếp đối với dịch vụ, xây dựng không bao thầu nguyên vật liệu là:",
  ["1%", "2%", "3%", "5%"], "D", "Dịch vụ và xây dựng không bao thầu NVL: 5%.", R_GTGT)
Q("gtgt", "Doanh nghiệp có hàng hóa, dịch vụ dùng chung cho hoạt động chịu thuế và không chịu thuế GTGT nhưng không hạch toán riêng được thì thuế đầu vào được khấu trừ:",
  ["Toàn bộ", "Không được khấu trừ", "Theo tỷ lệ doanh thu chịu thuế trên tổng doanh thu", "50%"], "C", "Phân bổ theo tỷ lệ doanh thu chịu thuế / tổng doanh thu.", R_GTGT)
Q("gtgt", "Trường hợp nào KHÔNG được áp dụng thuế suất 0%?",
  ["Hàng hóa xuất khẩu ra nước ngoài", "Vận tải quốc tế", "Chuyển giao công nghệ ra nước ngoài", "Dịch vụ cung cấp cho tổ chức nước ngoài tiêu dùng ngoài Việt Nam"], "C", "Chuyển giao công nghệ, quyền sở hữu trí tuệ ra nước ngoài không áp dụng 0%.", R_GTGT)
Q("gtgt", "Doanh nghiệp xuất hàng hóa để tiếp tục quá trình sản xuất trong nội bộ doanh nghiệp thì:",
  ["Phải tính thuế GTGT theo giá bán", "Không phải tính thuế GTGT", "Tính thuế GTGT theo giá vốn", "Tính thuế 5%"], "B", "Tiêu dùng nội bộ phục vụ tiếp tục SXKD không phải tính thuế GTGT.", R_GTGT)
Q("gtgt", "Thời điểm xác định thuế GTGT đối với hoạt động xây dựng, lắp đặt là:",
  ["Thời điểm nhận tạm ứng", "Thời điểm nghiệm thu, bàn giao công trình, hạng mục, khối lượng hoàn thành", "Thời điểm ký hợp đồng", "Thời điểm quyết toán công trình"], "B", "Xây dựng, lắp đặt: thời điểm nghiệm thu, bàn giao.", R_GTGT)
Q("gtgt", "Cơ sở kinh doanh chỉ sản xuất hàng hóa chịu thuế suất 5% được hoàn thuế khi số thuế đầu vào chưa khấu trừ hết từ 300 triệu đồng trở lên sau:",
  ["03 tháng liên tục", "06 tháng liên tục", "12 tháng hoặc 04 quý liên tục", "24 tháng"], "C", "Trường hợp chỉ có hàng 5%: sau 12 tháng hoặc 04 quý liên tục.", R_GTGT)
Q("gtgt", "Mua hàng trả chậm trị giá 50 triệu, đến hạn thanh toán theo hợp đồng doanh nghiệp trả bằng tiền mặt. Doanh nghiệp phải:",
  ["Không phải làm gì", "Kê khai điều chỉnh giảm số thuế đầu vào đã khấu trừ", "Nộp phạt 20%", "Hủy hóa đơn"], "B", "Đến hạn thanh toán mà không có chứng từ thanh toán không dùng tiền mặt thì phải kê khai điều chỉnh giảm thuế đầu vào.", R_GTGT)

X("gtgt", "Tính thuế GTGT phải nộp trong tháng",
  "Công ty A nộp thuế GTGT theo phương pháp khấu trừ. Tháng 3/2026 có số liệu:\n1. Bán hàng trong nước giá chưa thuế 2.000 triệu, thuế suất 10%.\n2. Xuất khẩu hàng hóa 500 triệu, đủ điều kiện thuế suất 0%.\n3. Mua hàng hóa dùng cho cả hai hoạt động trên, giá chưa thuế 1.200 triệu, thuế GTGT 120 triệu, thanh toán chuyển khoản.\n4. Mua văn phòng phẩm giá chưa thuế 8 triệu, thuế GTGT 0,8 triệu, trả bằng tiền mặt.\nYêu cầu: tính thuế GTGT đầu ra, thuế đầu vào được khấu trừ và thuế phải nộp.",
  [("Thuế GTGT đầu ra", 200_000_000, None), ("Thuế GTGT đầu vào được khấu trừ", 120_000_000, None), ("Thuế GTGT phải nộp", 80_000_000, None)],
  "• Đầu ra: 2.000 × 10% = 200 triệu; hàng xuất khẩu 0% không phát sinh thuế đầu ra.\n• Đầu vào: hàng hóa 120 triệu được khấu trừ toàn bộ (hàng xuất khẩu 0% vẫn là hàng chịu thuế nên không phải phân bổ). Văn phòng phẩm 8,8 triệu từ 5 triệu trả tiền mặt nên 0,8 triệu không được khấu trừ.\n• Phải nộp: 200 − 120 = 80 triệu.", R_GTGT)
X("gtgt", "Phân bổ thuế đầu vào dùng chung",
  "Công ty B kinh doanh cả hàng chịu thuế 10% và hàng không chịu thuế GTGT. Trong kỳ:\n• Doanh thu hàng chịu thuế (chưa thuế): 3.000 triệu.\n• Doanh thu hàng không chịu thuế: 1.000 triệu.\n• Thuế GTGT đầu vào dùng chung, không hạch toán riêng được: 200 triệu (đủ điều kiện khấu trừ).\nYêu cầu: tính thuế đầu vào được khấu trừ, thuế đầu ra và thuế phải nộp.",
  [("Thuế đầu vào được khấu trừ", 150_000_000, None), ("Thuế GTGT đầu ra", 300_000_000, None), ("Thuế GTGT phải nộp", 150_000_000, None)],
  "• Tỷ lệ phân bổ = 3.000 / (3.000 + 1.000) = 75%.\n• Đầu vào được khấu trừ = 200 × 75% = 150 triệu.\n• Đầu ra = 3.000 × 10% = 300 triệu.\n• Phải nộp = 300 − 150 = 150 triệu. Phần 50 triệu không được khấu trừ tính vào chi phí.", R_GTGT)
X("gtgt", "Hoàn thuế GTGT hàng xuất khẩu",
  "Công ty C chuyên sản xuất hàng xuất khẩu. Quý 2/2026: doanh thu xuất khẩu 2.000 triệu; thuế GTGT đầu vào chưa được khấu trừ hết của hàng xuất khẩu là 350 triệu (sau khi đã bù trừ với thuế phải nộp nội địa).\nYêu cầu: xác định số thuế được hoàn và số chuyển kỳ sau.",
  [("Số thuế GTGT được hoàn", 200_000_000, None), ("Số thuế chuyển khấu trừ kỳ sau", 150_000_000, None)],
  "• 350 triệu ≥ 300 triệu nên đủ điều kiện hoàn.\n• Trần hoàn = 10% × 2.000 = 200 triệu.\n• Được hoàn 200 triệu; 150 triệu còn lại chuyển kỳ sau.", R_GTGT)

# --- TNDN ---
N("tndn", "Thuế suất thuế TNDN",
  "• Phổ thông 20%.\n• Doanh nghiệp có tổng doanh thu năm không quá 3 tỷ đồng: 15%.\n• Tổng doanh thu năm trên 3 tỷ đến không quá 50 tỷ đồng: 17%.\n• Dầu khí, tài nguyên quý hiếm: 25% – 50%.\n• Chuyển nhượng vốn, chuyển nhượng BĐS: tính vào thu nhập khác, thuế suất 20%.",
  R_TNDN)
N("tndn", "Công thức tính thuế TNDN",
  "Thu nhập chịu thuế = Doanh thu − Chi phí được trừ + Thu nhập khác.\nThu nhập tính thuế = Thu nhập chịu thuế − Thu nhập miễn thuế − Lỗ được kết chuyển.\nThuế TNDN = (Thu nhập tính thuế − Trích quỹ KH&CN) × Thuế suất.\n• Lỗ chuyển liên tục, không quá 05 năm kể từ năm sau năm phát sinh lỗ.\n• Quỹ KH&CN trích tối đa 20% thu nhập tính thuế; sau 5 năm không dùng hoặc dùng không hết 70% thì bị thu hồi thuế và tính lãi.",
  R_TNDN)
N("tndn", "Điều kiện chi phí được trừ",
  "1. Thực tế phát sinh, liên quan đến hoạt động sản xuất kinh doanh.\n2. Có hóa đơn, chứng từ hợp pháp.\n3. Hóa đơn từng lần từ 5 triệu đồng trở lên phải có chứng từ thanh toán không dùng tiền mặt.\nChi R&D được tính vào chi phí được trừ tối đa 200% chi phí thực tế.",
  R_TNDN)
N("tndn", "Khoản chi không được trừ hay ra thi",
  "• Khấu hao phần nguyên giá vượt 1,6 tỷ đồng/xe ô tô chở người từ 9 chỗ trở xuống (trừ kinh doanh vận tải, du lịch, khách sạn).\n• Tiền lương không thực chi, không ghi trong HĐLĐ, quy chế; trích quỹ dự phòng tiền lương vượt 17% quỹ lương thực hiện.\n• Lãi vay tương ứng phần vốn điều lệ còn thiếu theo tiến độ góp; lãi vay của đối tượng không phải tổ chức tín dụng vượt mức Bộ luật Dân sự.\n• Chi phúc lợi trực tiếp cho người lao động vượt 01 tháng lương bình quân thực hiện trong năm.\n• Bảo hiểm hưu trí tự nguyện, nhân thọ cho người lao động vượt 5 triệu đồng/tháng/người.\n• Tiền phạt vi phạm hành chính; tài trợ không đúng đối tượng.",
  R_TNDN)
N("tndn", "Thu nhập miễn thuế tiêu biểu",
  "• Trồng trọt, chăn nuôi, chế biến nông, thủy sản ở địa bàn đặc biệt khó khăn.\n• Thực hiện hợp đồng nghiên cứu khoa học, đổi mới sáng tạo, chuyển đổi số (tối đa 3 năm).\n• Thu nhập được chia từ góp vốn trong nước sau khi bên nhận góp vốn đã nộp thuế TNDN.\n• Doanh nghiệp sử dụng lao động là người khuyết tật, sau cai nghiện… theo điều kiện.\n• Chính sách miễn thuế với doanh nghiệp, hộ có tổng doanh thu năm từ 1 tỷ đồng trở xuống theo quy định.",
  R_TNDN, review=True)

C("tndn", "Thuế suất TNDN cho DN có tổng doanh thu năm không quá 3 tỷ đồng?", "15%.", R_TNDN)
C("tndn", "Thuế suất TNDN cho DN có tổng doanh thu năm trên 3 tỷ đến 50 tỷ đồng?", "17%.", R_TNDN)
C("tndn", "Thời gian chuyển lỗ tối đa?", "Không quá 05 năm, kể từ năm tiếp theo năm phát sinh lỗ, chuyển toàn bộ và liên tục.", R_TNDN)
C("tndn", "Mức trích tối đa quỹ phát triển khoa học và công nghệ?", "20% thu nhập tính thuế. Sau 5 năm sử dụng dưới 70% thì bị thu hồi thuế và tính lãi.", R_TNDN)
C("tndn", "Giới hạn chi phúc lợi cho người lao động được trừ?", "Không vượt 01 tháng lương bình quân thực tế thực hiện trong năm.", R_TNDN)
C("tndn", "Giới hạn bảo hiểm hưu trí tự nguyện, nhân thọ mua cho người lao động được trừ?", "Không quá 5 triệu đồng/tháng/người.", R_TNDN)
C("tndn", "Giới hạn trích quỹ dự phòng tiền lương được trừ?", "Không quá 17% quỹ tiền lương thực hiện.", R_TNDN)
C("tndn", "Chi R&D được tính vào chi phí được trừ tối đa bao nhiêu?", "Tối đa 200% chi phí thực tế phát sinh.", R_TNDN)
C("tndn", "Tạm nộp thuế TNDN chuyển nhượng BĐS thu tiền theo tiến độ?", "1% trên doanh thu thu tiền.", R_TNDN)

Q("tndn", "Doanh nghiệp có tổng doanh thu năm 2026 là 2,8 tỷ đồng (không thuộc diện ưu đãi). Thuế suất thuế TNDN áp dụng là:",
  ["10%", "15%", "17%", "20%"], "B", "Tổng doanh thu năm không quá 3 tỷ đồng áp dụng 15%.", R_TNDN)
Q("tndn", "Doanh nghiệp có tổng doanh thu năm 40 tỷ đồng, không thuộc diện ưu đãi. Thuế suất TNDN là:",
  ["15%", "17%", "20%", "22%"], "B", "Trên 3 tỷ đến không quá 50 tỷ áp dụng 17%.", R_TNDN)
Q("tndn", "Doanh nghiệp bị lỗ năm 2025 được chuyển lỗ vào thu nhập chịu thuế các năm sau tối đa đến năm:",
  ["2027", "2028", "2030", "Không giới hạn"], "C", "Chuyển lỗ không quá 05 năm kể từ năm tiếp theo năm phát sinh lỗ: 2026–2030.", R_TNDN)
Q("tndn", "Khoản chi nào sau đây KHÔNG được tính vào chi phí được trừ?",
  ["Tiền lương ghi trong hợp đồng lao động đã thực chi", "Tiền phạt vi phạm hành chính về thuế", "Chi mua nguyên vật liệu có hóa đơn hợp pháp", "Chi khấu hao TSCĐ dùng cho sản xuất"], "B", "Tiền phạt vi phạm hành chính không được trừ.", R_TNDN)
Q("tndn", "Doanh nghiệp được trích lập quỹ phát triển khoa học và công nghệ tối đa:",
  ["10% thu nhập tính thuế", "15% thu nhập tính thuế", "20% thu nhập tính thuế", "30% thu nhập tính thuế"], "C", "Tối đa 20% thu nhập tính thuế hằng năm.", R_TNDN)
Q("tndn", "Doanh nghiệp chi phúc lợi trực tiếp cho người lao động. Phần chi được tính vào chi phí được trừ không vượt quá:",
  ["01 tháng lương bình quân thực tế thực hiện trong năm", "02 tháng lương bình quân", "5 triệu đồng/người/năm", "10% quỹ lương"], "A", "Giới hạn 01 tháng lương bình quân thực tế thực hiện trong năm.", R_TNDN)
Q("tndn", "Doanh nghiệp mua bảo hiểm nhân thọ cho người lao động 6 triệu đồng/tháng/người. Phần chi được trừ là:",
  ["6 triệu đồng/tháng/người", "5 triệu đồng/tháng/người", "3 triệu đồng/tháng/người", "Không được trừ"], "B", "Chỉ được trừ tối đa 5 triệu đồng/tháng/người; phần vượt 1 triệu không được trừ.", R_TNDN)
Q("tndn", "Công ty mua ô tô 5 chỗ dùng cho giám đốc, nguyên giá 2,4 tỷ đồng, trích khấu hao năm 240 triệu. Khấu hao được trừ là:",
  ["240 triệu", "160 triệu", "120 triệu", "0 đồng"], "B", "Chỉ được trừ khấu hao tương ứng 1,6 tỷ: 240 × 1,6 / 2,4 = 160 triệu.", R_TNDN)
Q("tndn", "Điều kiện về thanh toán để chi phí được trừ đối với hóa đơn mua hàng hóa, dịch vụ:",
  ["Từ 5 triệu đồng trở lên phải thanh toán không dùng tiền mặt", "Từ 10 triệu đồng trở lên", "Từ 20 triệu đồng trở lên", "Mọi hóa đơn đều phải chuyển khoản"], "A", "Hóa đơn từng lần từ 5 triệu đồng trở lên phải có chứng từ thanh toán không dùng tiền mặt.", R_TNDN)
Q("tndn", "Chi phí cho hoạt động nghiên cứu và phát triển của doanh nghiệp được tính vào chi phí được trừ tối đa:",
  ["100% chi phí thực tế", "150% chi phí thực tế", "200% chi phí thực tế", "300% chi phí thực tế"], "C", "Luật TNDN mới cho phép tính tối đa 200% chi phí R&D thực tế.", R_TNDN)
Q("tndn", "Lãi tiền vay tương ứng với phần vốn điều lệ còn thiếu theo tiến độ góp vốn:",
  ["Được trừ toàn bộ", "Được trừ 50%", "Không được trừ", "Được trừ nếu vay ngân hàng"], "C", "Lãi vay tương ứng phần vốn điều lệ còn thiếu không được trừ.", R_TNDN)
Q("tndn", "Thu nhập từ chuyển nhượng vốn của doanh nghiệp được xác định là:",
  ["Giá chuyển nhượng − giá mua phần vốn − chi phí chuyển nhượng, tính vào thu nhập khác", "Toàn bộ giá chuyển nhượng", "Thu nhập miễn thuế", "Chịu thuế 0,1% trên giá chuyển nhượng"], "A", "Thu nhập = giá chuyển nhượng − giá mua − chi phí chuyển nhượng; tính vào thu nhập khác, thuế suất 20%.", R_TNDN)

X("tndn", "Quyết toán thuế TNDN năm",
  "Công ty D (không thuộc diện ưu đãi), năm 2026:\n• Doanh thu bán hàng: 2.500 triệu. Thu nhập khác (lãi tiền gửi): 10 triệu.\n• Chi phí kế toán: 2.100 triệu, trong đó:\n  – Tiền phạt vi phạm hành chính về thuế: 10 triệu.\n  – Hóa đơn mua hàng 20 triệu thanh toán bằng tiền mặt.\n  – Khấu hao ô tô 4 chỗ dùng cho quản lý, nguyên giá 2.000 triệu, trích khấu hao năm 200 triệu.\n• Lỗ năm 2025 được chuyển: 80 triệu.\nYêu cầu: tính chi phí được trừ, thu nhập chịu thuế, thu nhập tính thuế và thuế TNDN phải nộp.",
  [("Chi phí được trừ", 2_030_000_000, None), ("Thu nhập chịu thuế", 480_000_000, None), ("Thu nhập tính thuế", 400_000_000, None), ("Thuế TNDN phải nộp", 60_000_000, None)],
  "• Loại khỏi chi phí: phạt 10 triệu; hóa đơn 20 triệu trả tiền mặt (từ 5 triệu); khấu hao vượt mức 200 × (2.000 − 1.600)/2.000 = 40 triệu. Tổng loại 70 triệu.\n• Chi phí được trừ = 2.100 − 70 = 2.030 triệu.\n• Thu nhập chịu thuế = 2.500 − 2.030 + 10 = 480 triệu.\n• Thu nhập tính thuế = 480 − 80 = 400 triệu.\n• Tổng doanh thu năm 2,51 tỷ ≤ 3 tỷ nên thuế suất 15%: thuế = 400 × 15% = 60 triệu.", R_TNDN)

# --- TNCN ---
N("tncn", "Cá nhân cư trú",
  "Đáp ứng một trong hai điều kiện:\n1. Có mặt tại Việt Nam từ 183 ngày trở lên trong năm dương lịch hoặc 12 tháng liên tục kể từ ngày đầu tiên có mặt (ngày đến và ngày đi tính là 01 ngày).\n2. Có nơi ở thường xuyên: nơi đăng ký thường trú, hoặc nhà thuê để ở với tổng thời hạn hợp đồng thuê từ 183 ngày trở lên trong năm.\nCó nơi ở thường xuyên nhưng có mặt dưới 183 ngày: nếu chứng minh là cư trú nước khác thì là không cư trú; không chứng minh được thì là cư trú.\nCư trú chịu thuế trên thu nhập toàn cầu; không cư trú chỉ chịu thuế thu nhập phát sinh tại Việt Nam.",
  R_TNCN)
N("tncn", "Giảm trừ gia cảnh và biểu thuế lũy tiến",
  "• Giảm trừ bản thân: 15,5 triệu đồng/tháng; mỗi người phụ thuộc: 6,2 triệu đồng/tháng (áp dụng từ kỳ tính thuế 2026).\n• Biểu thuế lũy tiến từng phần 5 bậc (thu nhập tính thuế/tháng):\n  – Đến 10 triệu: 5%\n  – Trên 10 đến 30 triệu: 10%\n  – Trên 30 đến 60 triệu: 20%\n  – Trên 60 đến 100 triệu: 30%\n  – Trên 100 triệu: 35%",
  "Điều 9, Điều 10 Luật Thuế TNCN 109/2025/QH15; NQ 110/2025/UBTVQH15")
N("tncn", "Thuế suất toàn phần thường gặp",
  "• Khấu trừ 10% với cá nhân không ký HĐLĐ hoặc HĐLĐ dưới 3 tháng, thu nhập từ 2 triệu đồng/lần trở lên.\n• Cá nhân không cư trú có thu nhập từ tiền lương: 20%.\n• Cổ tức, lợi tức: 5%.\n• Chuyển nhượng chứng khoán: 0,1% trên giá chuyển nhượng từng lần.\n• Chuyển nhượng bất động sản: 2% trên giá chuyển nhượng.\n• Trúng thưởng, thừa kế, quà tặng: 10% trên phần vượt ngưỡng quy định.",
  R_TNCN, review=True)

C("tncn", "Hai tiêu chí xác định cá nhân cư trú?", "(1) Có mặt tại VN từ 183 ngày trở lên trong năm dương lịch hoặc 12 tháng liên tục; hoặc (2) có nơi ở thường xuyên (đăng ký thường trú, hoặc thuê nhà với hợp đồng từ 183 ngày trong năm).", R_TNCN)
C("tncn", "Ngày đến và ngày đi tính bao nhiêu ngày cư trú?", "Tính chung là 01 ngày.", R_TNCN)
C("tncn", "Mức giảm trừ gia cảnh từ kỳ tính thuế 2026?", "Bản thân 15,5 triệu đồng/tháng; người phụ thuộc 6,2 triệu đồng/tháng.", "Điều 10 Luật Thuế TNCN 109/2025/QH15; NQ 110/2025/UBTVQH15")
C("tncn", "Biểu thuế lũy tiến TNCN hiện hành có mấy bậc?", "5 bậc: 5%, 10%, 20%, 30%, 35% (ngưỡng 10 – 30 – 60 – 100 triệu/tháng).", "Điều 9 Luật Thuế TNCN 109/2025/QH15")
C("tncn", "Thuế suất TNCN tiền lương của cá nhân không cư trú?", "20% trên thu nhập chịu thuế.", R_TNCN)
C("tncn", "Thuế TNCN chuyển nhượng chứng khoán và bất động sản?", "Chứng khoán 0,1% giá chuyển nhượng từng lần; BĐS 2% giá chuyển nhượng.", R_TNCN, review=True)
C("tncn", "Khi nào khấu trừ 10% thuế TNCN?", "Trả thu nhập cho cá nhân không ký HĐLĐ hoặc HĐLĐ dưới 3 tháng, từ 2 triệu đồng/lần trở lên.", R_TNCN, review=True)

Q("tncn", "Cá nhân được xác định là cá nhân cư trú khi có mặt tại Việt Nam:",
  ["Từ 180 ngày trở lên trong năm dương lịch", "Từ 183 ngày trở lên trong năm dương lịch hoặc 12 tháng liên tục kể từ ngày đầu tiên có mặt", "Từ 90 ngày trở lên", "Từ 365 ngày trở lên"], "B", "Mốc 183 ngày trong năm dương lịch hoặc 12 tháng liên tục.", R_TNCN)
Q("tncn", "Ông An có đăng ký thường trú tại Hà Nội, năm 2026 chỉ có mặt tại Việt Nam 100 ngày và không có giấy chứng nhận cư trú nước ngoài. Ông An là:",
  ["Cá nhân không cư trú", "Cá nhân cư trú, chịu thuế trên thu nhập toàn cầu", "Được miễn thuế TNCN", "Chỉ chịu thuế thu nhập tại Nhật Bản"], "B", "Có nơi ở thường xuyên nhưng không chứng minh được cư trú nước khác thì là cá nhân cư trú.", R_TNCN)
Q("tncn", "Cá nhân không cư trú chịu thuế TNCN đối với:",
  ["Thu nhập phát sinh trong và ngoài Việt Nam", "Chỉ thu nhập phát sinh ngoài Việt Nam", "Thu nhập phát sinh tại Việt Nam, không phân biệt nơi trả và nhận thu nhập", "Chỉ thu nhập do tổ chức tại Việt Nam chi trả"], "C", "Không cư trú chỉ chịu thuế thu nhập phát sinh tại Việt Nam, không phân biệt nơi trả, nơi nhận.", R_TNCN)
Q("tncn", "Mức giảm trừ gia cảnh cho mỗi người phụ thuộc áp dụng từ kỳ tính thuế 2026 là:",
  ["4,4 triệu đồng/tháng", "5,5 triệu đồng/tháng", "6,2 triệu đồng/tháng", "7 triệu đồng/tháng"], "C", "Từ kỳ tính thuế 2026: bản thân 15,5 triệu, người phụ thuộc 6,2 triệu đồng/tháng.", "Điều 10 Luật Thuế TNCN 109/2025/QH15; NQ 110/2025/UBTVQH15")
Q("tncn", "Thuế suất thuế TNCN đối với thu nhập từ tiền lương, tiền công của cá nhân không cư trú là:",
  ["10%", "20%", "Biểu lũy tiến từng phần", "5%"], "B", "Cá nhân không cư trú: 20% trên thu nhập chịu thuế từ tiền lương.", R_TNCN)
Q("tncn", "Công ty trả thù lao 3 triệu đồng cho cộng tác viên không ký hợp đồng lao động. Số thuế TNCN công ty phải khấu trừ là:",
  ["0 đồng", "150.000 đồng", "300.000 đồng", "600.000 đồng"], "C", "Từ 2 triệu đồng/lần trở lên khấu trừ 10%: 3 triệu × 10% = 300.000 đồng (trừ khi cá nhân có cam kết 08 đủ điều kiện).", R_TNCN, review=True)
Q("tncn", "Ngày nhập cảnh và ngày xuất cảnh của cá nhân được tính như thế nào khi xác định số ngày cư trú?",
  ["Mỗi ngày tính 0,5 ngày", "Tính chung là 01 ngày", "Không tính", "Tính 02 ngày"], "B", "Ngày đến và ngày đi được tính chung là 01 ngày cư trú.", R_TNCN)

X("tncn", "Thuế TNCN từ tiền lương tháng",
  "Bà Hoa là cá nhân cư trú, tháng 5/2026 có:\n• Tiền lương 40 triệu đồng.\n• Lương làm căn cứ đóng bảo hiểm bắt buộc 20 triệu đồng; bà đóng BHXH, BHYT, BHTN 10,5%.\n• Đăng ký 01 người phụ thuộc.\nÁp dụng giảm trừ 15,5 triệu (bản thân), 6,2 triệu (người phụ thuộc) và biểu thuế 5 bậc.\nYêu cầu: tính tiền bảo hiểm được trừ, thu nhập tính thuế và thuế TNCN.",
  [("Bảo hiểm bắt buộc được trừ", 2_100_000, None), ("Thu nhập tính thuế", 16_200_000, None), ("Thuế TNCN phải khấu trừ", 1_120_000, None)],
  "• Bảo hiểm = 20 triệu × 10,5% = 2,1 triệu.\n• Thu nhập tính thuế = 40 − 2,1 − 15,5 − 6,2 = 16,2 triệu.\n• Thuế: 10 triệu × 5% = 0,5 triệu; 6,2 triệu × 10% = 0,62 triệu. Tổng 1,12 triệu.", "Điều 9, Điều 10 Luật Thuế TNCN 109/2025/QH15")

# --- Hộ kinh doanh ---
N("hkd", "Hộ, cá nhân kinh doanh (điểm chính)",
  "• Từ 2026 bỏ thuế khoán; hộ kinh doanh tự khai, tự nộp.\n• Hộ, cá nhân có doanh thu năm từ ngưỡng không chịu thuế trở xuống không phải nộp thuế GTGT, TNCN.\n• Hộ có doanh thu năm từ 1 tỷ đồng trở lên phải dùng hóa đơn điện tử khởi tạo từ máy tính tiền.\n• Cá nhân kinh doanh trên sàn TMĐT có chức năng thanh toán: sàn khấu trừ, nộp thay.\n• Mã số thuế của hộ là số định danh cá nhân của chủ hộ.",
  "Luật QLT 108/2025; NĐ 254/2026; văn bản hướng dẫn hộ kinh doanh", review=True)
C("hkd", "Mã số thuế của hộ kinh doanh?", "Số định danh cá nhân của chủ hộ.", "TT 90/2026/TT-BTC")
C("hkd", "Ai khấu trừ, nộp thay thuế cho cá nhân bán hàng trên sàn TMĐT có chức năng thanh toán?", "Tổ chức quản lý sàn TMĐT.", R_QLT)
Q("hkd", "Đối với cá nhân kinh doanh trên sàn thương mại điện tử có chức năng thanh toán, việc khấu trừ, nộp thay thuế do ai thực hiện?",
  ["Cá nhân tự khai", "Tổ chức quản lý sàn thương mại điện tử", "Ngân hàng", "Cơ quan thuế ấn định"], "B", "Chủ quản sàn TMĐT có chức năng thanh toán khấu trừ, khai và nộp thay.", R_QLT)
Q("hkd", "Theo quy định từ năm 2026, phương pháp quản lý thuế đối với hộ kinh doanh là:",
  ["Tiếp tục nộp thuế khoán", "Tự khai, tự nộp; bỏ phương pháp khoán", "Chỉ nộp lệ phí môn bài", "Cơ quan thuế ấn định toàn bộ"], "B", "Từ 2026 bỏ thuế khoán, chuyển sang tự khai, tự nộp.", "Luật QLT 108/2025", review=True)

# --- Nhà thầu nước ngoài ---
N("ntnn", "Thuế nhà thầu nước ngoài",
  "• Bên Việt Nam khấu trừ, nộp thay trước khi thanh toán.\n• Tỷ lệ GTGT trên doanh thu: dịch vụ 5%; xây dựng không bao thầu 5%; sản xuất, vận tải, xây dựng có bao thầu 3%.\n• Tỷ lệ TNDN trên doanh thu: thương mại hàng hóa 1%; dịch vụ 5%; xây dựng, vận tải 2%; lãi tiền vay 5%; bản quyền 10%; chuyển nhượng chứng khoán 0,1%.\n• Hợp đồng net: doanh thu tính thuế TNDN = doanh thu chưa có thuế TNDN / (1 − tỷ lệ TNDN); doanh thu tính thuế GTGT = doanh thu chưa có GTGT / (1 − tỷ lệ GTGT).",
  "TT 20/2026/TT-BTC; " + R_GTGT)
C("ntnn", "Tỷ lệ thuế TNDN nhà thầu với tiền bản quyền?", "10% trên doanh thu tính thuế.", "TT 20/2026/TT-BTC")
C("ntnn", "Tỷ lệ thuế TNDN nhà thầu với cung cấp dịch vụ?", "5% trên doanh thu tính thuế.", "TT 20/2026/TT-BTC")
Q("ntnn", "Tỷ lệ % tính thuế TNDN đối với nhà thầu nước ngoài nhận tiền bản quyền là:",
  ["1%", "2%", "5%", "10%"], "D", "Tiền bản quyền: 10%.", "TT 20/2026/TT-BTC")
Q("ntnn", "Doanh nghiệp Việt Nam trả tiền dịch vụ cho nhà thầu nước ngoài không có cơ sở thường trú. Nghĩa vụ khấu trừ, nộp thay thuế nhà thầu thuộc về:",
  ["Nhà thầu nước ngoài tự nộp", "Bên Việt Nam ký hợp đồng và thanh toán", "Ngân hàng chuyển tiền", "Không phải nộp thuế"], "B", "Bên Việt Nam khấu trừ và nộp thay trước khi thanh toán.", R_GTGT)
X("ntnn", "Thuế nhà thầu hợp đồng net",
  "Công ty E thuê nhà thầu nước ngoài cung cấp dịch vụ tư vấn, hợp đồng ghi nhà thầu nhận đủ 95 triệu đồng (net, chưa bao gồm thuế GTGT và TNDN). Tỷ lệ GTGT 5%, TNDN 5% trên doanh thu.\nYêu cầu: tính doanh thu tính thuế TNDN, thuế TNDN, doanh thu tính thuế GTGT và thuế GTGT nộp thay (làm tròn đến đồng).",
  [("Doanh thu tính thuế TNDN", 100_000_000, 2), ("Thuế TNDN nộp thay", 5_000_000, 2), ("Doanh thu tính thuế GTGT", 105_263_158, 2), ("Thuế GTGT nộp thay", 5_263_158, 2)],
  "• DT tính TNDN = 95 / (1 − 5%) = 100 triệu; TNDN = 5 triệu.\n• DT tính GTGT = 100 / (1 − 5%) = 105.263.158 đồng; GTGT = 5.263.158 đồng.", "TT 20/2026/TT-BTC; " + R_GTGT)

# Các đợt bổ sung môn Thuế: tools/thue_dot*.py
for _f in sorted(glob.glob(os.path.join(HERE, "thue_dot*.py"))):
    exec(open(_f, encoding="utf-8").read())
exec(open(os.path.join(HERE, "baitap_thue.py"), encoding="utf-8").read())

# ======================= MÔN KẾ TOÁN =======================
K = pack("ketoan", "Kế toán", [
    ("luatkt", "Luật Kế toán"), ("nguyentac", "Chuẩn mực và nguyên tắc kế toán"), ("tt99", "Chế độ kế toán TT99/2025"),
    ("nghiepvu", "Nghiệp vụ và tính toán"), ("bctc", "Báo cáo tài chính")])
N, C, Q, X = mk(K)
R_LKT = "Luật Kế toán 88/2015/QH13 (sđ, bs); NĐ 174/2016/NĐ-CP"
R_99 = "Thông tư 99/2025/TT-BTC"
R_VAS = "Chuẩn mực kế toán Việt Nam (VAS 01, 02, 03, 14…)"

N("luatkt", "Thời hạn lưu trữ tài liệu kế toán",
  "• Tối thiểu 05 năm: tài liệu dùng cho quản lý, điều hành không trực tiếp ghi sổ, lập BCTC (phiếu thu, phiếu chi, phiếu nhập, xuất kho không lưu trong tập tài liệu của bộ phận kế toán).\n• Tối thiểu 10 năm: chứng từ dùng trực tiếp để ghi sổ và lập BCTC, sổ kế toán, BCTC năm, báo cáo kiểm toán.\n• Vĩnh viễn: tài liệu có tính sử liệu, ý nghĩa quan trọng về kinh tế, an ninh, quốc phòng.",
  R_LKT)
N("luatkt", "Kỳ kế toán và đơn vị tiền tệ",
  "• Kỳ kế toán năm là 12 tháng (theo năm dương lịch hoặc 12 tháng tròn từ đầu quý này đến cuối quý trước năm sau, phải thông báo cơ quan tài chính, thuế).\n• Kỳ kế toán đầu tiên hoặc cuối cùng có thể ngắn hơn hoặc dài hơn, nhưng không quá 15 tháng.\n• Đơn vị tiền tệ là Đồng Việt Nam; đơn vị thu, chi chủ yếu bằng ngoại tệ được chọn một loại ngoại tệ làm đơn vị tiền tệ kế toán nhưng BCTC nộp cơ quan nhà nước phải quy đổi ra VND.",
  R_LKT)
N("luatkt", "Hành vi bị nghiêm cấm",
  "• Giả mạo, khai man, thỏa thuận hoặc ép buộc người khác giả mạo, khai man, tẩy xóa tài liệu kế toán.\n• Cố ý, thỏa thuận hoặc ép buộc người khác cung cấp, xác nhận thông tin, số liệu kế toán sai sự thật.\n• Để ngoài sổ kế toán tài sản, nợ phải trả.\n• Hủy bỏ hoặc cố ý làm hư hỏng tài liệu kế toán trước thời hạn lưu trữ.\n• Lập hai hệ thống sổ kế toán tài chính trở lên hoặc cung cấp hai loại BCTC khác nhau cùng kỳ.\n• Người có trách nhiệm quản lý, điều hành kiêm làm kế toán, thủ kho, thủ quỹ (trừ DN tư nhân, hộ kinh doanh…).",
  R_LKT)
C("luatkt", "Chứng từ dùng trực tiếp ghi sổ và lập BCTC lưu trữ tối thiểu bao lâu?", "10 năm.", R_LKT)
C("luatkt", "Tài liệu kế toán không trực tiếp ghi sổ lưu trữ tối thiểu bao lâu?", "05 năm.", R_LKT)
C("luatkt", "Kỳ kế toán đầu tiên hoặc cuối cùng tối đa bao nhiêu tháng?", "Không quá 15 tháng.", R_LKT)
C("luatkt", "Đơn vị tiền tệ trong kế toán?", "Đồng Việt Nam. Đơn vị thu, chi chủ yếu bằng ngoại tệ có thể chọn ngoại tệ nhưng BCTC nộp cơ quan nhà nước phải quy đổi ra VND.", R_LKT)
C("luatkt", "Tiêu chuẩn thời gian công tác thực tế của kế toán trưởng có trình độ đại học?", "Tối thiểu 02 năm; trình độ trung cấp, cao đẳng tối thiểu 03 năm; kèm chứng chỉ bồi dưỡng kế toán trưởng.", R_LKT)

Q("luatkt", "Theo Luật Kế toán, chứng từ kế toán sử dụng trực tiếp để ghi sổ kế toán và lập BCTC phải lưu trữ tối thiểu:",
  ["05 năm", "10 năm", "15 năm", "Vĩnh viễn"], "B", "Chứng từ trực tiếp ghi sổ, lập BCTC, sổ kế toán, BCTC năm lưu tối thiểu 10 năm.", R_LKT)
Q("luatkt", "Kỳ kế toán năm đầu tiên của doanh nghiệp mới thành lập có thể dài tối đa:",
  ["12 tháng", "13 tháng", "15 tháng", "18 tháng"], "C", "Kỳ kế toán đầu tiên hoặc cuối cùng có thể ngắn hơn hoặc dài hơn nhưng không quá 15 tháng.", R_LKT)
Q("luatkt", "Hành vi nào sau đây bị nghiêm cấm theo Luật Kế toán?",
  ["Lựa chọn phương pháp tính giá xuất kho bình quân", "Lập hai hệ thống sổ kế toán tài chính", "Sử dụng phần mềm kế toán", "Thuê dịch vụ kế toán"], "B", "Lập hai hệ thống sổ kế toán tài chính hoặc hai BCTC khác nhau cùng kỳ là hành vi bị nghiêm cấm.", R_LKT)
Q("luatkt", "Tài liệu kế toán dùng cho quản lý, điều hành, không trực tiếp ghi sổ và lập BCTC phải lưu trữ tối thiểu:",
  ["01 năm", "03 năm", "05 năm", "10 năm"], "C", "Tối thiểu 05 năm.", R_LKT)
Q("luatkt", "Người có trình độ đại học chuyên ngành kế toán được bổ nhiệm kế toán trưởng doanh nghiệp khi có thời gian công tác thực tế về kế toán tối thiểu:",
  ["01 năm", "02 năm", "03 năm", "05 năm"], "B", "Đại học trở lên: tối thiểu 02 năm; trung cấp, cao đẳng: 03 năm.", R_LKT)

N("nguyentac", "Các nguyên tắc kế toán cơ bản (VAS 01)",
  "1. Cơ sở dồn tích: ghi nhận khi phát sinh, không căn cứ thời điểm thu, chi tiền.\n2. Hoạt động liên tục.\n3. Giá gốc.\n4. Phù hợp: ghi nhận doanh thu thì ghi nhận chi phí tương ứng.\n5. Nhất quán.\n6. Thận trọng: không đánh giá cao hơn tài sản, thu nhập; không đánh giá thấp hơn nợ phải trả, chi phí.\n7. Trọng yếu.", "VAS 01 – Chuẩn mực chung")
N("nguyentac", "Hàng tồn kho (VAS 02)",
  "• Tính theo giá gốc; nếu giá trị thuần có thể thực hiện thấp hơn thì tính theo giá trị thuần (lập dự phòng).\n• Giá gốc gồm: chi phí mua, chi phí chế biến, chi phí liên quan trực tiếp khác.\n• Phương pháp tính giá xuất: thực tế đích danh; bình quân gia quyền; nhập trước xuất trước (FIFO). Không còn phương pháp nhập sau xuất trước (LIFO).", "VAS 02 – Hàng tồn kho")
N("nguyentac", "Tiêu chuẩn TSCĐ hữu hình",
  "Đồng thời thỏa mãn:\n1. Chắc chắn thu được lợi ích kinh tế trong tương lai.\n2. Thời gian sử dụng trên 01 năm.\n3. Nguyên giá từ 30 triệu đồng trở lên và xác định tin cậy.\nTài sản không đủ tiêu chuẩn hạch toán là công cụ dụng cụ, phân bổ qua TK 242 tối đa 3 năm.",
  "VAS 03; TT 45/2013/TT-BTC (sđ TT 147/2016, TT 28/2017)")
N("nguyentac", "Điều kiện ghi nhận doanh thu bán hàng (VAS 14)",
  "Đồng thời 5 điều kiện:\n1. Đã chuyển giao phần lớn rủi ro và lợi ích gắn với quyền sở hữu.\n2. Không còn nắm quyền quản lý, kiểm soát hàng hóa.\n3. Doanh thu xác định tương đối chắc chắn.\n4. Đã thu hoặc sẽ thu được lợi ích kinh tế.\n5. Xác định được chi phí liên quan đến giao dịch.", "VAS 14 – Doanh thu và thu nhập khác")

C("nguyentac", "Nguyên tắc cơ sở dồn tích?", "Nghiệp vụ được ghi sổ vào thời điểm phát sinh, không căn cứ thời điểm thực thu, thực chi tiền.", "VAS 01")
C("nguyentac", "Nguyên tắc thận trọng?", "Không đánh giá cao hơn giá trị tài sản, thu nhập; không đánh giá thấp hơn nợ phải trả, chi phí; doanh thu ghi khi có bằng chứng chắc chắn, chi phí ghi khi có bằng chứng về khả năng phát sinh.", "VAS 01")
C("nguyentac", "Ba tiêu chuẩn ghi nhận TSCĐ hữu hình?", "Chắc chắn thu lợi ích kinh tế tương lai; thời gian sử dụng trên 1 năm; nguyên giá từ 30 triệu đồng trở lên, xác định tin cậy.", "VAS 03; TT 45/2013")
C("nguyentac", "Các phương pháp tính giá hàng xuất kho được phép?", "Thực tế đích danh; bình quân gia quyền; nhập trước xuất trước. Không dùng nhập sau xuất trước.", "VAS 02; " + R_99)
C("nguyentac", "Hàng tồn kho được ghi nhận theo giá nào?", "Giá gốc; nếu giá trị thuần có thể thực hiện thấp hơn giá gốc thì theo giá trị thuần có thể thực hiện.", "VAS 02")

Q("nguyentac", "Nguyên tắc nào yêu cầu nghiệp vụ được ghi sổ khi phát sinh, không căn cứ vào thời điểm thu, chi tiền?",
  ["Hoạt động liên tục", "Cơ sở dồn tích", "Giá gốc", "Nhất quán"], "B", "Đó là nguyên tắc cơ sở dồn tích.", "VAS 01")
Q("nguyentac", "Tài sản nào sau đây đủ tiêu chuẩn ghi nhận TSCĐ hữu hình?",
  ["Máy in giá 25 triệu, dùng 3 năm", "Máy phát điện giá 45 triệu, dùng 5 năm", "Bàn ghế giá 50 triệu, dùng 10 tháng", "Phần mềm kế toán giá 40 triệu"], "B", "Phải đồng thời: nguyên giá từ 30 triệu và thời gian sử dụng trên 1 năm. Phần mềm là TSCĐ vô hình.", "VAS 03; TT 45/2013")
Q("nguyentac", "Phương pháp tính giá hàng xuất kho nào KHÔNG được áp dụng?",
  ["Thực tế đích danh", "Bình quân gia quyền", "Nhập trước xuất trước", "Nhập sau xuất trước"], "D", "LIFO không còn được áp dụng.", "VAS 02")
Q("nguyentac", "Khi giá trị thuần có thể thực hiện của hàng tồn kho thấp hơn giá gốc, kế toán phải:",
  ["Giữ nguyên giá gốc", "Lập dự phòng giảm giá hàng tồn kho", "Ghi tăng giá vốn trực tiếp không cần dự phòng", "Đánh giá lại tăng"], "B", "Lập dự phòng giảm giá hàng tồn kho (TK 2294) theo nguyên tắc thận trọng.", "VAS 02; " + R_99)
Q("nguyentac", "Điều kiện nào KHÔNG thuộc 5 điều kiện ghi nhận doanh thu bán hàng theo VAS 14?",
  ["Đã chuyển giao phần lớn rủi ro và lợi ích", "Doanh thu xác định tương đối chắc chắn", "Đã thu được toàn bộ tiền", "Xác định được chi phí liên quan"], "C", "Không yêu cầu đã thu tiền; chỉ cần đã thu hoặc sẽ thu được lợi ích kinh tế.", "VAS 14")
Q("nguyentac", "Nguyên tắc 'ghi nhận doanh thu thì phải ghi nhận chi phí tương ứng' là nguyên tắc:",
  ["Thận trọng", "Phù hợp", "Trọng yếu", "Giá gốc"], "B", "Nguyên tắc phù hợp.", "VAS 01")

N("tt99", "Thông tư 99/2025/TT-BTC – điểm chính",
  "• Ban hành 27/10/2025, hiệu lực từ 01/01/2026, thay Thông tư 200/2014/TT-BTC.\n• Áp dụng cho doanh nghiệp mọi lĩnh vực, thành phần kinh tế (trừ tổ chức tín dụng); DN nhỏ và vừa được lựa chọn áp dụng.\n• DN được chủ động sửa đổi, bổ sung tên, số hiệu, kết cấu tài khoản và xây dựng biểu mẫu chứng từ, sổ phù hợp; ban hành quy chế hạch toán nội bộ.\n• Bảng cân đối kế toán đổi tên thành Báo cáo tình hình tài chính (B01-DN).",
  R_99)
N("tt99", "Tài khoản mới, thay đổi đáng chú ý",
  "• TK 215 – Tài sản sinh học.\n• TK 332 – Phải trả cổ tức, lợi nhuận (chuyển từ TK 338 chi tiết).\n• TK 2414 – Nâng cấp, cải tạo TSCĐ (thay TK 2413 sửa chữa lớn).\n• TK 4118 – Vốn khác (nhận số dư TK 441, TK 466 cũ).\n• TK 2281 nhận vốn góp BCC không đồng kiểm soát (từ TK 138).\n• TK 2295 – Dự phòng tổn thất tài sản sinh học.\n• TK 82112 – Chi phí thuế TNDN bổ sung theo thuế tối thiểu toàn cầu.\n• TK 357 – Quỹ bình ổn giá.",
  R_99)
C("tt99", "Thông tư 99/2025/TT-BTC hiệu lực từ ngày nào, thay văn bản nào?", "01/01/2026; thay Thông tư 200/2014/TT-BTC.", R_99)
C("tt99", "TK 215 theo TT99 là gì?", "Tài sản sinh học.", R_99)
C("tt99", "TK 332 theo TT99 là gì?", "Phải trả cổ tức, lợi nhuận.", R_99)
C("tt99", "Số dư TK 441, TK 466 cũ chuyển sang tài khoản nào theo TT99?", "TK 4118 – Vốn khác.", R_99)
C("tt99", "Chi phí sửa chữa lớn TSCĐ dở dang (TK 2413) chuyển sang tài khoản nào?", "TK 2414 – Nâng cấp, cải tạo TSCĐ.", R_99)
C("tt99", "TK hạch toán chi phí thuế TNDN bổ sung theo thuế tối thiểu toàn cầu?", "TK 82112.", R_99)
C("tt99", "Tên mới của Bảng cân đối kế toán theo TT99?", "Báo cáo tình hình tài chính (Mẫu B01-DN).", R_99)
Q("tt99", "Thông tư 99/2025/TT-BTC hướng dẫn chế độ kế toán doanh nghiệp có hiệu lực thi hành từ:",
  ["01/01/2025", "27/10/2025", "01/01/2026", "01/07/2026"], "C", "Hiệu lực 01/01/2026, thay TT 200/2014.", R_99)
Q("tt99", "Theo TT99/2025, tài sản sinh học được theo dõi trên tài khoản:",
  ["TK 211", "TK 215", "TK 217", "TK 242"], "B", "TK 215 – Tài sản sinh học là tài khoản mới.", R_99)
Q("tt99", "Khi chuyển đổi sang TT99, số dư khoản phải trả cổ tức, lợi nhuận đang theo dõi trên TK 338 được chuyển sang:",
  ["TK 331", "TK 332", "TK 334", "TK 421"], "B", "Chuyển sang TK 332 – Phải trả cổ tức, lợi nhuận.", R_99)
Q("tt99", "Theo TT99/2025, báo cáo nào thay cho Bảng cân đối kế toán?",
  ["Báo cáo kết quả hoạt động kinh doanh", "Báo cáo tình hình tài chính", "Báo cáo lưu chuyển tiền tệ", "Bảng cân đối số phát sinh"], "B", "Mẫu B01-DN có tên Báo cáo tình hình tài chính.", R_99)
Q("tt99", "Theo TT99/2025, số dư nguồn vốn đầu tư XDCB (TK 441) được chuyển sang:",
  ["TK 411 chi tiết 4118 – Vốn khác", "TK 421", "TK 414", "TK 338"], "A", "TK 441 và TK 466 chuyển sang TK 4118 – Vốn khác.", R_99)
Q("tt99", "Doanh nghiệp áp dụng TT99/2025 có được tự bổ sung tài khoản chi tiết, sửa biểu mẫu chứng từ không?",
  ["Không được", "Được, phù hợp đặc điểm hoạt động và yêu cầu quản lý", "Chỉ khi Bộ Tài chính chấp thuận bằng văn bản", "Chỉ doanh nghiệp nhà nước"], "B", "TT99 cho doanh nghiệp quyền chủ động xây dựng, sửa đổi biểu mẫu và tài khoản chi tiết.", R_99)

N("nghiepvu", "Trích theo lương 2026 (lao động Việt Nam)",
  "Người sử dụng lao động đóng bảo hiểm 21,5%:\n• BHXH 17,5% (hưu trí, tử tuất 14%; ốm đau, thai sản 3%; tai nạn lao động, bệnh nghề nghiệp 0,5%)\n• BHYT 3%\n• BHTN 1%\nNgoài bảo hiểm, doanh nghiệp đóng kinh phí công đoàn 2% → tổng tính vào chi phí 23,5%.\nNgười lao động đóng 10,5%: BHXH (hưu trí, tử tuất) 8%; BHYT 1,5%; BHTN 1%.\nBút toán: Nợ 622, 627, 641, 642 / Có 338 (phần DN); Nợ 334 / Có 338 (phần NLĐ).",
  "Luật BHXH 41/2024/QH15; Luật BHYT; Luật Việc làm; Luật Công đoàn 2024")
N("nghiepvu", "Dự phòng nợ phải thu khó đòi",
  "Mức trích theo thời gian quá hạn:\n• Từ 6 tháng đến dưới 1 năm: 30%.\n• Từ 1 năm đến dưới 2 năm: 50%.\n• Từ 2 năm đến dưới 3 năm: 70%.\n• Từ 3 năm trở lên: 100%.\nHạch toán: Nợ 642 / Có 2293.", "TT 48/2019/TT-BTC; " + R_99)
C("nghiepvu", "Tỷ lệ đóng bảo hiểm bắt buộc của doanh nghiệp và người lao động (2026)?", "DN 21,5%: BHXH 17,5% (14 + 3 + 0,5), BHYT 3%, BHTN 1%. NLĐ 10,5%: BHXH 8%, BHYT 1,5%, BHTN 1%. KPCĐ 2% do DN đóng riêng.", "Luật BHXH 41/2024/QH15; Luật Công đoàn 2024")
C("nghiepvu", "Mức trích dự phòng nợ quá hạn từ 1 năm đến dưới 2 năm?", "50%.", "TT 48/2019/TT-BTC")
C("nghiepvu", "Bút toán trích lập dự phòng nợ phải thu khó đòi?", "Nợ TK 642 / Có TK 2293.", R_99)
C("nghiepvu", "Bút toán thuế GTGT đầu vào không được khấu trừ?", "Tính vào giá trị tài sản, giá vốn hoặc chi phí: Nợ 152, 156, 211, 632, 642… / Có 133 (nếu đã ghi 133) hoặc ghi thẳng vào giá mua.", R_99)
Q("nghiepvu", "Khoản nợ phải thu quá hạn thanh toán 8 tháng, doanh nghiệp trích lập dự phòng với tỷ lệ:",
  ["20%", "30%", "50%", "70%"], "B", "Quá hạn từ 6 tháng đến dưới 1 năm: 30%.", "TT 48/2019/TT-BTC")
Q("nghiepvu", "Bút toán trích BHXH, BHYT, BHTN trừ vào lương người lao động là:",
  ["Nợ 642 / Có 338", "Nợ 334 / Có 338", "Nợ 338 / Có 334", "Nợ 334 / Có 111"], "B", "Phần người lao động đóng trừ vào lương: Nợ 334 / Có 338.", R_99)
Q("nghiepvu", "Tổng tỷ lệ BHXH, BHYT, BHTN bắt buộc mà người sử dụng lao động đóng cho lao động Việt Nam (2026) là:",
  ["17,5%", "21,5%", "23,5%", "32%"], "B", "BHXH 17,5% + BHYT 3% + BHTN 1% = 21,5%. Con số 23,5% là khi cộng thêm kinh phí công đoàn 2%, đây là bẫy hay gặp.", "Luật BHXH 41/2024/QH15")
Q("nghiepvu", "Khi kết chuyển giá vốn hàng bán cuối kỳ để xác định kết quả, kế toán ghi:",
  ["Nợ 632 / Có 911", "Nợ 911 / Có 632", "Nợ 911 / Có 511", "Nợ 421 / Có 632"], "B", "Kết chuyển chi phí: Nợ 911 / Có 632.", R_99)
Q("nghiepvu", "Thuế TNDN tạm tính phải nộp trong kỳ được hạch toán:",
  ["Nợ 821 / Có 3334", "Nợ 3334 / Có 821", "Nợ 642 / Có 3334", "Nợ 421 / Có 3334"], "A", "Chi phí thuế TNDN hiện hành: Nợ 8211 (82111) / Có 3334.", R_99)

X("nghiepvu", "Tính giá xuất kho FIFO và bình quân",
  "Vật liệu X tháng 6:\n• Tồn đầu kỳ: 100 kg × 10.000 đ/kg.\n• Nhập trong kỳ: 200 kg × 11.500 đ/kg.\n• Xuất trong kỳ: 150 kg (sau khi đã nhập).\nYêu cầu: tính trị giá xuất kho theo FIFO và theo bình quân gia quyền cuối kỳ.",
  [("Trị giá xuất kho theo FIFO", 1_575_000, None), ("Đơn giá bình quân cuối kỳ (đ/kg)", 11_000, None), ("Trị giá xuất kho theo bình quân", 1_650_000, None)],
  "• FIFO: 100 × 10.000 + 50 × 11.500 = 1.575.000 đồng.\n• Bình quân = (1.000.000 + 2.300.000) / 300 = 11.000 đ/kg; xuất = 150 × 11.000 = 1.650.000 đồng.", "VAS 02")
X("nghiepvu", "Khấu hao TSCĐ đường thẳng",
  "Doanh nghiệp mua máy móc nguyên giá 360 triệu đồng, thời gian trích khấu hao 5 năm, đưa vào sử dụng từ 01/04/2026. Giả sử doanh nghiệp trích khấu hao tròn theo tháng.\nYêu cầu: tính mức khấu hao năm, khấu hao tháng và khấu hao năm 2026.",
  [("Mức khấu hao năm", 72_000_000, None), ("Mức khấu hao tháng", 6_000_000, None), ("Khấu hao năm 2026 (9 tháng)", 54_000_000, None)],
  "• Năm: 360 / 5 = 72 triệu.\n• Tháng: 72 / 12 = 6 triệu.\n• Năm 2026 từ tháng 4 đến tháng 12: 9 × 6 = 54 triệu.\nLưu ý: TT 45/2013 quy định trích theo nguyên tắc tròn ngày; đề thi thường cho giả định cụ thể.", "TT 45/2013/TT-BTC")
X("nghiepvu", "Trích theo lương",
  "Nhân viên văn phòng có tiền lương đóng bảo hiểm 10 triệu đồng/tháng. Tỷ lệ 2026: DN đóng bảo hiểm 21,5% và KPCĐ 2%; NLĐ đóng 10,5%.\nYêu cầu: tính bảo hiểm DN đóng, KPCĐ, tổng tính vào chi phí DN và số trừ vào lương NLĐ.",
  [("Bảo hiểm doanh nghiệp đóng (21,5%)", 2_150_000, None), ("Kinh phí công đoàn (2%)", 200_000, None), ("Tổng tính vào chi phí doanh nghiệp", 2_350_000, None), ("Số trừ vào lương người lao động", 1_050_000, None)],
  "• Bảo hiểm DN: 10 triệu × 21,5% = 2.150.000 đồng.\n• KPCĐ: 10 triệu × 2% = 200.000 đồng.\n• Tổng vào chi phí: 2.350.000 đồng (Nợ 642 / Có 338).\n• NLĐ: 10 triệu × 10,5% = 1.050.000 đồng (Nợ 334 / Có 338).", "Luật BHXH 41/2024/QH15; Luật Công đoàn 2024")
X("nghiepvu", "Dự phòng nợ phải thu khó đòi",
  "Cuối năm 2026, công ty có:\n• Khách A nợ 200 triệu, quá hạn 8 tháng.\n• Khách B nợ 100 triệu, quá hạn 2 năm 6 tháng.\nSố dư dự phòng đầu năm bằng 0.\nYêu cầu: tính dự phòng cho từng khách và tổng số trích lập.",
  [("Dự phòng khách A", 60_000_000, None), ("Dự phòng khách B", 70_000_000, None), ("Tổng dự phòng trích lập", 130_000_000, None)],
  "• A: quá hạn 6 tháng – dưới 1 năm: 30% × 200 = 60 triệu.\n• B: 2 năm – dưới 3 năm: 70% × 100 = 70 triệu.\n• Tổng 130 triệu: Nợ 642 / Có 2293.", "TT 48/2019/TT-BTC")

N("bctc", "Bộ báo cáo tài chính năm theo TT99",
  "• B01-DN: Báo cáo tình hình tài chính.\n• B02-DN: Báo cáo kết quả hoạt động kinh doanh.\n• B03-DN: Báo cáo lưu chuyển tiền tệ (trực tiếp hoặc gián tiếp; 3 luồng: kinh doanh, đầu tư, tài chính).\n• B09-DN: Bản thuyết minh BCTC.\nDN không đáp ứng giả định hoạt động liên tục lập B01-DNKLT.\nBCTC giữa niên độ: dạng đầy đủ (B01a, B02a, B03a, B09a) hoặc tóm lược (B01b, B02b, B03b, B09a).", R_99)
N("bctc", "Cấu trúc báo cáo kết quả kinh doanh",
  "Doanh thu thuần = Doanh thu − Các khoản giảm trừ.\nLợi nhuận gộp = Doanh thu thuần − Giá vốn.\nLợi nhuận thuần từ HĐKD = LN gộp + DT tài chính − CP tài chính − CP bán hàng − CP quản lý DN.\nLợi nhuận khác = Thu nhập khác − Chi phí khác.\nLN trước thuế = LN thuần HĐKD + LN khác.\nLN sau thuế = LN trước thuế − Chi phí thuế TNDN.", R_99)
C("bctc", "Bộ BCTC năm theo TT99 gồm những báo cáo nào?", "B01 Báo cáo tình hình tài chính; B02 Báo cáo KQHĐKD; B03 Báo cáo lưu chuyển tiền tệ; B09 Thuyết minh BCTC.", R_99)
C("bctc", "Ba luồng tiền trên báo cáo lưu chuyển tiền tệ?", "Hoạt động kinh doanh; hoạt động đầu tư; hoạt động tài chính.", R_99)
C("bctc", "Công thức lợi nhuận thuần từ hoạt động kinh doanh?", "LN gộp + DT tài chính − CP tài chính − CP bán hàng − CP quản lý DN.", R_99)
Q("bctc", "Tiền thu từ đi vay ngân hàng được trình bày ở luồng tiền nào trên báo cáo lưu chuyển tiền tệ?",
  ["Hoạt động kinh doanh", "Hoạt động đầu tư", "Hoạt động tài chính", "Không trình bày"], "C", "Đi vay, trả nợ gốc vay, nhận vốn góp, trả cổ tức thuộc hoạt động tài chính.", R_99)
Q("bctc", "Tiền chi mua sắm TSCĐ được trình bày ở luồng tiền:",
  ["Hoạt động kinh doanh", "Hoạt động đầu tư", "Hoạt động tài chính", "Thu nhập khác"], "B", "Mua sắm, thanh lý TSCĐ thuộc hoạt động đầu tư.", R_99)
Q("bctc", "Doanh nghiệp không đáp ứng giả định hoạt động liên tục lập báo cáo tình hình tài chính theo mẫu:",
  ["B01-DN", "B01-DNKLT", "B01a-DN", "B01b-DN"], "B", "Mẫu B01-DNKLT.", R_99)
Q("bctc", "Chỉ tiêu 'Lợi nhuận gộp về bán hàng và cung cấp dịch vụ' được tính bằng:",
  ["Doanh thu − Giá vốn", "Doanh thu thuần − Giá vốn hàng bán", "Doanh thu thuần − Chi phí bán hàng", "Lợi nhuận trước thuế − Chi phí thuế"], "B", "LN gộp = Doanh thu thuần − Giá vốn hàng bán.", R_99)
X("bctc", "Lập nhanh kết quả kinh doanh",
  "Số liệu năm của công ty F (triệu đồng): doanh thu bán hàng 1.000; giảm trừ doanh thu 50; giá vốn 600; doanh thu tài chính 10; chi phí tài chính 20; chi phí bán hàng 80; chi phí quản lý 120.\nYêu cầu (nhập theo đồng): doanh thu thuần, lợi nhuận gộp, lợi nhuận thuần từ hoạt động kinh doanh.",
  [("Doanh thu thuần", 950_000_000, None), ("Lợi nhuận gộp", 350_000_000, None), ("Lợi nhuận thuần từ HĐKD", 140_000_000, None)],
  "• DTT = 1.000 − 50 = 950.\n• LN gộp = 950 − 600 = 350.\n• LN thuần = 350 + 10 − 20 − 80 − 120 = 140 (triệu đồng).", R_99)

exec(open(os.path.join(HERE, "ketoan_bosung.py"), encoding="utf-8").read())
for _f in sorted(glob.glob(os.path.join(HERE, "ketoan_dot*.py"))):
    exec(open(_f, encoding="utf-8").read())
exec(open(os.path.join(HERE, "baitap_ketoan.py"), encoding="utf-8").read())

# Sửa sau các lần đối chiếu NotebookLM: tools/sua_doi_chieu_*.py
for _f in sorted(glob.glob(os.path.join(HERE, "sua_doi_chieu_*.py"))):
    exec(open(_f, encoding="utf-8").read())

for _p in (T, K):
    for _x in _p["exercises"]:
        for _s in _x["steps"]:
            if _s["label"].startswith("Số ngày"): _s["unit"] = "ngày"; _s["tol"] = 0
            if "(đ/kg)" in _s["label"]: _s["label"] = _s["label"].replace(" (đ/kg)", ""); _s["unit"] = "đ/kg"

# Bỏ câu/bài tập anh Chung đã thuộc (tools/da_thuoc.json, cập nhật hàng tháng)
exec(open(os.path.join(HERE, "ap_dung_da_thuoc.py"), encoding="utf-8").read().split('if __name__ == "__main__":')[0])
loc(T, "dai-ly-thue/thue"); loc(K, "dai-ly-thue/ketoan")

for p, fname in ((T, "phap-luat-thue.json"), (K, "ke-toan.json")):
    with open(os.path.join(OUT, "dai-ly-thue", fname), "w", encoding="utf-8") as f:
        json.dump(p, f, ensure_ascii=False, indent=1)
    print(fname, {k: len(p[k]) for k in ("notes", "cards", "questions", "exercises")})
