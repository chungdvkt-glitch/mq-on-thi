# Cập nhật NĐ 441/2026/NĐ-CP (14/12/2026) sửa đổi NĐ 320/2025/NĐ-CP về thuế TNDN.
# Chạy: python3 tools/cap_nhat_nd441_2026.py   (chạy lại nhiều lần vẫn cho cùng kết quả)
# - Tạo data/dai-ly-thue/bo-sung-thue-3.json (ghi chú, thẻ, trắc nghiệm, bài tính toán)
# - Sửa ghi chú n20, câu d2d-24, d2d-28 trong phap-luat-thue.json
# - Thêm bài tự luận tl-nd441-01 vào tu-luan-thue.json
# - Ghi NĐ 441/2026 vào lịch học buổi TNDN chi phí, ưu đãi; khai file mới trong catalog.json
import json, os

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")
P = lambda *a: os.path.join(D, *a)
R = "NĐ 441/2026/NĐ-CP"
R_D9 = "Điểm b, d khoản 1 Điều 9 NĐ 320/2025/NĐ-CP (sđ " + R + ")"
R_UD = "Điều 18, 19, 20, 23 NĐ 320/2025/NĐ-CP (sđ " + R + ")"

notes = [
    {"id": "nd441-n1", "topic": "tndn", "title": "NĐ 441/2026: Bảng kê thu mua và thanh toán tiền mặt",
     "body": "• Được lập Bảng kê thu mua hàng hóa, dịch vụ (người đại diện theo pháp luật hoặc người được ủy quyền ký) khi mua của người không có hóa đơn: nông, lâm, thủy sản của người sản xuất, đánh bắt trực tiếp bán ra; hàng thủ công (đay, cói, tre, nứa, lá, song, mây, rơm, vỏ dừa, sọ dừa…) của người làm thủ công trực tiếp bán ra; phế liệu của người trực tiếp thu nhặt; đồ dùng, tài sản của hộ gia đình, cá nhân trực tiếp bán ra.\n• MỚI: mua hàng hóa, dịch vụ của hộ kinh doanh, cá nhân kinh doanh có doanh thu dưới ngưỡng chịu thuế GTGT cũng được lập Bảng kê, kèm chứng từ chi trả tiền cho người bán.\n• Giá trị mua trong NGÀY của từng hộ, cá nhân (kể cả HKD, CNKD) từ 05 triệu đồng trở lên phải thanh toán không dùng tiền mặt.\n• Ngoại lệ (điểm d mới): không bắt buộc thanh toán không dùng tiền mặt khi tại thời điểm chi trả, chủ hộ, cá nhân có \"Nơi ở hiện tại\" thuộc địa bàn có điều kiện KT-XH đặc biệt khó khăn hoặc khó khăn (khoản 2, 3 Điều 22 NĐ 96/2026), trong 3 trường hợp: (d1) mua hàng được lập Bảng kê; (d2) trả lương, thưởng, phụ cấp, trợ cấp… cho người lao động làm việc tại các địa bàn đó; (d3) quỹ tín dụng nhân dân, tổ chức tài chính vi mô trả lãi cho cá nhân, hộ gia đình.\n• Áp dụng từ kỳ tính thuế năm 2026.",
     "ref": R_D9 + "; khoản 1 Điều 6 " + R},
    {"id": "nd441-n2", "topic": "tndn", "title": "NĐ 441/2026: Ưu đãi công nghệ cao, công nghệ chiến lược",
     "body": "• Điểm e khoản 2 Điều 18: DN công nghệ cao nhóm 2; DN khoa học và công nghệ.\n• Điểm e1 (mới): trung tâm R&D công nghệ chiến lược, DN công nghệ chiến lược, trung tâm R&D công nghệ cao, DN công nghệ cao nhóm 1 → thuế suất 10% trong 25 năm (khoản 1a Điều 19) và miễn thuế tối đa 4 năm, giảm 50% tối đa 9 năm tiếp theo (điểm a khoản 1 Điều 20).\n• Điểm e2 (mới): DN sản xuất sản phẩm công nghệ cao → thuế suất 17% trong 10 năm (điểm d khoản 4 Điều 19).\n• Văn bản xác nhận (DN công nghệ chiến lược, DN công nghệ cao, DN sản xuất sản phẩm CNC, Giấy chứng nhận DN KH&CN, Giấy xác nhận ưu đãi dự án công nghiệp hỗ trợ) cấp SAU khi có doanh thu → thuế suất ưu đãi tính từ năm được cấp; cấp SAU khi có thu nhập → miễn, giảm tính từ năm được cấp; năm cấp chưa có thu nhập chịu thuế thì tính từ năm đầu có thu nhập chịu thuế, nếu 3 năm đầu kể từ năm cấp không có thì tính từ năm thứ 4 kể từ năm cấp.\n• Cấp nhiều lần: tính theo văn bản cấp lần đầu.\n• Đã hưởng hết ưu đãi mà được cấp văn bản xác nhận: hưởng thời gian còn lại = thời gian ưu đãi theo mức mới − thời gian đã hưởng (số năm miễn, giảm, thuế suất ưu đãi).\n• Kỳ tính thuế đầu tiên dưới 12 tháng: chọn hưởng ưu đãi ngay hoặc đăng ký hưởng từ kỳ sau (khi đó kỳ đầu phải nộp thuế).\n• Ưu đãi áp dụng cho thu nhập từ hoạt động công nghệ chiến lược, công nghệ cao, sản xuất sản phẩm CNC, kết quả nghiên cứu KH&PTCN và thu nhập liên quan.",
     "ref": R_UD},
    {"id": "nd441-n3", "topic": "tndn", "title": "NĐ 441/2026: Hiệu lực",
     "body": "• Hiệu lực từ 14/12/2026, áp dụng từ kỳ tính thuế năm 2026 (gồm quy định Bảng kê, tiền mặt tại Điều 9).\n• Ưu đãi công nghệ cao, công nghệ chiến lược (khoản 1–4 Điều 2, Điều 3, 4, 5 NĐ 441): áp dụng từ 01/7/2026.\n• Dẫn chiếu khoản 2 Điều 17 Luật Đầu tư; địa bàn khó khăn, đặc biệt khó khăn theo Điều 22 NĐ 96/2026 (khoản 5, 6 Điều 2 NĐ 441): áp dụng từ 01/3/2026.\n• Cụm \"an toàn thông tin mạng\" tại điểm b khoản 2 Điều 18 đổi thành \"an ninh mạng\".",
     "ref": "Điều 2, Điều 6 " + R},
]

