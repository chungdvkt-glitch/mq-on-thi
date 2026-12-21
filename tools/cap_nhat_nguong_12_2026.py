# Bổ sung BẢNG NGƯỠNG (mức tiền, tỷ lệ, số ngày) cho từng sắc thuế – 21/12/2026.
# Chạy: python3 tools/cap_nhat_nguong_12_2026.py   (chạy lại nhiều lần vẫn cho cùng kết quả)
# - Tạo data/dai-ly-thue/bo-sung-thue-4.json (ghi chú ghim đầu chuyên đề, thẻ, trắc nghiệm, bài tính)
# - Sửa ghi chú/thẻ có sẵn thiếu ngưỡng; sửa nhóm bài làm thêm giờ theo Điều 26 NĐ 253/2026
import json, os, random

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
P = lambda *a: os.path.join(D, *a)
def load(*a): return json.load(open(P(*a), encoding="utf-8"))
def save(o, *a, **k):
    with open(P(*a), "w", encoding="utf-8") as f: json.dump(o, f, ensure_ascii=False, **k)

L33 = "Luật 33/2026/QH16"
TNCN, ND253 = "Luật Thuế TNCN 109/2025/QH15 (VBHN 112/VBHN-VPQH)", "NĐ 253/2026/NĐ-CP"
ND320 = "NĐ 320/2025/NĐ-CP (VBHN 74/2026/VBHN-NĐ-BTC)"
ND181 = "NĐ 181/2025/NĐ-CP (VBHN 67/2026/VBHN-NĐ-BTC)"
ND68 = "NĐ 68/2026/NĐ-CP (VBHN 25/2026/VBHN-NĐ-BTC)"
QLT, ND252 = "Luật QLT 108/2025/QH15", "NĐ 252/2026/NĐ-CP"
ND125 = "NĐ 125/2020/NĐ-CP (VBHN 27/2026/VBHN-NĐ-BTC)"

notes = []
def N(topic, title, body, ref, review=False):
    n = {"id": f"ng-n{len(notes)+1}", "topic": topic, "title": title, "body": body.strip(), "ref": ref, "pin": True}
    if review: n["review"] = True
    notes.append(n)

# ---------------- TNCN ----------------
N("tncn", "BẢNG NGƯỠNG 1 – Phần đến 20 triệu không tính thuế, chỉ tính phần VƯỢT", """
Áp dụng như nhau cho cá nhân cư trú và không cư trú.
• Trúng thưởng: 10% × phần vượt 20 triệu đồng/lần trúng (xổ số: tính trên 01 vé trong một đợt quay; trúng nhiều giải trong một cuộc chơi thì cộng lại).
• Nhận thừa kế, quà tặng (chứng khoán, phần vốn, bất động sản, tài sản phải đăng ký): 10% × phần vượt 20 triệu/lần.
• Tiền bản quyền, chuyển giao công nghệ: 5% × phần vượt 20 triệu/hợp đồng (không phụ thuộc số lần trả tiền).
• Nhượng quyền thương mại: 5% × phần vượt 20 triệu/hợp đồng.
• Chuyển nhượng tên miền ".vn", tín chỉ các-bon, biển số xe trúng đấu giá: 5% × phần vượt 20 triệu/lần.
VÍ DỤ: trúng thưởng đúng 20 triệu → thuế 0. Trúng 50 triệu → (50 − 20) × 10% = 3 triệu.
BẪY: mức cũ là 10 triệu (Luật 2007), từ 01/7/2026 là 20 triệu.
""", f"Điều 15, 16, 17, 18, 19, 25, 26, 27 {TNCN}; Điều 58–62 {ND253}")
N("tncn", "BẢNG NGƯỠNG 2 – Không có ngưỡng miễn, tính thuế từ đồng đầu tiên", """
• Đầu tư vốn (cổ tức, lợi tức, lãi cho vay): 5% trên toàn bộ. Lãi tiền gửi ngân hàng, lãi trái phiếu chính phủ được miễn.
• Chuyển nhượng phần vốn góp: 20% × (giá bán − giá mua − chi phí hợp lý); không xác định được giá mua, chi phí thì 2% × giá bán.
• Chuyển nhượng chứng khoán, tài sản số: 0,1% × giá bán từng lần, lãi hay lỗ đều nộp.
• Vàng miếng: 0,1% × giá bán; Luật giao Chính phủ quy định ngưỡng giá trị chịu thuế và thời điểm bắt đầu thu.
• Chuyển nhượng bất động sản: 2% × giá bán, trừ trường hợp được miễn.
• Tiền lương của cá nhân không cư trú: 20% trên toàn bộ, không giảm trừ gia cảnh.
""", f"Điều 3, 12, 13, 14, 19, 21 {TNCN}; Điều 52–57, 62, 64 {ND253}")
N("tncn", "BẢNG NGƯỠNG 3 – Khoản trong bảng lương không tính hoặc được miễn thuế", """
• Tiền ăn giữa ca, ăn trưa chi bằng tiền: không tính thuế đến 1,2 triệu đồng/người/tháng, phần vượt tính thuế. DN tự nấu, mua suất ăn, cấp phiếu ăn: không tính thuế, không giới hạn mức.
• Tiền thuê nhà, điện, nước DN trả thay: tính vào thu nhập theo số thực trả nhưng tối đa 15% tổng thu nhập chịu thuế tại đơn vị (chưa gồm tiền nhà). Nhà ở DN xây cho người lao động: không tính thuế.
• Trang phục khoán bằng tiền ở DN: theo mức được trừ của thuế TNDN, tức đến 5 triệu đồng/người/năm.
• Làm đêm, làm thêm giờ, tiền trả cho ngày không nghỉ phép: miễn TOÀN BỘ số tiền trả đúng điều kiện, mức của pháp luật lao động; chỉ phần trả vượt mức mới tính thuế. (Luật cũ chỉ miễn phần chênh lệch.)
• Hiếu, hỉ: theo quy chế và mức được trừ của thuế TNDN.
• Hỗ trợ chữa bệnh hiểm nghèo cho người lao động, thân nhân: tối đa bằng viện phí thực trả sau khi trừ bảo hiểm.
• Vé máy bay về phép cho người nước ngoài: mỗi năm 1 lần. Học phí cho con người nước ngoài: từ mầm non đến THPT.
""", f"Khoản 2, 4 Điều 8, Điều 26 {ND253}; điểm đ khoản 4 Điều 10 {ND320}")
N("tncn", "BẢNG NGƯỠNG 4 – Các mức được giảm trừ", """
• Bản thân: 15,5 triệu đồng/tháng = 186 triệu đồng/năm (quyết toán được tính đủ 12 tháng).
• Mỗi người phụ thuộc: 6,2 triệu đồng/tháng = 74,4 triệu đồng/năm.
• Điều kiện thu nhập của người phụ thuộc: bình quân không quá 03 triệu đồng/tháng từ mọi nguồn (con dưới 18 tuổi không xét thu nhập).
• Không có khả năng lao động: suy giảm từ 81% trở lên.
• Đăng ký người phụ thuộc: trước ngày 31/12 của năm tính thuế.
• Bảo hiểm hưu trí bổ sung + hưu trí tự nguyện + nhân thọ: tổng tối đa 03 triệu đồng/tháng, gồm cả phần DN đóng và tự đóng.
• MỚI – Chi khám chữa bệnh trong nước (danh mục BHYT chi trả): tối đa 23 triệu đồng/năm.
• MỚI – Chi giáo dục, đào tạo trong nước: tối đa 24 triệu đồng/năm.
• Bảo hiểm bắt buộc, từ thiện, nhân đạo qua tổ chức được phép: trừ theo số thực đóng có chứng từ.
Muốn trừ y tế, giáo dục, từ thiện thì cá nhân phải tự quyết toán, không ủy quyền được.
BẪY: bảo hiểm nhân thọ, hưu trí: TNCN trừ tối đa 3 triệu/tháng; TNDN được tính chi phí tối đa 5 triệu/tháng/người.
""", f"Điều 10, 11 {TNCN}; Điều 46–49, khoản 3 Điều 51 {ND253}; Điều 3 TT 87/2026/TT-BTC")
N("tncn", "BẢNG NGƯỠNG 5 – Khấu trừ, quyết toán, thời hạn", """
• Không ký HĐLĐ hoặc HĐLĐ dưới 3 tháng: trả từ 05 triệu đồng/lần trở lên → khấu trừ 10% trên toàn bộ số trả; dưới 05 triệu → không bắt buộc, chỉ khấu trừ khi cá nhân yêu cầu. Có cam kết chưa đến mức nộp thuế thì tạm chưa khấu trừ.
• HĐLĐ từ 3 tháng trở lên: khấu trừ theo biểu lũy tiến, kể cả ký ở nhiều nơi.
• Thu nhập vãng lai nơi khác bình quân không quá 15 triệu đồng/tháng, đã khấu trừ 10%: không phải quyết toán phần này, vẫn được ủy quyền.
• Số thuế còn phải nộp sau quyết toán từ 50.000 đồng trở xuống: được miễn. Số nộp thừa từ 50.000 đồng trở xuống: bù trừ kỳ sau.
• Cư trú: từ 183 ngày. Người nước ngoài làm việc tại VN dưới 183 ngày trong năm: khấu trừ theo mức không cư trú.
• Tổ chức trả lương: khai theo QUÝ, hạn ngày cuối tháng đầu quý sau.
• Quyết toán: tổ chức trả thu nhập hạn cuối tháng thứ 3; cá nhân tự quyết toán hạn cuối tháng thứ 4.
• Người nước ngoài kết thúc hợp đồng: quyết toán trước khi xuất cảnh, không quá 45 ngày từ ngày kết thúc hợp đồng.
""", f"Điều 50, 51 {ND253}; khoản 5 Điều 10, Điều 29, 32 {ND252}; Điều 22 TT 89/2026/TT-BTC")
N("tncn", "BẢNG NGƯỠNG 6 – Miễn, giảm thuế có điều kiện thời gian", """
• Bán nhà, đất ở duy nhất: miễn khi (1) chỉ có 01 nhà hoặc 01 thửa đất ở tại Việt Nam, (2) đã có quyền sở hữu, sử dụng tối thiểu 183 ngày, (3) bán toàn bộ. Nhà hình thành trong tương lai không được miễn.
• Bất động sản giữa vợ chồng, cha mẹ – con, ông bà – cháu, anh chị em ruột: miễn, không giới hạn giá trị.
• Chứng chỉ quỹ mở: nắm giữ từ đủ 02 năm được miễn khi bán.
• Lợi tức từ quỹ đầu tư chứng khoán, quỹ đầu tư BĐS: giảm 50% trong 05 năm, từ 01/7/2026 đến 30/6/2031.
• Lương của nhân lực công nghệ số chất lượng cao, nhân lực công nghệ cao thuộc diện quy định: miễn 05 năm.
• Thiên tai, hỏa hoạn, tai nạn, bệnh hiểm nghèo: giảm bằng mức thiệt hại, tối đa bằng số thuế phải nộp trong năm.
""", f"Điều 4, 5 {TNCN}; Điều 19, 40–44 {ND253}")