cards = [
    ("Từ NĐ 441/2026, mua hàng của hộ kinh doanh nào được lập Bảng kê thu mua?", "Hộ kinh doanh, cá nhân kinh doanh có doanh thu dưới ngưỡng doanh thu chịu thuế GTGT; phải có chứng từ chi trả tiền cho người bán.", R_D9),
    ("Ngưỡng phải thanh toán không dùng tiền mặt khi mua hàng có Bảng kê?", "Giá trị mua trong ngày của từng hộ gia đình, cá nhân (kể cả HKD, CNKD) từ 05 triệu đồng trở lên.", R_D9),
    ("Ba trường hợp không bắt buộc thanh toán không dùng tiền mặt (điểm d khoản 1 Điều 9)?", "Khi người nhận có Nơi ở hiện tại thuộc địa bàn KT-XH khó khăn/đặc biệt khó khăn: (1) mua hàng có Bảng kê; (2) trả lương và các khoản cho NLĐ làm việc tại địa bàn đó; (3) quỹ tín dụng nhân dân, tổ chức tài chính vi mô trả lãi cho cá nhân, hộ gia đình.", R_D9),
    ("Thuế suất ưu đãi cho DN công nghệ chiến lược, DN công nghệ cao nhóm 1?", "10% trong 25 năm; miễn thuế tối đa 4 năm, giảm 50% tối đa 9 năm tiếp theo.", "Khoản 1a Điều 19, điểm a khoản 1 Điều 20 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Thuế suất ưu đãi cho DN sản xuất sản phẩm công nghệ cao (điểm e2)?", "17% trong 10 năm.", "Điểm d khoản 4 Điều 19 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Văn bản xác nhận DN công nghệ cao cấp sau năm có doanh thu: thuế suất ưu đãi tính từ năm nào?", "Từ năm được cấp văn bản xác nhận (cấp nhiều lần thì theo lần đầu).", "Khoản 7 Điều 19 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Đã hưởng hết ưu đãi TNDN rồi mới được cấp văn bản xác nhận DN công nghệ cao thì sao?", "Được hưởng ưu đãi cho thời gian còn lại = thời gian ưu đãi theo mức mới − thời gian đã hưởng (số năm miễn, giảm, thuế suất ưu đãi).", "Điểm b khoản 2 Điều 23 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Ngày áp dụng các quy định ưu đãi công nghệ cao, công nghệ chiến lược của NĐ 441/2026?", "Từ 01/7/2026 (Nghị định có hiệu lực 14/12/2026, áp dụng từ kỳ tính thuế 2026).", "Điều 6 " + R),
]

Q = [
    ("Theo NĐ 441/2026, trường hợp nào sau đây được lập Bảng kê thu mua hàng hóa, dịch vụ thay hóa đơn?",
     ["Mua hàng của công ty TNHH không xuất hóa đơn", "Mua hàng hóa, dịch vụ của hộ kinh doanh có doanh thu dưới ngưỡng doanh thu chịu thuế GTGT", "Mua hàng của hộ kinh doanh doanh thu 3 tỷ đồng/năm", "Mua dịch vụ của nhà thầu nước ngoài"], "B",
     "NĐ 441/2026 bổ sung trường hợp mua hàng hóa, dịch vụ của HKD, CNKD có doanh thu dưới ngưỡng chịu thuế GTGT: được lập Bảng kê, kèm chứng từ chi trả tiền cho người bán.", R_D9),
    ("Bảng kê thu mua hàng hóa, dịch vụ do ai ký và chịu trách nhiệm?",
     ["Kế toán trưởng", "Người bán hàng", "Người đại diện theo pháp luật hoặc người được ủy quyền của doanh nghiệp", "Thủ kho"], "C",
     "Bảng kê do người đại diện theo pháp luật hoặc người được ủy quyền của doanh nghiệp ký và chịu trách nhiệm.", R_D9),
    ("Mua hàng thuộc diện lập Bảng kê phải thanh toán không dùng tiền mặt khi:",
     ["Từng lần mua từ 20 triệu đồng", "Giá trị mua trong ngày của từng hộ, cá nhân từ 05 triệu đồng trở lên", "Tổng giá trị mua trong tháng từ 05 triệu đồng", "Không bao giờ phải chuyển khoản"], "B",
     "Ngưỡng tính theo giá trị mua trong ngày của từng hộ gia đình, cá nhân (kể cả HKD, CNKD): từ 05 triệu đồng trở lên phải thanh toán không dùng tiền mặt, trừ ngoại lệ điểm d.", R_D9),
    ("Ngày 10/9/2026, công ty mua rau của cùng một nông dân tự trồng 3 lần, mỗi lần 2 triệu đồng, trả tiền mặt, có Bảng kê. Nông dân có nơi ở hiện tại tại phường không thuộc địa bàn khó khăn. Chi phí này:",
     ["Được trừ toàn bộ vì mỗi lần dưới 5 triệu", "Không được trừ vì tổng giá trị mua trong ngày của hộ này là 6 triệu, trả tiền mặt", "Được trừ 4 triệu", "Được trừ nếu có hợp đồng"], "B",
     "Ngưỡng 05 triệu tính theo giá trị mua trong ngày của từng hộ, cá nhân: 2 × 3 = 6 triệu ≥ 5 triệu mà trả tiền mặt, không thuộc ngoại lệ địa bàn nên không được trừ.", R_D9),
    ("Công ty mua cá 18 triệu đồng của ngư dân trực tiếp đánh bắt, trả tiền mặt, có Bảng kê. Tại thời điểm trả tiền, ngư dân có \"Nơi ở hiện tại\" thuộc xã có điều kiện KT-XH đặc biệt khó khăn. Chi phí này:",
     ["Không được trừ vì từ 5 triệu trả tiền mặt", "Được trừ vì thuộc ngoại lệ điểm d khoản 1 Điều 9", "Chỉ được trừ 5 triệu", "Được trừ 50%"], "B",
     "Điểm d1: mua hàng có Bảng kê của hộ, cá nhân có Nơi ở hiện tại thuộc địa bàn khó khăn/đặc biệt khó khăn thì không bắt buộc thanh toán không dùng tiền mặt.", R_D9),
    ("Để áp dụng ngoại lệ thanh toán tiền mặt theo địa bàn, căn cứ xác định là:",
     ["Nơi thường trú ghi trên CCCD", "\"Nơi ở hiện tại\" theo pháp luật về cư trú của chủ hộ, cá nhân tại thời điểm doanh nghiệp chi trả", "Trụ sở doanh nghiệp", "Nơi ký hợp đồng"], "B",
     "Căn cứ là Nơi ở hiện tại theo pháp luật cư trú tại thời điểm chi trả, thuộc địa bàn quy định tại khoản 2, 3 Điều 22 NĐ 96/2026.", R_D9),
    ("Trường hợp nào sau đây KHÔNG thuộc ngoại lệ được thanh toán tiền mặt theo điểm d khoản 1 Điều 9?",
     ["Trả lương cho công nhân có nơi ở và làm việc tại xã đặc biệt khó khăn", "Quỹ tín dụng nhân dân trả lãi tiền gửi cho hộ gia đình ở địa bàn khó khăn", "Mua văn phòng phẩm 8 triệu có hóa đơn của công ty TNHH đặt trụ sở tại địa bàn khó khăn", "Mua lâm sản có Bảng kê của người dân ở địa bàn khó khăn"], "C",
     "Ngoại lệ chỉ áp dụng khi thanh toán cho hộ gia đình, cá nhân (kể cả HKD, CNKD), người lao động; mua của doanh nghiệp từ 5 triệu vẫn phải thanh toán không dùng tiền mặt.", R_D9),
    ("Quỹ tín dụng nhân dân trả lãi tiền gửi bằng tiền mặt cho cá nhân có nơi ở hiện tại tại địa bàn đặc biệt khó khăn. Khoản chi lãi này:",
     ["Không được trừ nếu từ 5 triệu", "Được trừ theo ngoại lệ điểm d3", "Chỉ được trừ khi có hóa đơn", "Phải chuyển sang chi phí khác"], "B",
     "Điểm d3 khoản 1 Điều 9 (bổ sung bởi NĐ 441/2026).", R_D9),
    ("Theo NĐ 441/2026, thu nhập của doanh nghiệp công nghệ chiến lược, doanh nghiệp công nghệ cao nhóm 1 được áp dụng thuế suất:",
     ["10% trong 15 năm", "10% trong 25 năm", "17% trong 10 năm", "15% suốt thời gian hoạt động"], "B",
     "Khoản 1a Điều 19 (mới): 10% trong 25 năm cho đối tượng tại điểm e1 khoản 2 Điều 18.", "Khoản 1a Điều 19 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Doanh nghiệp sản xuất sản phẩm công nghệ cao (điểm e2 khoản 2 Điều 18) được áp dụng thuế suất ưu đãi:",
     ["10% trong 25 năm", "10% trong 15 năm", "17% trong 10 năm", "Không được ưu đãi"], "C",
     "NĐ 441/2026 bổ sung điểm d khoản 4 Điều 19: 17% trong 10 năm.", "Điểm d khoản 4 Điều 19 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Đối tượng nào thuộc điểm e1 khoản 2 Điều 18 (ưu đãi 10% trong 25 năm)?",
     ["Doanh nghiệp công nghệ cao nhóm 2", "Doanh nghiệp khoa học và công nghệ", "Trung tâm nghiên cứu và phát triển công nghệ chiến lược", "Doanh nghiệp sản xuất sản phẩm công nghệ cao"], "C",
     "e1 gồm trung tâm R&D công nghệ chiến lược, DN công nghệ chiến lược, trung tâm R&D công nghệ cao, DN CNC nhóm 1. DN CNC nhóm 2 và DN KH&CN thuộc điểm e; DN sản xuất sản phẩm CNC thuộc e2.", R_UD),
    ("Doanh nghiệp có doanh thu từ dự án từ năm 2025, đến năm 2027 mới được cấp văn bản xác nhận doanh nghiệp sản xuất sản phẩm công nghệ cao. Thời gian áp dụng thuế suất ưu đãi tính từ:",
     ["Năm 2025", "Năm 2026", "Năm 2027", "Năm 2028"], "C",
     "Văn bản xác nhận cấp sau thời điểm phát sinh doanh thu thì thời gian thuế suất ưu đãi tính từ năm được cấp.", "Khoản 7 Điều 19 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("DN được cấp Giấy chứng nhận DN khoa học và công nghệ năm 2027 (sau khi đã có thu nhập). Năm 2027, 2028, 2029 DN đều không có thu nhập chịu thuế. Thời gian miễn, giảm thuế tính từ năm:",
     ["2027", "2028", "2030", "Năm đầu tiên có thu nhập chịu thuế, không giới hạn"], "C",
     "Năm cấp chưa có thu nhập chịu thuế thì tính từ năm đầu có thu nhập chịu thuế; nếu 3 năm đầu kể từ năm cấp (2027–2029) không có thì tính từ năm thứ 4 kể từ năm cấp: 2030.", "Khoản 4 Điều 20 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Doanh nghiệp được cấp văn bản xác nhận doanh nghiệp công nghệ cao nhiều lần. Thời gian ưu đãi được xác định theo:",
     ["Văn bản cấp lần gần nhất", "Văn bản cấp lần đầu tiên", "Văn bản có thời hạn dài nhất", "Doanh nghiệp tự chọn"], "B",
     "Cấp nhiều lần thì áp dụng theo văn bản, Giấy chứng nhận, Giấy xác nhận cấp lần đầu tiên.", "Khoản 7 Điều 19, khoản 4 Điều 20 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Doanh nghiệp đã hưởng hết ưu đãi thuế TNDN, sau đó được cấp văn bản xác nhận doanh nghiệp công nghệ cao. Doanh nghiệp:",
     ["Không được hưởng thêm ưu đãi", "Được hưởng lại toàn bộ ưu đãi như doanh nghiệp mới", "Được hưởng ưu đãi cho thời gian còn lại = thời gian ưu đãi theo mức mới trừ thời gian đã hưởng", "Chỉ được giảm 30% thuế"], "C",
     "Thời gian còn lại = thời gian ưu đãi theo mức áp dụng cho DN công nghệ cao trừ thời gian đã hưởng (số năm miễn, giảm và thuế suất ưu đãi).", "Điểm b khoản 2 Điều 23 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Doanh nghiệp công nghệ cao có kỳ tính thuế đầu tiên phát sinh doanh thu dưới 12 tháng thì:",
     ["Bắt buộc hưởng ưu đãi ngay từ kỳ đầu", "Bắt buộc hưởng ưu đãi từ kỳ tiếp theo", "Được chọn hưởng ưu đãi ngay kỳ đầu hoặc đăng ký hưởng từ kỳ tiếp theo; nếu chọn kỳ tiếp theo thì kỳ đầu phải nộp thuế", "Không được ưu đãi kỳ đầu và không phải nộp thuế"], "C",
     "Điểm a khoản 6 Điều 23 sửa đổi bởi NĐ 441/2026.", "Điểm a khoản 6 Điều 23 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("Doanh nghiệp công nghệ cao được hưởng ưu đãi thuế TNDN đối với khoản thu nhập nào?",
     ["Toàn bộ thu nhập kể cả chuyển nhượng bất động sản", "Thu nhập từ hoạt động công nghệ cao và các khoản thu nhập có liên quan đến hoạt động đó", "Chỉ thu nhập xuất khẩu", "Chỉ lãi tiền gửi"], "B",
     "Khoản 11 Điều 23: ưu đãi với thu nhập từ hoạt động công nghệ chiến lược, CNC, sản xuất sản phẩm CNC, kết quả nghiên cứu KH&PTCN và thu nhập liên quan.", "Khoản 11 Điều 23 NĐ 320/2025/NĐ-CP (sđ " + R + ")"),
    ("NĐ 441/2026 có hiệu lực từ 14/12/2026. Các quy định ưu đãi đối với doanh nghiệp công nghệ cao, công nghệ chiến lược được áp dụng từ:",
     ["01/01/2026", "01/3/2026", "01/7/2026", "01/01/2027"], "C",
     "Khoản 2 Điều 6: khoản 1–4 Điều 2, Điều 3, 4, 5 áp dụng từ 01/7/2026; khoản 5, 6 Điều 2 từ 01/3/2026; còn lại áp dụng từ kỳ tính thuế 2026.", "Điều 6 " + R),
    ("Từ 01/3/2026, địa bàn có điều kiện kinh tế – xã hội khó khăn, đặc biệt khó khăn để hưởng ưu đãi thuế TNDN được xác định theo:",
     ["Phụ lục NĐ 31/2021/NĐ-CP", "Khoản 2, 3 Điều 22 NĐ 96/2026/NĐ-CP hướng dẫn Luật Đầu tư", "Quyết định của UBND tỉnh", "Thông tư của Bộ Tài chính"], "B",
     "Khoản 6 Điều 2 NĐ 441/2026 sửa điểm a, b khoản 3 Điều 18, áp dụng từ 01/3/2026.", "Khoản 3 Điều 18 NĐ 320/2025/NĐ-CP (sđ " + R + "); khoản 3 Điều 6 " + R),
]