# ---------------- HKD ----------------
N("hkd", "BẢNG NGƯỠNG 1 – Doanh thu năm quyết định nghĩa vụ thuế", """
• Từ 01 tỷ đồng trở xuống: không chịu thuế GTGT, không nộp thuế TNCN; vẫn phải thông báo doanh thu.
• Trên 01 tỷ đến 03 tỷ: GTGT = tỷ lệ % × TOÀN BỘ doanh thu. TNCN được chọn: (a) tỷ lệ % × phần VƯỢT 1 tỷ, hoặc (b) 15% × (doanh thu − chi phí).
• Trên 03 tỷ đến 50 tỷ: TNCN = 17% × (doanh thu − chi phí).
• Trên 50 tỷ: TNCN = 20% × (doanh thu − chi phí); khai GTGT theo tháng (từ 50 tỷ trở xuống khai theo quý).
• Cho thuê bất động sản: TNCN = 5% × phần vượt 1 tỷ, không áp dụng cách tính theo thu nhập.
• Mức trừ 1 tỷ chỉ tính một lần/năm cho toàn bộ hoạt động kinh doanh, được chọn ngành nghề, địa điểm có lợi nhất. Cho thuê nhiều BĐS: tổng mức trừ của các hợp đồng thuê cũng không quá 1 tỷ/năm.
• Phương pháp doanh thu − chi phí: ổn định 02 năm liên tục.
• Giảm 30% thuế TNCN năm 2026, 2027 khi doanh thu năm không quá 10 tỷ (GTGT không giảm).
TỪ KỲ TÍNH THUẾ 2027: mức được chọn cách tính theo tỷ lệ % doanh thu nâng từ 3 tỷ lên 10 tỷ đồng.
""", f"Điều 7 {TNCN}; Điều 3, 4, 10 {ND68}; Điều 2 NĐ 398/2026/NĐ-CP; khoản 2 Điều 3 {L33}")
N("hkd", "BẢNG NGƯỠNG 2 – Tỷ lệ % trên doanh thu (GTGT | TNCN)", """
• Phân phối, cung cấp hàng hóa: 1% | 0,5%
• Dịch vụ, xây dựng không bao thầu nguyên vật liệu: 5% | 2%
• Cho thuê tài sản, đại lý bảo hiểm, xổ số, bán hàng đa cấp: TNCN 5% (GTGT theo nhóm dịch vụ 5% nếu thuộc diện chịu thuế)
• Sản xuất, vận tải, dịch vụ gắn với hàng hóa, xây dựng có bao thầu: 3% | 1,5%
• Nội dung số (trò chơi, phim, nhạc, quảng cáo số): TNCN 5%
• Hoạt động khác: 2% | 1%
NHỚ: GTGT nhân toàn bộ doanh thu, TNCN nhân phần vượt 1 tỷ.
VÍ DỤ: cửa hàng tạp hóa doanh thu 1,8 tỷ: GTGT = 1.800 × 1% = 18 triệu; TNCN = (1.800 − 1.000) × 0,5% = 4 triệu; giảm 30% còn 2,8 triệu.
""", f"Điểm b khoản 2 Điều 12 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); khoản 3, 4 Điều 7 {TNCN}")
N("hkd", "BẢNG NGƯỠNG 3 – Thời hạn và mức khác cần nhớ", """
• Doanh thu từ 1 tỷ trở xuống: thông báo doanh thu chậm nhất 31/01 năm sau.
• Mới kinh doanh trong 6 tháng đầu năm, doanh thu đến 1 tỷ: thông báo lần 1 chậm nhất 31/7, lần 2 chậm nhất 31/01 năm sau. Mới kinh doanh 6 tháng cuối năm: chậm nhất 31/01 năm sau.
• Doanh thu vượt 1 tỷ giữa năm: khai, nộp thuế từ quý phát sinh doanh thu vượt.
• Quyết toán TNCN (phương pháp doanh thu − chi phí): chậm nhất 31/3 năm sau.
• Cho thuê BĐS tự khai: 2 lần/năm (31/7 và 31/01 năm sau) hoặc 1 lần (31/01 năm sau).
• Địa điểm kinh doanh mới, thay đổi, tạm ngừng, chấm dứt địa điểm: thông báo trong 10 ngày làm việc.
• Doanh thu trên 1 tỷ: phải dùng hóa đơn điện tử; đăng ký trong 30 ngày từ ngày cuối kỳ tính thuế có doanh thu lũy kế vượt 1 tỷ.
• Khoản chi từ 05 triệu đồng/lần: phải thanh toán không dùng tiền mặt mới được trừ.
• Số thuế phải nộp từ 50.000 đồng trở xuống: được miễn.
""", f"Điều 6, 8, 9, 10 {ND68}; điểm b khoản 1 Điều 32 {ND252}".replace("điểm b khoản 1 Điều 32", "Điều 32"))

# ---------------- TNDN ----------------
N("tndn", "BẢNG NGƯỠNG 1 – Doanh thu năm quyết định thuế suất, miễn, giảm", """
Tổng doanh thu lấy theo quyết toán của kỳ tính thuế năm TRƯỚC liền kề (bán hàng + tài chính + thu nhập khác). DN mới thành lập tạm xác định theo doanh thu dự kiến.
• Từ 01 tỷ đồng trở xuống: miễn thuế.
• Trên 01 tỷ đến 03 tỷ: 15%.
• Trên 03 tỷ đến 50 tỷ: 17%.
• Trên 50 tỷ: 20%.
Mức miễn và 15%, 17% không áp dụng cho công ty con, công ty có quan hệ liên kết mà bên liên kết không đủ điều kiện; không áp dụng cho thu nhập chuyển nhượng vốn, BĐS và các khoản loại trừ khác.
• Giảm 30% số thuế phải nộp năm 2026, 2027: doanh thu của chính năm đó không quá 10 tỷ đồng.
• Dầu khí 25%–50%; tài nguyên quý hiếm 50% (40% nếu mỏ có từ 70% diện tích ở địa bàn đặc biệt khó khăn).
• DN doanh thu không quá 3 tỷ, không xác định được chi phí: nộp theo % doanh thu: hàng hóa 0,3%; sản xuất, vận tải, xây dựng có bao thầu 1,2%; dịch vụ 1,5%; cho thuê tài sản, đại lý bảo hiểm, xổ số, nội dung số 4%; khác 0,5%.
TỪ KỲ TÍNH THUẾ 2027: DN doanh thu không quá 10 tỷ được CHỌN tính theo thu nhập hoặc theo % doanh thu.
""", f"Khoản 15 Điều 4, Điều 11, khoản 4 Điều 12 {ND320}; Điều 3 NĐ 398/2026/NĐ-CP; khoản 3 Điều 1 {L33}")
N("tndn", "BẢNG NGƯỠNG 2 – Mức khống chế chi phí được trừ", """
• Thanh toán từ 05 triệu đồng/lần: phải không dùng tiền mặt. Mua nhiều lần trong một ngày của một người bán, cộng lại từ 05 triệu cũng vậy.
• Phúc lợi (hiếu hỉ, nghỉ mát, hỗ trợ học tập…): tổng không quá 01 tháng lương bình quân thực hiện trong năm (= quỹ lương năm / 12).
• Trang phục: bằng tiền tối đa 05 triệu đồng/người/năm; bằng hiện vật không khống chế nếu có hóa đơn.
• Bảo hiểm hưu trí bổ sung, tự nguyện, nhân thọ: tối đa 05 triệu đồng/tháng/người.
• Dự phòng tiền lương: tối đa 17% quỹ lương thực hiện, trích xong không được lỗ; sau 06 tháng từ khi kết thúc kỳ tính thuế chưa dùng hết phải giảm chi phí năm sau.
• Ô tô chở người từ 9 chỗ trở xuống: chỉ khấu hao phần nguyên giá đến 1,6 tỷ đồng/xe.
• Tạm dừng TSCĐ vẫn được khấu hao: theo mùa vụ dưới 09 tháng; sửa chữa, di dời, bảo trì dưới 12 tháng.
• Công cụ dụng cụ, sửa chữa TSCĐ đi thuê, mua giấy phép, nhãn hiệu không phải TSCĐ: phân bổ tối đa 03 năm.
• Chi nghiên cứu và phát triển: được trừ tối đa 200% chi phí thực tế.
• Lãi vay cá nhân, tổ chức không phải TCTD: theo mức trần của Bộ luật Dân sự (20%/năm).
• Thuê quản lý casino, trò chơi có thưởng: tối đa 4% doanh thu. Thu hồi chi phí dầu khí khi hợp đồng không quy định: tối đa 35%.
""", f"Điều 9, 10 {ND320}; khoản 1 Điều 468 Bộ luật Dân sự 2015")
N("tndn", "BẢNG NGƯỠNG 3 – Miễn, giảm thuế theo tỷ lệ và số năm", """
• HKD chuyển lên DN (thuộc diện 15%, 17%): miễn 02 năm liên tục từ khi có thu nhập chịu thuế; HKD phải hoạt động liên tục ít nhất 12 tháng.
• Hợp đồng nghiên cứu khoa học, sản phẩm công nghệ mới lần đầu tại VN, sản phẩm sản xuất thử nghiệm: miễn tối đa 03 năm.
• DN dùng lao động khuyết tật, sau cai nghiện, nhiễm HIV: từ 30% số lao động và từ 20 lao động bình quân năm trở lên.
• Chế biến nông, thủy sản hưởng ưu đãi: nguyên liệu nông, thủy sản từ 30% giá thành trở lên.
• DN dùng nhiều lao động nữ (sản xuất, xây dựng, vận tải): 10–100 lao động nữ và chiếm trên 50%, hoặc trên 100 lao động nữ và chiếm trên 30% → giảm thuế bằng số chi thêm cho lao động nữ.
• Xã hội hóa: phần thu nhập không chia tối thiểu 25% thu nhập tính thuế.
TỪ 01/01/2027: DN nhỏ và vừa được miễn 03 năm từ khi cấp Giấy CNĐKDN lần đầu; DN dùng nhiều lao động khuyết tật, dân tộc thiểu số được giảm thuế bằng số chi thêm; miễn thuế thu nhập từ cung cấp suất ăn cho trường học, bệnh viện.
""", f"Điều 4, 21 {ND320}; Điều 1 {L33}")
N("tndn", "BẢNG NGƯỠNG 4 – Ưu đãi thuế suất và thời gian", """
• 10% trong 15 năm (dự án đầu tư mới thuộc ngành, địa bàn khoản 1 Điều 19): miễn 4 năm, giảm 50% 9 năm.
• 10% trong 25 năm (công nghệ chiến lược, công nghệ cao nhóm 1): miễn 4 năm, giảm 50% 9 năm.
• 10% suốt thời gian hoạt động: xã hội hóa và một số lĩnh vực khoản 2 Điều 19. Ngành điểm l khoản 2 Điều 18 không ở địa bàn ưu đãi: 15% suốt thời gian hoạt động.
• 17% trong 10 năm (khoản 4 Điều 19): miễn 2 năm, giảm 50% 4 năm.
• Bắt đầu tính miễn, giảm: năm đầu có thu nhập chịu thuế; 3 năm đầu có doanh thu mà chưa có thu nhập thì tính từ năm thứ 4.
• Đầu tư mở rộng được ưu đãi khi đạt 1 trong 3: nguyên giá TSCĐ tăng từ 40 tỷ (ngành ưu đãi) hoặc từ 20 tỷ (địa bàn ưu đãi); tỷ trọng nguyên giá tăng từ 20%; công suất tăng từ 20%.
• Dự án lớn: vốn từ 12.000 tỷ, giải ngân không quá 5 năm.
""", f"Điều 18, 19, 20 {ND320}")
N("tndn", "BẢNG NGƯỠNG 5 – Lỗ, quỹ KH&CN, tạm nộp, giao dịch liên kết", """
• Chuyển lỗ: toàn bộ và liên tục, không quá 05 năm từ năm sau năm phát sinh lỗ.
• Quỹ KH&CN: trích tối đa 20% thu nhập tính thuế; trong 05 năm không dùng, dùng không hết 70% hoặc sai mục đích thì nộp lại thuế và lãi (lãi phần không dùng hết tính 02 năm).
• Chênh lệch đánh giá lại quyền sử dụng đất đem góp vốn: phân bổ vào thu nhập tối đa 10 năm.
• Tạm nộp quý: hạn ngày cuối tháng đầu quý sau; tổng 4 quý không thấp hơn 80% số quyết toán năm, thiếu thì tính chậm nộp từ sau hạn tạm nộp quý 4.
• BĐS thu tiền theo tiến độ, chưa xác định được chi phí: tạm nộp 1% số tiền thu.
• Quyết toán năm: hạn ngày cuối tháng thứ 3 từ khi kết thúc năm; giải thể: 45 ngày.
• Giao dịch liên kết (NĐ 255/2026): quan hệ liên kết khi nắm từ 25% vốn góp, hoặc là cổ đông lớn nhất nắm từ 10% cổ phần…; lãi vay được trừ tối đa 30% EBITDA; ngưỡng doanh thu để xét miễn lập Hồ sơ xác định giá nâng lên dưới 500 tỷ đồng (kèm điều kiện khác); nộp Hồ sơ trong 30 ngày làm việc khi cơ quan thuế yêu cầu, gia hạn 1 lần 15 ngày làm việc.
""", f"Điều 3, 7, 17, 22 {ND320}; Điều 17 Luật 67/2025/QH15; Điều 10, 24 {ND252}; NĐ 255/2026/NĐ-CP", review=True)