def mk_q(i, t):
    q, opts, ans, ex, ref = t
    return {"id": f"nd441-q{i}", "topic": "tndn", "q": q, "options": opts, "answer": "ABCD".index(ans), "explain": ex, "ref": ref}

exercises = [
    {"id": "nd441-x1", "topic": "tndn", "title": "Bảng kê, tiền mặt và ngoại lệ địa bàn (NĐ 441/2026)",
     "prompt": "Công ty H (sản xuất thực phẩm, không ưu đãi), năm 2026: tổng doanh thu 12.000 triệu; lợi nhuận kế toán trước thuế 800 triệu. Chi phí kế toán gồm:\n1. Ngày 10/9 mua rau của một nông dân tự trồng 12 triệu, trả tiền mặt, có Bảng kê; nông dân có nơi ở hiện tại tại phường không thuộc địa bàn khó khăn.\n2. Ngày 15/9 mua cá của ngư dân trực tiếp đánh bắt 18 triệu, trả tiền mặt, có Bảng kê; ngư dân có nơi ở hiện tại tại xã đặc biệt khó khăn.\n3. Mua bao bì của một hộ kinh doanh doanh thu năm 700 triệu: 20 ngày, mỗi ngày 3 triệu, trả tiền mặt, có Bảng kê.\n4. Trả lương bằng tiền mặt 150 triệu cho công nhân có nơi ở hiện tại và làm việc tại trang trại ở xã có điều kiện KT-XH khó khăn.\n5. Mua văn phòng phẩm của công ty TNHH, hóa đơn 8 triệu, trả tiền mặt một lần.\nYêu cầu: chi phí không được trừ, thu nhập tính thuế, thuế TNDN phải nộp (không có lỗ chuyển, thu nhập miễn thuế).",
     "steps": [{"label": "Chi phí không được trừ", "answer": 20000000, "unit": "đồng", "tol": 2},
               {"label": "Thu nhập tính thuế", "answer": 820000000, "unit": "đồng", "tol": 2},
               {"label": "Thuế TNDN phải nộp", "answer": 139400000, "unit": "đồng", "tol": 2}],
     "solution": "• (1) 12 triệu/ngày/hộ ≥ 5 triệu, trả tiền mặt, không thuộc địa bàn ngoại lệ → không được trừ 12.\n• (2) Ngoại lệ d1 (nơi ở hiện tại tại xã đặc biệt khó khăn) → được trừ.\n• (3) HKD dưới ngưỡng chịu GTGT được lập Bảng kê; mỗi ngày 3 triệu < 5 triệu → được trừ 60.\n• (4) Ngoại lệ d2 → được trừ.\n• (5) Mua của doanh nghiệp, hóa đơn từ 5 triệu trả tiền mặt (điểm c, không có ngoại lệ) → không được trừ 8.\n• Không được trừ = 12 + 8 = 20; TNTT = 800 + 20 = 820 triệu.\n• Doanh thu 12 tỷ (trên 3 tỷ đến 50 tỷ, trên 10 tỷ nên không được giảm 30% theo NĐ 398/2026): 820 × 17% = 139,4 triệu.",
     "ref": R_D9 + "; Luật 67/2025/QH15"},
    {"id": "nd441-x2", "topic": "tndn", "title": "Thời điểm tính ưu đãi khi cấp văn bản xác nhận sau (NĐ 441/2026)",
     "prompt": "Công ty S thực hiện dự án đầu tư mới, có doanh thu từ năm 2025, có thu nhập chịu thuế từ năm 2026. Năm 2027 Công ty được cấp văn bản xác nhận doanh nghiệp sản xuất sản phẩm công nghệ cao lần đầu (thuế suất 17% trong 10 năm; miễn thuế 2 năm, giảm 50% trong 4 năm tiếp theo). Năm 2030, thu nhập tính thuế từ hoạt động được ưu đãi là 4.000 triệu.\nYêu cầu: năm đầu tiên được miễn thuế, năm cuối cùng được giảm 50%, năm cuối cùng áp dụng thuế suất 17%, thuế TNDN phải nộp năm 2030 (không xét giảm thuế khác).",
     "steps": [{"label": "Năm đầu tiên được miễn thuế", "answer": 2027, "unit": "năm", "tol": 0},
               {"label": "Năm cuối cùng được giảm 50%", "answer": 2032, "unit": "năm", "tol": 0},
               {"label": "Năm cuối cùng áp dụng thuế suất 17%", "answer": 2036, "unit": "năm", "tol": 0},
               {"label": "Thuế TNDN phải nộp năm 2030", "answer": 340000000, "unit": "đồng", "tol": 2}],
     "solution": "• Văn bản xác nhận cấp sau khi đã có thu nhập → miễn, giảm tính từ năm cấp 2027: miễn 2027–2028, giảm 50% 2029–2032.\n• Cấp sau khi đã có doanh thu → thuế suất 17% tính từ năm cấp: 2027–2036.\n• Năm 2030 thuộc thời gian giảm 50%: 4.000 × 17% × 50% = 340 triệu.",
     "ref": "Điểm d khoản 4, khoản 7 Điều 19; khoản 4 Điều 20 NĐ 320/2025/NĐ-CP (sđ " + R + ")"},
]

essay = {
    "id": "tl-nd441-01", "title": "Ưu đãi doanh nghiệp công nghệ cao nhóm 1 (NĐ 441/2026)", "points": 3, "minutes": 25, "unit": "triệu đồng",
    "prompt": "Công ty K đã có thu nhập chịu thuế từ năm 2024, chưa từng hưởng ưu đãi thuế TNDN. Năm 2027 Công ty được cấp văn bản xác nhận doanh nghiệp công nghệ cao nhóm 1 lần đầu. Tổng doanh thu mỗi năm đều trên 50 tỷ đồng. Thu nhập tính thuế từ hoạt động công nghệ cao (đủ điều kiện ưu đãi): năm 2027: 5.000; năm 2031: 6.000; năm 2040: 8.000; năm 2052: 10.000.\nYêu cầu: thuế TNDN phải nộp của từng năm 2027, 2031, 2040, 2052 (không xét giảm thuế khác).",
    "lines": [
        {"label": "Thuế TNDN năm 2027", "answer": 0, "pts": 0.75, "explain": "Năm cấp văn bản (cấp sau khi có thu nhập) là năm miễn thứ 1 (miễn 2027–2030)"},
        {"label": "Thuế TNDN năm 2031", "answer": 300, "pts": 0.75, "explain": "Năm giảm 50% thứ 1 (2031–2039): 6.000 × 10% × 50%"},
        {"label": "Thuế TNDN năm 2040", "answer": 800, "pts": 0.75, "explain": "Hết miễn, giảm; vẫn trong 25 năm thuế suất 10% (2027–2051): 8.000 × 10%"},
        {"label": "Thuế TNDN năm 2052", "answer": 2000, "pts": 0.75, "explain": "Hết 25 năm ưu đãi; doanh thu trên 50 tỷ: 10.000 × 20%"},
    ],
    "solution": "DN công nghệ cao nhóm 1 thuộc điểm e1 khoản 2 Điều 18: thuế suất 10% trong 25 năm (khoản 1a Điều 19), miễn 4 năm, giảm 50% 9 năm (điểm a khoản 1 Điều 20). Văn bản xác nhận cấp sau thời điểm có doanh thu, thu nhập nên thuế suất ưu đãi và miễn, giảm đều tính từ năm cấp 2027: miễn 2027–2030; giảm 2031–2039; thuế suất 10% đến hết 2051. Từ 2052 áp dụng thuế suất 20%. Thuế: 0; 300; 800; 2.000.",
    "ref": "Khoản 2 Điều 18; khoản 1a, khoản 7 Điều 19; khoản 1, 4 Điều 20 NĐ 320/2025/NĐ-CP (sđ " + R + ")",
}