# ---------------- GTGT ----------------
N("gtgt", "BẢNG NGƯỠNG 1 – Các mức tiền", """
• 01 tỷ đồng/năm: DN từ 1 tỷ trở lên nộp theo phương pháp khấu trừ; dưới 1 tỷ nộp trực tiếp hoặc tự nguyện đăng ký khấu trừ. HKD từ 1 tỷ trở xuống không chịu thuế.
• 05 triệu đồng/lần (đã gồm thuế GTGT): từ mức này phải có chứng từ thanh toán không dùng tiền mặt mới được khấu trừ. Mua nhiều lần trong ngày của một người bán, cộng lại từ 5 triệu cũng áp dụng.
• 1,6 tỷ đồng/xe (chưa thuế): ô tô từ 9 chỗ trở xuống chỉ được khấu trừ thuế ứng với phần trị giá đến 1,6 tỷ (trừ xe kinh doanh vận tải, du lịch, khách sạn, xe mẫu, lái thử).
• 300 triệu đồng: số thuế đầu vào chưa khấu trừ hết tối thiểu để hoàn (xuất khẩu, dự án đầu tư, hàng chịu thuế 5%).
• 10% doanh thu xuất khẩu của kỳ hoàn: mức hoàn tối đa cho hàng xuất khẩu, phần vượt chuyển kỳ sau.
• 50 tỷ đồng: doanh thu năm trước trên 50 tỷ khai tháng; từ 50 tỷ trở xuống được chọn khai quý.
• Từ 50% vốn: công trình công cộng, văn hóa… có vốn dân góp, viện trợ nhân đạo chiếm từ 50% mới thuộc diện không chịu thuế.
VÍ DỤ: mua ô tô 5 chỗ giá chưa thuế 2 tỷ, thuế 10% là 200 triệu → chỉ khấu trừ 160 triệu.
""", f"Khoản 6 Điều 4, Điều 21, 24, 26, 29–31 {ND181}; Điều 12, 15 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); Điều 19 TT 89/2026/TT-BTC")
N("gtgt", "BẢNG NGƯỠNG 2 – Các mốc thời gian", """
• Phương pháp tính thuế: ổn định 02 năm liên tục. Doanh thu xét ngưỡng 1 tỷ: tháng 11 năm trước đến tháng 10 năm nay, hoặc quý 4 năm trước đến quý 3 năm nay.
• Kỳ khai (tháng/quý): ổn định trọn năm dương lịch; muốn chuyển từ tháng sang quý gửi văn bản chậm nhất 31/01.
• Hoàn thuế hàng chịu 5%: sau 12 tháng hoặc 04 quý liên tục.
• Hoàn thuế dự án đầu tư: nộp hồ sơ trong 01 năm từ ngày dự án, giai đoạn, hạng mục hoàn thành.
• Điện, nước, viễn thông theo kỳ: thời điểm xác định thuế chậm nhất ngày 07 tháng sau, hoặc 07 ngày từ khi kết thúc kỳ quy ước. Cước kết nối viễn thông: không quá 02 tháng.
• Khai sót đầu vào: khai bổ sung trước khi có quyết định kiểm tra, thanh tra, trong 05 năm.
• Hạn nộp tờ khai: tháng – ngày 20 tháng sau; quý – ngày cuối tháng đầu quý sau.
• Thuế suất 8% (NQ 204/2025): hết ngày 31/12/2026. Đến 21/12/2026 chưa thấy văn bản gia hạn, từ 01/01/2027 trở về 10%.
""", f"Điều 16, 21, 30, 31 {ND181}; Điều 14, 15 Luật Thuế GTGT; khoản 5 Điều 12 {QLT}; Điều 10 {ND252}; Điều 19 TT 89/2026/TT-BTC; NQ 204/2025/QH15")

# ---------------- QLT ----------------
N("qlt", "BẢNG NGƯỠNG 1 – Thời hạn thủ tục đăng ký, khai, gia hạn", """
• Đăng ký thuế lần đầu; thay đổi thông tin; nộp hồ sơ chấm dứt mã số thuế: 10 ngày làm việc.
• Cá nhân đổi thông tin nhân thân: 20 ngày làm việc (xã miền núi, biên giới, hải đảo 30 ngày).
• Tạm ngừng kinh doanh, hoạt động trở lại sớm: báo trước ít nhất 01 ngày làm việc.
• Khai lần phát sinh: 10 ngày; tháng: ngày 20; quý: cuối tháng đầu quý sau; quyết toán năm: cuối tháng thứ 3; cá nhân tự quyết toán TNCN: cuối tháng thứ 4; giải thể: 45 ngày; dầu thô: 35 ngày từ ngày xuất bán.
• Gia hạn NỘP HỒ SƠ: không quá 30 ngày (khai tháng, quý, năm, lần phát sinh); không quá 60 ngày (quyết toán).
• Gia hạn NỘP THUẾ: 02 năm (bất khả kháng); 01 năm (phải di dời cơ sở).
• Lệ phí trước bạ, TNCN từ BĐS, thừa kế, quà tặng do cơ quan thuế thông báo: nộp trong 30 ngày từ ngày ban hành thông báo.
• Khai bổ sung: 05 năm từ ngày hết hạn nộp hồ sơ.
""", f"Khoản 4, 5 Điều 12 {QLT}; Điều 6, 10, 21, 25 {ND252}")
N("qlt", "BẢNG NGƯỠNG 2 – Nợ thuế, cưỡng chế, xuất cảnh", """
• Tiền chậm nộp: 0,03%/ngày.
• Quá hạn 30 ngày chưa nộp: cơ quan thuế gửi thông báo nợ.
• Nợ quá 90 ngày: bị cưỡng chế, công khai thông tin.
• Chưa cưỡng chế khi tổng nợ thuộc diện cưỡng chế không quá 3 triệu đồng (tổ chức), 1 triệu đồng (hộ, cá nhân).
• Nộp dần nợ: tối đa 12 tháng, phải có bảo lãnh của tổ chức tín dụng.
• Khấu trừ lương để cưỡng chế: 10%–30% tiền lương tháng; thu nhập khác không quá 50%.
• Đang bị ngừng hóa đơn mà xin dùng từng lần: nộp ngay ít nhất 18% giá trị thanh toán trên hóa đơn.
• Tạm hoãn xuất cảnh: cá nhân, chủ HKD nợ từ 50 triệu và quá hạn từ 120 ngày; người đại diện, chủ sở hữu hưởng lợi của DN, HTX nợ từ 500 triệu và quá hạn từ 120 ngày; không hoạt động tại địa chỉ đăng ký quá 120 ngày từ khi có thông báo. Báo trước 30 ngày.
• Người nước ngoài, người ra nước ngoài định cư: còn nợ quá hạn là bị tạm hoãn, không có ngưỡng tiền.
• Xóa nợ: nợ quá 10 năm, đã cưỡng chế hết biện pháp mà không thu được.
""", f"Điều 16, 21, 48 {QLT}; Điều 4, 28, 65, 67, 69 {ND252}")
N("qlt", "BẢNG NGƯỠNG 3 – Hoàn thuế, kiểm tra, thời hiệu, miễn số nhỏ", """
• Tiếp nhận hồ sơ hoàn: 03 ngày làm việc. Hoàn trước: quyết định trong 06 ngày làm việc. Kiểm tra trước: 10 ngày làm việc từ khi có kết luận, quyết định xử lý.
• Hồ sơ miễn, giảm do cơ quan thuế quyết định: 30 ngày làm việc.
• Kiểm tra tại trụ sở theo kế hoạch, chuyên đề: không quá 01 lần/năm; thời hạn 20 ngày, gia hạn 1 lần 20 ngày (có giao dịch liên kết: 40 + 40 ngày).
• Kiểm tra sau hoàn: trong 05 năm từ quyết định hoàn.
• Thời hiệu xử phạt: thủ tục thuế, hóa đơn 02 năm; khai sai thiếu thuế, trốn thuế 05 năm. Truy thu thuế: 10 năm trở về trước; không đăng ký thuế thì truy thu toàn bộ thời gian.
• Tiền nộp thừa quá 10 năm không đề nghị xử lý: không được hoàn trả.
• Miễn thuế khi số phải nộp từ 50.000 đồng trở xuống: quyết toán TNCN tiền lương; HKD; thuế đất phi nông nghiệp của hộ, cá nhân.
""", f"Điều 15, 22, 44 {QLT}; Điều 29, 31, 32, 33 {ND252}; Điều 8 {ND125}")
N("qlt", "BẢNG NGƯỠNG 4 – Mức phạt chậm nộp hồ sơ khai thuế", """
Mức dưới đây áp dụng cho TỔ CHỨC; cá nhân, hộ kinh doanh bằng một nửa.
• 1–5 ngày, có tình tiết giảm nhẹ: cảnh cáo.
• 1–30 ngày: 2–5 triệu đồng.
• 31–60 ngày: 5–8 triệu.
• 61–90 ngày, hoặc từ 91 ngày nhưng không phát sinh thuế phải nộp: 8–15 triệu.
• Trên 90 ngày, có phát sinh thuế và đã tự nộp đủ thuế, tiền chậm nộp trước khi bị kiểm tra, lập biên bản: 15–25 triệu.
• Trên 90 ngày, có phát sinh thuế mà chưa nộp: xử lý về hành vi trốn thuế.
Chậm đăng ký thuế: 1–30 ngày 1–2 triệu; 31–90 ngày 3–6 triệu; từ 91 ngày 6–10 triệu.
Khai sai thiếu thuế: phạt 20% số thiếu. Luật 108/2025 thêm mức 10% cho trường hợp tại điểm a khoản 3 Điều 45 (hải quan).
Trốn thuế: phạt 1–3 lần số thuế trốn. (Các mức % và số lần này không chia đôi cho cá nhân.)
Mức phạt cụ thể = trung bình của khung; mỗi tình tiết tăng nặng, giảm nhẹ cộng, trừ 10% mức trung bình.
""", f"Điều 5, 7, 10, 13, 16, 17 {ND125}; Điều 44, 45 {QLT}")
N("qlt", "BẢNG NGƯỠNG 5 – Đại lý thuế và đánh giá năng lực", """
• Đại lý thuế: ít nhất 02 người đủ tiêu chuẩn, làm việc toàn thời gian. Làm thêm dịch vụ kế toán: ít nhất 01 người có chứng chỉ kế toán viên.
• Người nước ngoài: được phép cư trú tại VN từ 12 tháng.
• Bằng đại học ngành khác: các môn kinh tế, tài chính, kế toán, thuế… chiếm từ 7% tổng số tiết/tín chỉ.
• Thông báo kỳ đánh giá trước ít nhất 45 ngày; đăng danh sách trước 15 ngày; công bố kết quả trong 30 ngày; phúc khảo trong 15 ngày từ khi công bố.
• Môn đạt được bảo lưu 36 tháng.
• Cập nhật kiến thức: tối thiểu 24 giờ/năm, không quá 4 giờ/buổi và 8 giờ/ngày.
""", f"Điều 4, 8, 12 TT 109/2026/TT-BTC; Điều 64 {ND252}; Điều 40, 51 {QLT}")

# ---------------- HÓA ĐƠN ----------------
N("hoadon", "BẢNG NGƯỠNG 1 – Hạn lập và gửi hóa đơn", """
• Xuất khẩu: chậm nhất ngày làm việc tiếp theo từ ngày thông quan.
• Bán hàng, dịch vụ số lượng lớn, thường xuyên cần đối soát: chậm nhất ngày 07 tháng sau, hoặc 07 ngày từ khi kết thúc kỳ quy ước.
• Viễn thông, CNTT phải đối soát kết nối giữa các nhà mạng: không quá 02 tháng từ tháng phát sinh cước.
• Vận tải hàng không, bảo hiểm qua đại lý: chậm nhất ngày 10 tháng sau.
• Vé máy bay xuất qua website: không quá 05 ngày từ ngày xuất chứng từ.
• Thu phí đường bộ không dừng lập gộp theo tháng: chậm nhất ngày cuối tháng.
• Casino, trò chơi có thưởng: chậm nhất 01 ngày từ khi kết thúc ngày xác định doanh thu.
• Bán ban đêm mà không có phần mềm lập tự động: ngày làm việc tiếp theo.
• Ký số khác ngày lập; gửi dữ liệu hóa đơn không mã: chậm nhất ngày làm việc tiếp theo.
• Khắc phục sự cố: hệ thống thuế hoạt động lại – chuyển dữ liệu trong 02 ngày làm việc; hạ tầng của người bán – lập, gửi trong 03 ngày làm việc.
• HKD doanh thu trên 01 tỷ đồng/năm: bắt buộc hóa đơn điện tử.
""", "Điều 6, 9, 14, 16 NĐ 254/2026/NĐ-CP; khoản 5 Điều 8 " + ND68)
N("hoadon", "BẢNG NGƯỠNG 2 – Mức phạt lập hóa đơn khi bán hàng", """
Mức áp dụng cho TỔ CHỨC; cá nhân, hộ kinh doanh bằng một nửa.
Số hóa đơn: lập SAI THỜI ĐIỂM | KHÔNG LẬP
• 1 số: 0,5–1,5 triệu | 1–2 triệu
• 2 đến dưới 10 số: 2–5 triệu | 2–10 triệu
• 10 đến dưới 20 số: 5–15 triệu | 10–30 triệu
• 20 đến dưới 50 số: 15–30 triệu | 30–50 triệu
• 50 đến dưới 100 số: 30–50 triệu | 60–80 triệu (từ 50 số)
• Từ 100 số: 50–70 triệu | 60–80 triệu
Hàng khuyến mại, biếu tặng, tiêu dùng nội bộ: khung nhẹ hơn (1 số chỉ cảnh cáo).
• Cho, bán hóa đơn; dùng hóa đơn không hợp pháp: 20–50 triệu.
• Chuyển dữ liệu hóa đơn chậm 1–5 ngày làm việc: 2–5 triệu; 6–10 ngày: 5–8 triệu; từ 11 ngày: 10–20 triệu.
• Thời hiệu xử phạt về hóa đơn: 02 năm.
""", f"Điều 7, 8, 22, 24, 28, 30 {ND125} (sđ NĐ 310/2025/NĐ-CP, hiệu lực 16/01/2026)")

# ---------------- NTNN ----------------
N("ntnn", "BẢNG NGƯỠNG – Đủ tỷ lệ % thuế nhà thầu", """
THUẾ TNDN trên doanh thu tính thuế:
• Hàng hóa (kể cả xuất nhập khẩu tại chỗ, Incoterms): 1%
• Dịch vụ: 5%; quản lý nhà hàng, khách sạn, casino: 10%
• Dịch vụ kèm hàng hóa không tách được giá trị: 2%
• Tiền bản quyền: 10%
• Lãi tiền vay: 5%
• Thuê máy bay, tàu biển: 2%; thuê giàn khoan, máy móc, phương tiện khác: 5%
• Chuyển nhượng chứng khoán, tái bảo hiểm ra nước ngoài: 0,1%
• Chuyển nhượng vốn: 2%; tài chính phái sinh: 2%
• Xây dựng, vận tải, hoạt động khác: 2%
THUẾ GTGT trên doanh thu: dịch vụ, xây dựng không bao thầu 5%; sản xuất, vận tải, dịch vụ gắn hàng hóa, xây dựng có bao thầu 3%; khác 2%.
THỜI HẠN: khai theo lần phát sinh trong 10 ngày; trả nhiều lần trong tháng được khai theo tháng (ngày 20 tháng sau).
MỚI: chuyển nhượng vốn của DN nước ngoài tính 2% trên doanh thu, không còn 20% trên lãi.
""", f"Khoản 3 Điều 12 {ND320}; Điều 7 TT 20/2026/TT-BTC; Điều 12 Luật Thuế GTGT; Điều 10 {ND252}")

# ---------------- KHÁC ----------------
N("khac", "BẢNG NGƯỠNG 1 – Thuế suất TTĐB năm 2026 và 2027", """
• Rượu từ 20 độ: 65% (2026) → 70% (2027), tăng 5 điểm mỗi năm đến 90% (2031).
• Rượu dưới 20 độ: 35% → 40% (2027), đến 60% (2031).
• Bia: 65% → 70% (2027), đến 90% (2031).
• Thuốc lá: 75%, cộng mức tuyệt đối theo lộ trình.
• Nước giải khát có đường trên 5g/100ml: 8% từ 01/01/2027, 10% từ 01/01/2028.
• Ô tô đến 9 chỗ theo dung tích xi lanh: ≤1.500 cm³ 35%; đến 2.000 40%; đến 2.500 50%; đến 3.000 60%; đến 4.000 90%; đến 5.000 110%; đến 6.000 130%; trên 6.000 150%. Ô tô 10–<16 chỗ: 15%; 16–<24 chỗ: 10%.
• Xe chạy pin đến 9 chỗ 3%; 10–<16 chỗ 2%; 16–<24 chỗ 1% (đến hết 2030). Xe hybrid đủ điều kiện (xăng không quá 70% năng lượng): bằng 70% mức xe xăng.
• Mô tô trên 125 cm³: 20%. Điều hòa trên 24.000 đến 90.000 BTU: 10%.
• Xăng 10%; E5 8%; E10 7%. Du thuyền, máy bay 30%. Bài lá 40%; vàng mã 70%.
• Vũ trường 40%; mát-xa, karaoke 30%; casino 35%; đặt cược 30%; golf 20%; xổ số 15%.
• Giảm thuế do thiên tai, tai nạn: tối đa 30% số thuế của năm thiệt hại.
""", "Điều 2, 8, 10 Luật Thuế TTĐB 66/2025/QH15 (VBHN 111/VBHN-VPQH)")
N("khac", "BẢNG NGƯỠNG 2 – Thuế BVMT, tài nguyên, lệ phí môn bài", """
THUẾ BVMT xăng dầu (đồng/lít, mỡ nhờn đồng/kg): năm 2026 | từ 01/01/2027
• Xăng (trừ etanol): 2.000 | 4.000
• Nhiên liệu bay: 1.500 | 3.000
• Dầu diesel: 1.000 | 2.000
• Dầu hỏa: 600 | 1.000
• Dầu mazut, dầu nhờn, mỡ nhờn: 1.000 | 2.000
• Khung của Luật: túi ni lông 30.000–50.000 đồng/kg; than 10.000–50.000 đồng/tấn (than antraxit 20.000–50.000, than khác 10.000–30.000); HCFC 1.000–5.000 đồng/kg.
Đề thi thường cho sẵn mức thuế trong đề; mức 2027 có thể được điều chỉnh, cần xem lại trước kỳ thi.
THUẾ TÀI NGUYÊN: khai thác thủ công, phân tán, sản lượng dự kiến dưới 200 triệu đồng/năm thì khoán sản lượng. Khung thuế suất: vàng 9–25%; than 4–20%; đất san lấp 3–10%; đá, cát, sỏi 5–15%; nước mặt 1–3%; nước dưới đất 3–8%; dầu thô 6–40%. Hải sản tự nhiên: miễn.
LỆ PHÍ MÔN BÀI: bỏ từ 01/01/2026.
""", "NQ 109/2025/UBTVQH15; NQ 579/2018/UBTVQH14; Điều 8 Luật Thuế BVMT 57/2010/QH12; Điều 5, 7, 9 Luật Thuế tài nguyên (VBHN 23/VBHN-VPQH); khoản 7 Điều 10 NQ 198/2025/QH15", review=True)