# ---- 1. Gói bổ sung mới ----
pack3 = {"notes": notes,
         "cards": [{"id": f"nd441-c{i}", "topic": "tndn", "front": f, "back": b, "ref": r} for i, (f, b, r) in enumerate(cards, 1)],
         "questions": [mk_q(i, t) for i, t in enumerate(Q, 1)],
         "exercises": exercises}
with open(P("dai-ly-thue", "bo-sung-thue-3.json"), "w", encoding="utf-8") as f:
    json.dump(pack3, f, ensure_ascii=False, indent=1)

# ---- 2. Sửa gói chính (giữ định dạng 1 dòng) ----
fp = P("dai-ly-thue", "phap-luat-thue.json")
T = json.load(open(fp, encoding="utf-8"))
def find(kind, id_): return next(x for x in T[kind] if x["id"] == id_)
n20 = find("notes", "n20")
n20["body"] = ("1. Thực tế phát sinh, liên quan đến hoạt động sản xuất kinh doanh.\n2. Có hóa đơn, chứng từ hợp pháp; mua của người không có hóa đơn (nông, lâm, thủy sản, thủ công, phế liệu, đồ dùng của hộ gia đình, cá nhân; HKD, CNKD doanh thu dưới ngưỡng chịu thuế GTGT) thì lập Bảng kê thu mua kèm chứng từ chi trả.\n"
               "3. Hóa đơn từng lần từ 5 triệu đồng trở lên phải có chứng từ thanh toán không dùng tiền mặt; mua có Bảng kê thì tính 5 triệu theo giá trị mua trong ngày của từng hộ, cá nhân.\n"
               "4. Ngoại lệ (NĐ 441/2026): người nhận tiền có Nơi ở hiện tại thuộc địa bàn KT-XH khó khăn, đặc biệt khó khăn (mua có Bảng kê, trả lương NLĐ làm việc tại địa bàn đó, QTDND trả lãi) thì không bắt buộc thanh toán không dùng tiền mặt.\n"
               "Chi R&D được tính vào chi phí được trừ tối đa 200% chi phí thực tế.")