# ================= THẺ GHI NHỚ =================
R1 = f"Điều 15–19 {TNCN}"
cards_src = [
 ("tncn","Trúng thưởng bao nhiêu thì phải nộp thuế TNCN?","Phần vượt trên 20 triệu đồng/lần trúng, thuế suất 10%. Đúng 20 triệu thì không nộp.",R1),
 ("tncn","Những khoản thu nhập nào chỉ tính thuế trên phần vượt 20 triệu?","Trúng thưởng, thừa kế, quà tặng (10%); bản quyền, nhượng quyền thương mại, tên miền .vn, tín chỉ các-bon, biển số đấu giá (5%).",R1),
 ("tncn","Bản quyền: ngưỡng 20 triệu tính theo lần trả tiền hay theo hợp đồng?","Theo từng hợp đồng, không phụ thuộc số lần trả tiền.",f"Điều 59 {ND253}"),
 ("tncn","Tiền ăn trưa chi bằng tiền được miễn tính thuế TNCN đến mức nào?","1,2 triệu đồng/người/tháng. DN tự nấu, mua suất ăn, cấp phiếu ăn thì không giới hạn.",f"Điểm g khoản 2 Điều 8 {ND253}"),
 ("tncn","Tiền thuê nhà DN trả thay tính vào thu nhập chịu thuế tối đa bao nhiêu?","15% tổng thu nhập chịu thuế tại đơn vị (chưa gồm tiền nhà, điện, nước).",f"Điểm h khoản 2 Điều 8 {ND253}"),
 ("tncn","Mức giảm trừ chi y tế và giáo dục trong năm?","Y tế tối đa 23 triệu đồng/năm; giáo dục, đào tạo tối đa 24 triệu đồng/năm.",f"Khoản 2 Điều 49 {ND253}"),
 ("tncn","Hưu trí tự nguyện, bổ sung, nhân thọ được trừ khi tính TNCN tối đa bao nhiêu?","Tổng 3 triệu đồng/tháng, gồm cả phần DN đóng và tự đóng (TNDN: 5 triệu/tháng/người).",f"Điểm a khoản 2 Điều 46 {ND253}"),
 ("tncn","Người phụ thuộc được có thu nhập tối đa bao nhiêu?","Bình quân không quá 3 triệu đồng/tháng trong năm.","Điều 3 TT 87/2026/TT-BTC"),
 ("tncn","Thu nhập vãng lai bao nhiêu thì không phải quyết toán?","Bình quân không quá 15 triệu đồng/tháng và đã khấu trừ 10%.",f"Điểm b khoản 1 Điều 51 {ND253}"),
 ("tncn","Bán nhà duy nhất được miễn thuế khi sở hữu tối thiểu bao lâu?","183 ngày tính đến thời điểm chuyển nhượng, và phải bán toàn bộ.",f"Khoản 2 Điều 19 {ND253}"),
 ("tncn","Chứng chỉ quỹ mở giữ bao lâu thì bán được miễn thuế?","Từ đủ 02 năm kể từ ngày mua.",f"Điều 43 {ND253}"),
 ("tncn","Số thuế TNCN phải nộp thêm sau quyết toán bao nhiêu thì được miễn?","Từ 50.000 đồng trở xuống.",f"Điều 32 {ND252}"),
 ("hkd","Ba mốc doanh thu của HKD và thuế suất TNCN trên thu nhập?","Trên 1 đến 3 tỷ: 15%; trên 3 đến 50 tỷ: 17%; trên 50 tỷ: 20%.",f"Khoản 2 Điều 7 {TNCN}"),
 ("hkd","HKD tính GTGT và TNCN theo tỷ lệ: phần doanh thu nào?","GTGT: toàn bộ doanh thu. TNCN: phần vượt 1 tỷ đồng.",f"Điều 3, 4 {ND68}"),
 ("hkd","Từ kỳ tính thuế 2027, HKD doanh thu đến bao nhiêu được chọn nộp TNCN theo % doanh thu?","Đến 10 tỷ đồng (trước đó là 3 tỷ).",f"Khoản 2 Điều 3 {L33}"),
 ("hkd","HKD doanh thu từ 1 tỷ trở xuống phải thông báo doanh thu khi nào?","Chậm nhất 31/01 năm sau.",f"Khoản 1 Điều 8 {ND68}"),
 ("tndn","Bốn mức thuế suất TNDN theo doanh thu năm?","Đến 1 tỷ: miễn; trên 1 đến 3 tỷ: 15%; trên 3 đến 50 tỷ: 17%; trên 50 tỷ: 20%.",f"Khoản 15 Điều 4, Điều 11 {ND320}"),
 ("tndn","Doanh thu để xác định thuế suất 15%, 17% lấy của năm nào?","Kỳ tính thuế năm trước liền kề (theo phụ lục KQKD kèm quyết toán).",f"Khoản 4 Điều 11 {ND320}"),
 ("tndn","Chi trang phục cho người lao động được trừ tối đa bao nhiêu?","Bằng tiền: 5 triệu đồng/người/năm. Bằng hiện vật: không khống chế, phải có hóa đơn.",f"Khoản 4 Điều 10 {ND320}"),
 ("tndn","HKD chuyển lên doanh nghiệp được miễn thuế TNDN bao lâu?","02 năm liên tục từ khi có thu nhập chịu thuế; HKD phải hoạt động liên tục ít nhất 12 tháng.",f"Khoản 4 Điều 21 {ND320}"),
 ("tndn","Từ 01/01/2027, DN nhỏ và vừa mới thành lập được miễn thuế TNDN mấy năm?","03 năm kể từ khi được cấp Giấy chứng nhận đăng ký doanh nghiệp lần đầu.",f"Khoản 1 Điều 1 {L33}"),
 ("tndn","Tỷ lệ lao động khuyết tật để DN được miễn thuế (kỳ 2026)?","Từ 30% số lao động và từ 20 lao động bình quân năm trở lên.",f"Khoản 5 Điều 4 {ND320}"),
 ("gtgt","Bốn con số của hoàn thuế GTGT?","300 triệu (mức tối thiểu); 10% doanh thu xuất khẩu (mức tối đa); 12 tháng/4 quý (hàng 5%); 1 năm (nộp hồ sơ dự án hoàn thành).","Điều 15 Luật Thuế GTGT (VBHN 114/VBHN-VPQH)"),
 ("gtgt","Phương pháp tính thuế GTGT phải ổn định bao lâu?","02 năm liên tục.",f"Khoản 1 Điều 21 {ND181}"),
 ("gtgt","Muốn chuyển khai GTGT từ tháng sang quý phải gửi văn bản khi nào?","Chậm nhất 31/01 của năm bắt đầu khai quý.","Điều 19 TT 89/2026/TT-BTC"),
 ("qlt","Ngưỡng nợ thuế bị tạm hoãn xuất cảnh?","Cá nhân, chủ HKD: từ 50 triệu; đại diện DN, HTX: từ 500 triệu; đều quá hạn từ 120 ngày.",f"Khoản 1 Điều 28 {ND252}"),
 ("qlt","Thời hiệu xử phạt vi phạm về thuế?","Thủ tục thuế, hóa đơn: 2 năm. Khai sai thiếu thuế, trốn thuế: 5 năm.",f"Khoản 7 Điều 44 {QLT}; Điều 8 {ND125}"),
 ("qlt","Thời hạn kiểm tra thuế tại trụ sở?","20 ngày, gia hạn 1 lần 20 ngày; có giao dịch liên kết: 40 ngày, gia hạn 40 ngày.",f"Điều 22 {QLT}"),
 ("qlt","Gia hạn nộp hồ sơ khai thuế tối đa bao lâu?","30 ngày (tháng, quý, năm, lần phát sinh); 60 ngày (quyết toán).",f"Khoản 4 Điều 12 {QLT}"),
 ("qlt","Phạt tổ chức nộp chậm hồ sơ khai thuế 1–30 ngày?","2–5 triệu đồng (cá nhân, HKD bằng một nửa).",f"Điều 7, 13 {ND125}"),
 ("qlt","Thời hạn quyết định hoàn thuế trước?","06 ngày làm việc kể từ ngày thông báo tiếp nhận hồ sơ.",f"Điều 31 {ND252}"),
 ("hoadon","Hạn gửi dữ liệu hóa đơn không mã cho cơ quan thuế?","Chậm nhất ngày làm việc tiếp theo kể từ thời điểm lập hóa đơn.","Điều 16 NĐ 254/2026/NĐ-CP"),
 ("hoadon","Bảo hiểm qua đại lý, vận tải hàng không lập hóa đơn chậm nhất ngày nào?","Ngày 10 của tháng sau tháng phát sinh.","Khoản 4 Điều 9 NĐ 254/2026/NĐ-CP"),
 ("ntnn","Tỷ lệ TNDN nhà thầu: quản lý khách sạn, casino?","10% (dịch vụ thông thường 5%).",f"Khoản 3 Điều 12 {ND320}"),
 ("ntnn","DN nước ngoài chuyển nhượng vốn tại VN nộp thuế TNDN thế nào?","2% trên doanh thu tính thuế.",f"Khoản 3 Điều 12 {ND320}"),
 ("khac","Thuế suất TTĐB của bia và rượu từ 20 độ năm 2026, 2027?","Đều 65% năm 2026, 70% năm 2027.","Điều 8 Luật Thuế TTĐB (VBHN 111/VBHN-VPQH)"),
 ("khac","Nước giải khát có đường chịu TTĐB từ khi nào, mức nào?","Trên 5g đường/100ml: 8% từ 01/01/2027, 10% từ 01/01/2028.","Điều 8 Luật Thuế TTĐB (VBHN 111/VBHN-VPQH)"),
 ("khac","Lệ phí môn bài hiện nay?","Đã bỏ từ 01/01/2026.","Khoản 7 Điều 10 NQ 198/2025/QH15"),
 ("khac","Ô tô chở người đến 9 chỗ dung tích trên 1.500 đến 2.000 cm³ chịu TTĐB bao nhiêu?","40% (từ 1.500 cm³ trở xuống: 35%).","Điều 8 Luật Thuế TTĐB (VBHN 111/VBHN-VPQH)"),
]
cards = [{"id": f"ng-c{i}", "topic": t, "front": f, "back": b, "ref": r} for i, (t, f, b, r) in enumerate(cards_src, 1)]

# ================= TRẮC NGHIỆM (phương án đúng viết đầu, script tự xáo) =================
Q = [
 ("tncn","Cá nhân trúng thưởng khuyến mại một xe máy trị giá 45 triệu đồng (tháng 10/2026). Thuế TNCN phải nộp là:",["2,5 triệu đồng","4,5 triệu đồng","3,5 triệu đồng","0 đồng"],"(45 − 20) × 10% = 2,5 triệu. Mức 3,5 triệu là tính theo ngưỡng cũ 10 triệu.",f"Điều 15 {TNCN}; Điều 58 {ND253}"),
 ("tncn","Tháng 11/2026, một người trúng xổ số 20 triệu đồng trên một vé. Thuế TNCN phải khấu trừ:",["0 đồng, vì không vượt trên 20 triệu","2 triệu đồng","1 triệu đồng","0,5 triệu đồng"],"Chỉ tính thuế trên phần VƯỢT 20 triệu; đúng 20 triệu thì không có phần vượt.",f"Điểm b khoản 4 Điều 58 {ND253}"),
 ("tncn","Tác giả nhận tiền bản quyền theo một hợp đồng 90 triệu đồng, trả làm 3 lần, mỗi lần 30 triệu. Thu nhập tính thuế của cả hợp đồng là:",["70 triệu đồng","30 triệu đồng","90 triệu đồng","60 triệu đồng"],"Ngưỡng 20 triệu tính theo hợp đồng, trừ một lần: 90 − 20 = 70 triệu (không trừ 20 triệu cho từng lần trả).",f"Điều 16 {TNCN}; Điều 59 {ND253}"),
 ("tncn","Khoản thu nhập nào KHÔNG có ngưỡng miễn 20 triệu đồng?",["Cổ tức nhận bằng tiền","Trúng thưởng","Nhận quà tặng là ô tô","Nhượng quyền thương mại"],"Cổ tức thuộc đầu tư vốn, chịu 5% trên toàn bộ số nhận được.",f"Điều 12, 15, 17, 18 {TNCN}"),
 ("tncn","Công ty chi tiền ăn trưa bằng tiền 1,5 triệu đồng/người/tháng (tháng 9/2026). Phần tính vào thu nhập chịu thuế TNCN là:",["0,3 triệu đồng","1,5 triệu đồng","0 đồng","0,77 triệu đồng"],"Không tính thuế đến 1,2 triệu đồng/người/tháng; phần vượt 0,3 triệu tính thuế.",f"Điểm g khoản 2 Điều 8 {ND253}"),
 ("tncn","Thu nhập chịu thuế tại công ty (chưa gồm tiền nhà) là 80 triệu đồng/tháng, công ty trả thay tiền thuê nhà 20 triệu. Tiền nhà tính vào thu nhập chịu thuế là:",["12 triệu đồng","20 triệu đồng","15 triệu đồng","3 triệu đồng"],"Tối đa 15% × 80 = 12 triệu, thấp hơn số thực trả 20 triệu nên lấy 12 triệu.",f"Điểm h khoản 2 Điều 8 {ND253}"),
 ("tncn","Trong năm 2026, cá nhân chi khám chữa bệnh 35 triệu và học phí cho con 18 triệu, đủ điều kiện, chứng từ. Tổng số được giảm trừ là:",["41 triệu đồng","53 triệu đồng","47 triệu đồng","42 triệu đồng"],"Y tế tối đa 23 triệu; giáo dục 18 triệu (dưới mức 24 triệu): 23 + 18 = 41 triệu.",f"Khoản 2 Điều 49 {ND253}"),
 ("tncn","Người lao động đóng quỹ hưu trí tự nguyện 2 triệu/tháng, công ty mua thêm bảo hiểm nhân thọ cho người đó 2,5 triệu/tháng. Mức được trừ khi tính thu nhập tính thuế TNCN mỗi tháng là:",["3 triệu đồng","4,5 triệu đồng","2 triệu đồng","5 triệu đồng"],"Tổng các hình thức bảo hiểm này tối đa 3 triệu/tháng, gồm cả phần công ty đóng. Mức 5 triệu là của thuế TNDN.",f"Điểm a khoản 2 Điều 46 {ND253}"),
 ("tncn","Mẹ của người nộp thuế 68 tuổi, có lương hưu 3,5 triệu đồng/tháng, không có thu nhập khác. Mẹ có được tính là người phụ thuộc không?",["Không, vì thu nhập bình quân vượt 3 triệu đồng/tháng","Có, vì đã hết tuổi lao động","Có, vì lương hưu được miễn thuế","Có, nếu sống cùng nhà"],"Thu nhập bình quân tháng từ tất cả các nguồn (kể cả lương hưu) không được vượt 3 triệu đồng.",f"Điều 3 TT 87/2026/TT-BTC; điểm b khoản 3 Điều 47 {ND253}"),
 ("tncn","Ông B bán căn nhà duy nhất, được cấp Giấy chứng nhận cách ngày bán 150 ngày, giá 3 tỷ đồng. Thuế TNCN là:",["60 triệu đồng","0 đồng","30 triệu đồng","300 triệu đồng"],"Chưa đủ 183 ngày sở hữu nên không được miễn: 3 tỷ × 2% = 60 triệu.",f"Khoản 2 Điều 19 {ND253}; Điều 14 {TNCN}"),
 ("tncn","Cá nhân có HĐLĐ dài hạn tại công ty A, thu nhập vãng lai nơi khác bình quân 12 triệu/tháng đã khấu trừ 10%. Về quyết toán:",["Không phải quyết toán phần vãng lai, được ủy quyền cho công ty A","Bắt buộc tự quyết toán với cơ quan thuế","Phải nộp thêm 5% phần vãng lai","Không được giảm trừ gia cảnh"],"Vãng lai bình quân không quá 15 triệu/tháng, đã khấu trừ 10% thì không phải quyết toán phần này.",f"Điểm b khoản 1, điểm b khoản 2 Điều 51 {ND253}"),
 ("hkd","HKD bán hàng hóa doanh thu năm 2026 là 2,6 tỷ đồng, nộp thuế theo tỷ lệ % doanh thu. Thuế TNCN trước khi giảm 30% là:",["8 triệu đồng","13 triệu đồng","26 triệu đồng","16 triệu đồng"],"(2.600 − 1.000) × 0,5% = 8 triệu.",f"Khoản 3 Điều 7 {TNCN}; Điều 4 {ND68}"),
 ("hkd","HKD doanh thu 4 tỷ đồng trong kỳ tính thuế 2027 được chọn cách tính thuế TNCN nào?",["Theo thu nhập × thuế suất hoặc theo tỷ lệ % trên doanh thu vượt 1 tỷ","Chỉ theo thu nhập × 17%","Chỉ theo tỷ lệ % doanh thu","Được miễn thuế"],"Luật 33/2026/QH16 nâng mức được chọn từ 3 tỷ lên 10 tỷ, áp dụng từ kỳ tính thuế 2027.",f"Khoản 2 Điều 3, Điều 4 {L33}"),
 ("hkd","HKD chọn phương pháp doanh thu trừ chi phí phải áp dụng ổn định trong:",["02 năm liên tục","01 năm","03 năm","05 năm"],"Ổn định 02 năm liên tục kể từ năm đầu tiên áp dụng.",f"Khoản 5 Điều 4 {ND68}".replace("Khoản 5 ", "")),
 ("tndn","DN có tổng doanh thu năm trước liền kề 0,9 tỷ đồng, không có quan hệ liên kết. Thuế TNDN năm nay:",["Được miễn","15% trên thu nhập tính thuế","17% trên thu nhập tính thuế","0,5% doanh thu"],"Tổng doanh thu từ 1 tỷ trở xuống được miễn, xét theo kỳ tính thuế năm trước liền kề.",f"Khoản 15 Điều 4 {ND320}"),
 ("tndn","DN có 40 lao động, trong năm chi trang phục bằng tiền 6 triệu đồng/người. Phần không được trừ là:",["40 triệu đồng","240 triệu đồng","0 đồng","200 triệu đồng"],"Bằng tiền tối đa 5 triệu/người/năm; vượt 1 triệu × 40 = 40 triệu.",f"Khoản 4 Điều 10 {ND320}"),
 ("tndn","Quỹ lương thực hiện trong năm 6 tỷ đồng (hoạt động đủ 12 tháng). Mức chi phúc lợi tối đa được trừ là:",["500 triệu đồng","1,02 tỷ đồng","600 triệu đồng","1,2 tỷ đồng"],"01 tháng lương bình quân = 6.000 / 12 = 500 triệu.",f"Khoản 4 Điều 10 {ND320}"),
 ("tndn","HKD hoạt động liên tục 8 tháng rồi chuyển lên doanh nghiệp. Về miễn thuế TNDN 02 năm:",["Không được, vì HKD phải hoạt động liên tục ít nhất 12 tháng","Được miễn 02 năm từ khi thành lập","Được miễn 01 năm","Được giảm 50% trong 02 năm"],"Điều kiện là HKD có thời gian sản xuất, kinh doanh liên tục ít nhất 12 tháng.",f"Điểm c khoản 4 Điều 21 {ND320}"),
 ("tndn","Từ kỳ tính thuế 2027, doanh nghiệp doanh thu bao nhiêu được chọn nộp thuế TNDN theo tỷ lệ % trên doanh thu?",["Không quá 10 tỷ đồng","Không quá 3 tỷ đồng","Không quá 50 tỷ đồng","Không quá 1 tỷ đồng"],"Luật 33/2026/QH16 sửa Điều 11 Luật Thuế TNDN: không quá 10 tỷ, được chọn một trong hai cách.",f"Khoản 3 Điều 1 {L33}"),
 ("tndn","Tổng số thuế TNDN tạm nộp 4 quý không được thấp hơn bao nhiêu so với quyết toán năm?",["80%","75%","70%","100%"],"Thấp hơn 80% thì tính tiền chậm nộp trên phần thiếu từ sau hạn tạm nộp quý 4.",f"Điều 24 {ND252}"),
 ("gtgt","Trong một ngày, công ty mua của cùng một người bán 3 lần: 2 triệu, 1,8 triệu và 1,7 triệu (giá có thuế), trả tiền mặt. Thuế GTGT đầu vào:",["Không được khấu trừ, vì cộng trong ngày từ 5 triệu trở lên","Được khấu trừ toàn bộ, vì mỗi lần dưới 5 triệu","Được khấu trừ 2 hóa đơn đầu","Được khấu trừ phần đến 5 triệu"],"2 + 1,8 + 1,7 = 5,5 triệu, từ 5 triệu trở lên nên phải có chứng từ không dùng tiền mặt.",f"Khoản 3 Điều 26 {ND181}"),
 ("gtgt","Dự án đầu tư đã hoàn thành nhưng chưa hoàn thuế GTGT giai đoạn đầu tư. Phải nộp hồ sơ hoàn trong thời hạn:",["01 năm từ ngày dự án hoàn thành","06 tháng","02 năm","05 năm"],"Thời hạn 01 năm kể từ ngày dự án, giai đoạn, hạng mục đầu tư hoàn thành.","Khoản 2 Điều 15 Luật Thuế GTGT (VBHN 114/VBHN-VPQH)"),
 ("gtgt","Kỳ hoàn thuế có doanh thu xuất khẩu 5 tỷ, thuế đầu vào của hàng xuất khẩu chưa khấu trừ hết 620 triệu. Số được hoàn là:",["500 triệu đồng","620 triệu đồng","300 triệu đồng","320 triệu đồng"],"Đủ mức tối thiểu 300 triệu; tối đa 10% × 5.000 = 500 triệu; 120 triệu chuyển kỳ sau.","Khoản 1 Điều 15 Luật Thuế GTGT (VBHN 114/VBHN-VPQH)"),
 ("qlt","Giám đốc công ty bị tạm hoãn xuất cảnh khi công ty bị cưỡng chế và nợ thuế:",["Từ 500 triệu đồng, quá hạn từ 120 ngày","Từ 50 triệu đồng, quá hạn từ 90 ngày","Từ 1 tỷ đồng, quá hạn từ 90 ngày","Từ 100 triệu đồng, quá hạn từ 120 ngày"],"DN, HTX: từ 500 triệu; cá nhân, chủ HKD: từ 50 triệu; đều quá hạn từ 120 ngày.",f"Khoản 1 Điều 28 {ND252}"),
 ("qlt","Công ty nộp tờ khai thuế GTGT chậm 45 ngày, không có tình tiết tăng nặng, giảm nhẹ. Mức phạt là:",["6,5 triệu đồng","3,5 triệu đồng","5 triệu đồng","8 triệu đồng"],"Khung 31–60 ngày: 5–8 triệu; không có tình tiết thì lấy mức trung bình 6,5 triệu.",f"Điều 7, khoản 3 Điều 13 {ND125}"),
 ("qlt","Thời hạn kiểm tra thuế tại trụ sở đối với DN không có giao dịch liên kết:",["Không quá 20 ngày, gia hạn 1 lần không quá 20 ngày","Không quá 10 ngày làm việc, gia hạn 5 ngày","Không quá 40 ngày, gia hạn 40 ngày","Không quá 45 ngày"],"DN có giao dịch liên kết mới áp dụng 40 + 40 ngày.",f"Điểm d khoản 4 Điều 22 {QLT}".replace("Điểm d khoản 4 ", "")),
 ("qlt","Gia hạn nộp hồ sơ khai quyết toán thuế tối đa:",["60 ngày","30 ngày","45 ngày","90 ngày"],"30 ngày cho hồ sơ tháng, quý, năm, lần phát sinh; 60 ngày cho quyết toán.",f"Khoản 4 Điều 12 {QLT}"),
 ("hoadon","Công ty không lập hóa đơn khi bán hàng đối với 5 số hóa đơn. Khung phạt tiền là:",["2–10 triệu đồng","1–2 triệu đồng","10–30 triệu đồng","2–5 triệu đồng"],"Không lập từ 02 đến dưới 10 số hóa đơn: 2–10 triệu (tổ chức). Khung 2–5 triệu là lập sai thời điểm.",f"Khoản 3 Điều 24 {ND125}"),
 ("hoadon","Dịch vụ bảo hiểm bán qua đại lý lập hóa đơn khi hoàn thành đối soát nhưng chậm nhất:",["Ngày 10 của tháng sau tháng phát sinh","Ngày 07 của tháng sau tháng phát sinh","Ngày 20 của tháng sau","02 tháng kể từ tháng phát sinh"],"Vận tải hàng không, bảo hiểm qua đại lý: ngày 10; các dịch vụ đối soát thông thường: ngày 07.","Khoản 4 Điều 9 NĐ 254/2026/NĐ-CP"),
 ("ntnn","Tỷ lệ thuế TNDN trên doanh thu đối với dịch vụ quản lý khách sạn do nhà thầu nước ngoài cung cấp:",["10%","5%","2%","1%"],"Dịch vụ quản lý nhà hàng, khách sạn, casino: 10%; dịch vụ khác 5%.",f"Điểm a khoản 3 Điều 12 {ND320}"),
 ("khac","Thuế suất thuế TTĐB đối với bia từ 01/01/2027 là:",["70%","65%","75%","80%"],"Lộ trình tăng 5 điểm %/năm: 65% (2026), 70% (2027)… 90% (2031).","Điều 8 Luật Thuế TTĐB (VBHN 111/VBHN-VPQH)"),
 ("khac","Nước giải khát có đường trên 5g/100ml chịu thuế TTĐB từ 01/01/2027 với thuế suất:",["8%","10%","5%","Chưa chịu thuế"],"8% từ 01/01/2027 và 10% từ 01/01/2028.","Điều 8 Luật Thuế TTĐB (VBHN 111/VBHN-VPQH)"),
]
def mk_q(i, t):
    topic, q, opts, exp, ref = t
    order = list(range(4)); random.Random(1000 + i).shuffle(order)
    return {"id": f"ng-q{i}", "topic": topic, "q": q, "options": [opts[k] for k in order], "answer": order.index(0), "explain": exp, "ref": ref}