n20["ref"] = "Luật Thuế TNDN 67/2025/QH15; Điều 9 NĐ 320/2025/NĐ-CP (sđ NĐ 141/2026, " + R + "); TT 20/2026/TT-BTC"
q28 = find("questions", "d2d-28")
q28["q"] = "Chi phí mua nông sản của người trực tiếp sản xuất bán ra (không có hóa đơn) được trừ khi:"
q28["options"][1] = "Lập Bảng kê thu mua hàng hóa, dịch vụ do người đại diện theo pháp luật hoặc người được ủy quyền ký và chịu trách nhiệm, kèm chứng từ chi trả tiền"
q28["explain"] = "Được lập Bảng kê thu mua làm căn cứ, kèm chứng từ chi trả tiền cho người bán. Giá trị mua trong ngày của từng hộ, cá nhân từ 5 triệu trở lên phải thanh toán không dùng tiền mặt (trừ người bán có nơi ở hiện tại tại địa bàn khó khăn, đặc biệt khó khăn)."
q28["ref"] = R_D9
q24 = find("questions", "d2d-24")
if "441" not in q24["explain"]: q24["explain"] += " NĐ 441/2026: nếu văn bản xác nhận DN công nghệ cao, KH&CN… cấp sau khi đã có thu nhập thì tính từ năm được cấp."
q24["ref"] = "Khoản 1, 4 Điều 14 Luật Thuế TNDN 67/2025/QH15; khoản 1, 4 Điều 20 NĐ 320/2025/NĐ-CP (sđ " + R + ")"
T["version"] = "2026.12.17"
with open(fp, "w", encoding="utf-8") as f:
    json.dump(T, f, ensure_ascii=False)