# ================= BÀI TẬP =================
M = 1_000_000
exercises = []
def X(topic, title, prompt, steps, sol, ref):
    exercises.append({"id": f"ng-x{len(exercises)+1}", "topic": topic, "title": title, "prompt": prompt,
        "steps": [{"label": l, "answer": round(a * M), "unit": "đồng", "tol": 2} for l, a in steps], "solution": sol, "ref": ref})
vn = lambda x: f"{x:,.3f}".rstrip("0").rstrip(".").replace(",", "_").replace(".", ",").replace("_", ".")

for i, (a, b, c, d) in enumerate([(50, 18, 120, 35), (20, 300, 20, 64), (185, 26, 75, 15)], 1):
    v = lambda x: max(0, x - 20)
    X("tncn", f"Ngưỡng 20 triệu đồng ({i})",
      f"Quý IV/2026, một cá nhân cư trú có các khoản thu nhập:\n1. Trúng thưởng khuyến mại {a} triệu.\n2. Được bạn tặng xe máy phải đăng ký, trị giá {b} triệu.\n3. Tiền bản quyền theo một hợp đồng {c} triệu, trả làm 2 lần.\n4. Cổ tức bằng tiền {d} triệu.\nYêu cầu: thuế TNCN từng khoản và tổng cộng.",
      [("Thuế trúng thưởng", v(a)*.1), ("Thuế quà tặng", v(b)*.1), ("Thuế bản quyền", v(c)*.05), ("Thuế cổ tức", d*.05), ("Tổng thuế TNCN", v(a)*.1+v(b)*.1+v(c)*.05+d*.05)],
      f"• Trúng thưởng: phần vượt 20 triệu = {vn(v(a))} × 10% = {vn(v(a)*.1)}.\n• Quà tặng: phần vượt {vn(v(b))} × 10% = {vn(v(b)*.1)}.\n• Bản quyền: tính theo hợp đồng, phần vượt {vn(v(c))} × 5% = {vn(v(c)*.05)}.\n• Cổ tức: không có ngưỡng, {d} × 5% = {vn(d*.05)} (triệu đồng).",
      f"Điều 12, 15, 16, 18 {TNCN}; Điều 58, 59, 61 {ND253}")

def luy_tien(t):
    s, prev = 0, 0
    for cap, r in ((10, .05), (30, .1), (60, .2), (100, .3), (1e9, .35)):
        if t > prev: s += (min(t, cap) - prev) * r
        prev = cap
    return s
for i, (l, an, nha, bh, npt) in enumerate([(60, 1.5, 12, 46.8, 1), (45, 1.2, 5, 30, 2), (90, 2.0, 15, 46.8, 0)], 1):
    van = max(0, an - 1.2); base = l + van; nh = min(nha, .15 * base); ct = base + nh
    gt = 15.5 + 6.2 * npt; b = bh * .105; tt = max(0, ct - gt - b); th = luy_tien(tt)
    X("tncn", f"Tiền ăn, tiền nhà trong bảng lương ({i})",
      f"Tháng 10/2026, người lao động cư trú có HĐLĐ dài hạn nhận: lương {l} triệu; tiền ăn trưa bằng tiền {vn(an)} triệu; công ty trả thay tiền thuê nhà {nha} triệu. Lương đóng bảo hiểm bắt buộc {vn(bh)} triệu (10,5%), {npt} người phụ thuộc.\nYêu cầu: tiền nhà tính vào thu nhập chịu thuế, tổng thu nhập chịu thuế, thu nhập tính thuế, thuế TNCN tháng.",
      [("Tiền nhà tính vào thu nhập chịu thuế", nh), ("Tổng thu nhập chịu thuế", ct), ("Thu nhập tính thuế", tt), ("Thuế TNCN", th)],
      f"• Tiền ăn: không tính thuế đến 1,2 triệu; phần vượt {vn(van)}.\n• Thu nhập chịu thuế chưa gồm tiền nhà = {vn(base)}; 15% = {vn(.15*base)}; tiền nhà tính = {vn(nh)} (số nhỏ hơn giữa thực trả và 15%).\n• Thu nhập tính thuế = {vn(ct)} − {vn(gt)} − {vn(b)} = {vn(tt)}.\n• Thuế theo biểu 5 bậc = {vn(th)} triệu.",
      f"Điểm g, h khoản 2 Điều 8, Điều 46, 47 {ND253}; Điều 9, 10 {TNCN}")

for i, (tn, y, g, bhn) in enumerate([(600, 35, 18, 40), (480, 10, 40, 36)], 1):
    yt, gd = min(y, 23), min(g, 24); tt = tn - 186 - 74.4 - bhn - yt - gd; th = 12 * luy_tien(tt / 12)
    X("tncn", f"Giảm trừ y tế, giáo dục khi quyết toán ({i})",
      f"Năm 2026, cá nhân cư trú có thu nhập chịu thuế từ tiền lương {tn} triệu, bảo hiểm bắt buộc {bhn} triệu, 1 người phụ thuộc cả năm. Trong năm chi khám chữa bệnh {y} triệu, học phí cho con {g} triệu (đủ hóa đơn, trong nước, đúng danh mục, không nguồn nào chi trả).\nYêu cầu: số giảm trừ y tế, giáo dục, thu nhập tính thuế năm, thuế TNCN năm.",
      [("Giảm trừ y tế", yt), ("Giảm trừ giáo dục", gd), ("Thu nhập tính thuế năm", tt), ("Thuế TNCN năm", th)],
      f"• Y tế tối đa 23 triệu/năm; giáo dục tối đa 24 triệu/năm.\n• TNTT = {tn} − 186 − 74,4 − {bhn} − {vn(yt)} − {vn(gd)} = {vn(tt)}.\n• Biểu năm (120 – 360 – 720 – 1.200): thuế = {vn(th)} triệu.\n• Phải tự quyết toán mới được trừ các khoản này.",
      f"Khoản 2 Điều 49, khoản 3 Điều 51 {ND253}")

for i, (dt, g, t, ten) in enumerate([(1800, .01, .005, "bán lẻ hàng hóa"), (2400, .05, .02, "dịch vụ không gắn hàng hóa"), (2900, .03, .015, "dịch vụ ăn uống")], 1):
    x = (dt - 1000) * t
    X("hkd", f"Ngưỡng 1 tỷ: GTGT toàn bộ, TNCN phần vượt ({i})",
      f"Năm 2026, hộ kinh doanh {ten} có doanh thu {vn(dt)} triệu đồng, nộp thuế TNCN theo tỷ lệ % trên doanh thu.\nYêu cầu: thuế GTGT, thuế TNCN trước giảm, thuế TNCN còn phải nộp sau giảm 30%.",
      [("Thuế GTGT", dt * g), ("Thuế TNCN trước giảm", x), ("Thuế TNCN còn phải nộp", x * .7)],
      f"• GTGT = {vn(dt)} × {vn(g*100)}% = {vn(dt*g)} (toàn bộ doanh thu).\n• TNCN = ({vn(dt)} − 1.000) × {vn(t*100)}% = {vn(x)}.\n• Doanh thu không quá 10 tỷ: giảm 30% → {vn(x*.7)} triệu.",
      f"Điều 7 {TNCN}; Điều 3, 4 {ND68}; NĐ 398/2026/NĐ-CP")

for i, (nld, tp, luong, pl, xe, bh) in enumerate([(50, 6, 7200, 750, 2400, 6), (30, 7, 4800, 380, 3000, 5.5)], 1):
    a = nld * (tp - 5); b = max(0, pl - luong / 12); c = (xe - 1600) / 10; d = (bh - 5) * 10 * 12
    X("tndn", f"Các mức khống chế chi phí ({i})",
      f"Năm 2026, công ty (hoạt động đủ 12 tháng, đã đóng đủ bảo hiểm bắt buộc) có chi phí:\n1. Trang phục bằng tiền {tp} triệu/người cho {nld} lao động.\n2. Phúc lợi {pl} triệu; quỹ lương thực hiện {vn(luong)} triệu.\n3. Khấu hao cả năm một ô tô 7 chỗ nguyên giá {vn(xe)} triệu, thời gian khấu hao 10 năm, không kinh doanh vận tải.\n4. Mua bảo hiểm nhân thọ cho 10 quản lý, mỗi người {vn(bh)} triệu/tháng, đủ 12 tháng, có ghi trong quy chế.\nYêu cầu: chi phí không được trừ của từng khoản và tổng cộng.",
      [("Trang phục không được trừ", a), ("Phúc lợi không được trừ", b), ("Khấu hao không được trừ", c), ("Bảo hiểm nhân thọ không được trừ", d), ("Tổng không được trừ", a+b+c+d)],
      f"• Trang phục: vượt 5 triệu/người/năm: ({tp} − 5) × {nld} = {vn(a)}.\n• Phúc lợi: mức tối đa {vn(luong)}/12 = {vn(luong/12)}; vượt {vn(b)}.\n• Xe: ({vn(xe)} − 1.600)/10 = {vn(c)}.\n• Bảo hiểm: vượt 5 triệu/tháng/người: ({vn(bh)} − 5) × 10 × 12 = {vn(d)}.\n• Tổng {vn(a+b+c+d)} triệu.",
      f"Khoản 4, 6 Điều 10 {ND320}")

for i, (dt, vao, nd) in enumerate([(5000, 620, 80), (9000, 700, 150), (4000, 350, 90)], 1):
    con = vao - nd; h = min(con, dt * .1) if con >= 300 else 0
    X("gtgt", f"Hoàn thuế xuất khẩu: 300 triệu và 10% ({i})",
      f"Trong kỳ hoàn thuế, công ty có doanh thu xuất khẩu {vn(dt)} triệu; thuế GTGT đầu vào của hàng xuất khẩu {vao} triệu (đủ điều kiện khấu trừ); thuế GTGT phải nộp của hàng tiêu thụ nội địa {nd} triệu.\nYêu cầu: số thuế còn lại sau bù trừ, số được hoàn, số chuyển kỳ sau.",
      [("Còn lại sau bù trừ", con), ("Số thuế được hoàn", h), ("Chuyển kỳ sau", con - h)],
      f"• Bù trừ: {vao} − {nd} = {vn(con)}" + (" (đủ mức 300 triệu).\n" if con >= 300 else " (chưa đủ 300 triệu, không được hoàn).\n") + f"• Mức tối đa: 10% × {vn(dt)} = {vn(dt*.1)}.\n• Được hoàn {vn(h)}; chuyển kỳ sau {vn(con-h)} triệu.",
      "Khoản 1 Điều 15 Luật Thuế GTGT (VBHN 114/VBHN-VPQH)")