# ---- 3. Bài tự luận ----
fe = P("dai-ly-thue", "tu-luan-thue.json")
E = json.load(open(fe, encoding="utf-8"))
E["essays"] = [e for e in E["essays"] if e["id"] != essay["id"]] + [essay]
with open(fe, "w", encoding="utf-8") as f:
    json.dump(E, f, ensure_ascii=False, indent=1)

# ---- 4. Lịch học ----
fl = P("dai-ly-thue", "lich-hoc.json")
L = json.load(open(fl, encoding="utf-8"))
for s in L["sessions"]:
    d0 = s["do"][0]
    if d0.startswith("TNDN: chi phí được trừ") and "441" not in d0:
        s["do"][0] = "TNDN: chi phí được trừ (NĐ 320/2025 sđ NĐ 441/2026: Bảng kê, tiền mặt theo ngày, ngoại lệ địa bàn khó khăn; TT 20/2026)"
    if d0.startswith("TNDN: thuế suất 15/17/20%") and "441" not in d0:
        s["do"][0] = d0.replace("ưu đãi;", "ưu đãi (NĐ 441/2026: công nghệ chiến lược, CNC nhóm 1 10%/25 năm; SX sản phẩm CNC 17%/10 năm);")
L["legalAsOf"] = "17/12/2026"
with open(fl, "w", encoding="utf-8") as f:
    json.dump(L, f, ensure_ascii=False, indent=1)

# ---- 5. Catalog ----
fc = P("catalog.json")
C = json.load(open(fc, encoding="utf-8"))
sub = next(s for s in C["exams"][0]["subjects"] if s["id"] == "thue")
if "data/dai-ly-thue/bo-sung-thue-3.json" not in sub["extra"]:
    sub["extra"].append("data/dai-ly-thue/bo-sung-thue-3.json")
C["updated"] = "17/12/2026 (bản 11 – NĐ 441/2026 sửa NĐ 320/2025 về TNDN)"
with open(fc, "w", encoding="utf-8") as f:
    json.dump(C, f, ensure_ascii=False, indent=1)
print("OK", {k: len(v) for k, v in pack3.items()})