save({"notes": notes, "cards": cards, "questions": [mk_q(i, t) for i, t in enumerate(Q, 1)], "exercises": exercises},
     "dai-ly-thue", "bo-sung-thue-4.json", indent=1)

# ================= SỬA NỘI DUNG CÓ SẴN =================
T = load("dai-ly-thue", "phap-luat-thue.json")
find = lambda kind, id_: next(x for x in T[kind] if x["id"] == id_)
def sub(o, k, old, new):
    if new in o[k]: return
    assert old in o[k], (o["id"], old)
    o[k] = o[k].replace(old, new)

n = find("notes", "n25")
sub(n, "body", "(NĐ 253/2026; dưới 05 triệu không khấu trừ)", "(NĐ 253/2026; dưới 05 triệu chỉ khấu trừ khi cá nhân yêu cầu)")
sub(n, "body", "• Trúng thưởng, thừa kế, quà tặng: 10% trên phần vượt ngưỡng quy định.", "• Trúng thưởng, thừa kế, quà tặng: 10% trên phần vượt 20 triệu đồng/lần.\n• Bản quyền, nhượng quyền thương mại: 5% trên phần vượt 20 triệu đồng/hợp đồng.")
n["ref"] = f"Điều 12–19 {TNCN}; Điều 50, 58–62 {ND253}"; n.pop("review", None)
n = find("notes", "n24"); sub(n, "body", "6,2 triệu đồng/tháng (áp dụng từ kỳ tính thuế 2026).", "6,2 triệu đồng/tháng, thu nhập của người phụ thuộc không quá 3 triệu đồng/tháng (áp dụng từ kỳ tính thuế 2026).")
n = find("notes", "n18"); sub(n, "body", "• Doanh nghiệp có tổng doanh thu năm không quá 3 tỷ đồng: 15%.", "• Tổng doanh thu năm trước liền kề từ 1 tỷ đồng trở xuống: miễn thuế.\n• Doanh nghiệp có tổng doanh thu năm không quá 3 tỷ đồng: 15%.")
sub(n, "body", "tính vào thu nhập khác, thuế suất 20%.", "tính vào thu nhập khác, thuế suất 20%.\n• Từ kỳ tính thuế 2027: doanh thu không quá 10 tỷ được chọn tính theo % doanh thu (Luật 33/2026/QH16).")
n = find("notes", "n22"); sub(n, "body", "• Doanh nghiệp sử dụng lao động là người khuyết tật, sau cai nghiện… theo điều kiện.", "• Doanh nghiệp có từ 30% và từ 20 lao động bình quân năm trở lên là người khuyết tật, sau cai nghiện, nhiễm HIV (từ 01/01/2027, Luật 33/2026/QH16 quy định giảm thuế bằng số chi thêm cho lao động khuyết tật).")
n = find("notes", "n13"); sub(n, "body", "theo NQ 204/2025/QH15 trong thời hạn áp dụng.", "theo NQ 204/2025/QH15 đến hết 31/12/2026.")
c = find("cards", "c48"); sub(c, "back", "từ 05 triệu đồng/lần trở lên (NĐ 253/2026).", "từ 05 triệu đồng/lần trở lên (NĐ 253/2026). Dưới 05 triệu chỉ khấu trừ khi cá nhân yêu cầu.")

# Làm thêm giờ: miễn toàn bộ tiền làm thêm trả đúng quy định (khoản 1, 3 Điều 26 NĐ 253/2026), không còn tính phần chênh lệch
R_OT = f"Khoản 8 Điều 4 {TNCN}; khoản 1, 3 Điều 26 {ND253}"
for x in T["exercises"]:
    if x["id"].startswith("bt-p-10-"):
        lc = float(x["prompt"].split("có lương ")[1].split(" triệu")[0].replace(",", "."))
        sub(x, "prompt", "lương giờ.\nYêu cầu", "lương giờ (đúng mức và điều kiện của Bộ luật Lao động).\nYêu cầu")
        x["steps"][1]["answer"] = x["steps"][0]["answer"]
        x["steps"][2]["answer"] = round(lc * M)
        x["solution"] = f"Lương giờ = {vn(lc)}/208 triệu; tiền làm thêm = số giờ × lương giờ × tỷ lệ hưởng.\nTừ kỳ tính thuế 2026, tiền làm thêm giờ trả đúng quy định được miễn TOÀN BỘ (trước đây chỉ miễn phần cao hơn lương giờ bình thường). Thu nhập chịu thuế = lương tháng {vn(lc)} triệu."
        x["ref"] = R_OT
T["version"] = "2026.12.21"
save(T, "dai-ly-thue", "phap-luat-thue.json")

B1 = load("dai-ly-thue", "bo-sung-thue-1.json")
q = next(x for x in B1["questions"] if x["id"] == "bs1t-17")
q["options"] = ["Tiền lương làm thêm giờ trả vượt mức pháp luật quy định", "Toàn bộ tiền lương làm thêm giờ, làm đêm trả đúng điều kiện và mức của pháp luật lao động", "Tiền thưởng Tết", "Phụ cấp điện thoại vượt mức"]
q["answer"] = 1
q["explain"] = "Từ kỳ tính thuế 2026, tiền làm đêm, làm thêm giờ đúng quy định được miễn toàn bộ; chỉ phần trả vượt mức mới tính thuế. Quy định cũ chỉ miễn phần chênh lệch cao hơn."
q["ref"] = R_OT
save(B1, "dai-ly-thue", "bo-sung-thue-1.json", indent=1)

E = load("dai-ly-thue", "tu-luan-thue.json")
e = next(x for x in E["essays"] if x["id"] == "tl-tncn-01")
e["prompt"] = e["prompt"].replace("tiền làm thêm giờ 6, trong đó phần tiền lương giờ làm việc bình thường là 2;", "tiền làm thêm giờ 6 (đúng mức, điều kiện của Bộ luật Lao động);")
L = e["lines"]
L[0].update(answer=45, explain="Tiền làm thêm giờ 6 đúng quy định được miễn toàn bộ; bữa ăn tự nấu không tính")
L[3].update(answer=13.95, explain="45 − 27,9 − 3,15"); L[4].update(answer=0.895, explain="10 × 5% + 3,95 × 10% (biểu 5 bậc)")
e["solution"] = "Thu nhập chịu thuế 45 (tiền làm thêm giờ 6 được miễn toàn bộ); giảm trừ 27,9 + bảo hiểm 3,15; thu nhập tính thuế 13,95.\nThuế = 10 × 5% + 3,95 × 10% = 0,895.\nCổ tức 5; lãi cho vay 7,5 (thuế suất đầu tư vốn 5%)."
e["ref"] = "Điều 9, 10, 12 " + TNCN + "; Điều 26 " + ND253; e.pop("review", None)

E["essays"] = [x for x in E["essays"] if x["id"] != "tl-nguong-01"] + [{
 "id": "tl-nguong-01", "title": "TNCN: tổng hợp các ngưỡng miễn, giảm trừ trong năm", "points": 3, "minutes": 30, "unit": "triệu đồng",
 "prompt": "Năm 2026, bà H là cá nhân cư trú, làm việc đủ 12 tháng tại một công ty:\n1. Lương 45/tháng; tiền ăn trưa bằng tiền 1,7/tháng; tiền làm thêm giờ cả năm 30 (đúng quy định).\n2. Bảo hiểm bắt buộc cả năm 50; tự đóng quỹ hưu trí tự nguyện 4/tháng.\n3. Có 1 con 10 tuổi đã đăng ký phụ thuộc; mẹ 70 tuổi có thu nhập 4/tháng.\n4. Chi khám chữa bệnh 30, học phí cho con 20 (đủ điều kiện, chứng từ).\n5. Tháng 8 trúng thưởng 70; tháng 9 bán căn nhà duy nhất đã sở hữu 3 năm, giá 2.500; tháng 11 nhận quà tặng của bạn là ô tô trị giá 320.\nYêu cầu: xác định thuế TNCN từ tiền lương cả năm và thuế của từng khoản thu nhập khác.",
 "lines": [
  {"label": "Thu nhập chịu thuế từ tiền lương", "answer": 546, "pts": 0.5, "explain": "(45 + 0,5 tiền ăn vượt 1,2) × 12; làm thêm giờ miễn toàn bộ"},
  {"label": "Giảm trừ gia cảnh", "answer": 260.4, "pts": 0.4, "explain": "186 + 74,4; mẹ có thu nhập trên 3 triệu/tháng nên không tính"},
  {"label": "Hưu trí tự nguyện được trừ", "answer": 36, "pts": 0.3, "explain": "Tối đa 3 triệu/tháng × 12"},
  {"label": "Giảm trừ y tế và giáo dục", "answer": 43, "pts": 0.3, "explain": "23 (tối đa) + 20"},
  {"label": "Thu nhập tính thuế năm", "answer": 156.6, "pts": 0.4, "explain": "546 − 260,4 − 50 − 36 − 43"},
  {"label": "Thuế TNCN từ tiền lương", "answer": 9.66, "pts": 0.4, "explain": "120 × 5% + 36,6 × 10%"},
  {"label": "Thuế trúng thưởng", "answer": 5, "pts": 0.2, "explain": "(70 − 20) × 10%"},
  {"label": "Thuế bán nhà duy nhất", "answer": 0, "pts": 0.2, "explain": "Miễn: nhà duy nhất, sở hữu từ 183 ngày, bán toàn bộ"},
  {"label": "Thuế quà tặng ô tô", "answer": 30, "pts": 0.3, "explain": "(320 − 20) × 10%; chỉ BĐS giữa người thân mới được miễn"}],
 "solution": "Tiền lương: 546 − 260,4 − 50 − 36 − 43 = 156,6; thuế năm = 6 + 3,66 = 9,66.\nTrúng thưởng 5; bán nhà duy nhất được miễn; quà tặng ô tô 30.\nBà H phải tự quyết toán vì có giảm trừ y tế, giáo dục.",
 "ref": f"Điều 9, 10, 15, 18 {TNCN}; Điều 8, 19, 26, 46, 47, 49, 51 {ND253}; Điều 3 TT 87/2026/TT-BTC"}]
save(E, "dai-ly-thue", "tu-luan-thue.json", indent=1)

LH = load("dai-ly-thue", "lich-hoc.json"); LH["legalAsOf"] = "21/12/2026"
save(LH, "dai-ly-thue", "lich-hoc.json", indent=1)
C = load("catalog.json")
s = next(x for x in C["exams"][0]["subjects"] if x["id"] == "thue")
f4 = "data/dai-ly-thue/bo-sung-thue-4.json"
if f4 not in s["extra"]: s["extra"].append(f4)
C["updated"] = "21/12/2026 (bản 12 – Bảng ngưỡng mức tiền, số ngày từng sắc thuế; Luật 33/2026/QH16)"
save(C, "catalog.json", indent=1)
from collections import Counter
print("notes", Counter(x["topic"] for x in notes)); print("cards", len(cards), "questions", len(Q), "exercises", len(exercises))
