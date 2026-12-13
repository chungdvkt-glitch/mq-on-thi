# Sửa sau đối chiếu NotebookLM lần 1 (13/12/2026), anh Chung chốt "Sửa theo NotebookLM".
# exec trong gen_dai_ly_thue.py sau khi dựng xong T và K; sửa theo id, không đổi id.
_IDX = {}
for _p in (T, K):
    for _q in _p["questions"]:
        _IDX[_q["topic"] + "-" + _q["id"]] = _q

def S(code, q=None, options=None, answer=None, explain=None, ref=None):
    d = _IDX[code]
    if q is not None: d["q"] = q
    if options is not None: d["options"] = options
    if answer is not None: d["answer"] = "ABCD".index(answer)
    if explain is not None: d["explain"] = explain
    if ref is not None: d["ref"] = ref
    d.pop("review", None)
    d["checked"] = "NotebookLM 13/12/2026"

# ---------- Thuế GTGT ----------
S("gtgt-d1g-16",
  options=["Ngày ký hợp đồng", "Thời điểm hoàn thành việc đối soát dữ liệu giữa các bên, chậm nhất không quá ngày 07 của tháng sau", "Ngày ghi chỉ số đồng hồ", "Ngày khách hàng thanh toán"],
  answer="B",
  explain="Cung cấp điện, nước sạch: thời điểm xác định thuế là thời điểm hoàn thành đối soát dữ liệu giữa các bên, chậm nhất không quá ngày 07 của tháng sau tháng phát sinh (hoặc 07 ngày kể từ ngày kết thúc kỳ quy ước). Quy định cũ lấy ngày ghi chỉ số đồng hồ không còn áp dụng.",
  ref="NĐ hướng dẫn Luật GTGT (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-28",
  q="Thuế GTGT đầu vào của tài sản cố định, máy móc, thiết bị chuyên dùng phục vụ sản xuất sản phẩm quốc phòng, an ninh:",
  options=["Không được khấu trừ", "Được khấu trừ toàn bộ", "Được hoàn ngay", "Được khấu trừ 50%"],
  answer="A",
  explain="TSCĐ, máy móc, thiết bị chuyên dùng phục vụ sản xuất quốc phòng, an ninh không được khấu trừ thuế GTGT đầu vào. TSCĐ phục vụ nghiên cứu khoa học dùng cho SXKD hàng hóa, dịch vụ chịu thuế thì khấu trừ theo nguyên tắc chung.",
  ref="Điểm a khoản 13, khoản 1 Điều 23 NĐ hướng dẫn Luật GTGT (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-36",
  q="Hàng hóa xuất khẩu đã có xác nhận của cơ quan hải quan nhưng không có chứng từ thanh toán không dùng tiền mặt (không đủ hồ sơ để khấu trừ). Doanh nghiệp:",
  options=["Vẫn được áp dụng 0% và khấu trừ đầu vào", "Không được khấu trừ thuế GTGT đầu vào, không phải tính thuế GTGT đầu ra", "Phải nộp thuế 10% như hàng nội địa", "Được miễn thuế và hoàn thuế đầu vào"],
  answer="B",
  explain="Hàng xuất khẩu đã có xác nhận hải quan nhưng không đủ thủ tục, hồ sơ về điều kiện khấu trừ thì không được khấu trừ đầu vào và không phải tính thuế đầu ra. Riêng hàng gia công chuyển tiếp mới phải tính, nộp thuế như hàng tiêu thụ nội địa.",
  ref="Khoản 3 Điều 27, khoản 9 Điều 28 NĐ hướng dẫn Luật GTGT (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-37",
  q="Đại lý bán hàng hóa đúng giá hưởng hoa hồng (không thuộc các dịch vụ bưu chính, viễn thông, xổ số, vé máy bay, ô tô, tàu hỏa...). Đối với tiền hoa hồng, đại lý:",
  options=["Phải kê khai, tính nộp thuế GTGT trên tiền hoa hồng", "Không phải kê khai, tính nộp thuế GTGT", "Nộp thuế 5% trên doanh thu hàng bán hộ", "Nộp thuế 1% trên doanh thu hàng bán hộ"],
  answer="A",
  explain="Giá tính thuế của hoạt động đại lý hưởng hoa hồng là tiền hoa hồng chưa có thuế GTGT. Chỉ đại lý bán đúng giá hưởng hoa hồng của một số dịch vụ quy định (bưu chính, viễn thông, xổ số, vé máy bay, ô tô, tàu hỏa...) mới không phải tính thuế.",
  ref="NĐ hướng dẫn Luật GTGT (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-38",
  options=["Có số thuế đầu vào lớn hơn đầu ra trong 1 tháng", "Giải thể, phá sản có số thuế nộp thừa hoặc thuế đầu vào chưa khấu trừ hết", "Vừa thành lập", "Có lỗ trong năm"],
  answer="B",
  explain="Cơ sở nộp thuế theo phương pháp khấu trừ được hoàn khi giải thể, phá sản có thuế nộp thừa hoặc thuế đầu vào chưa khấu trừ hết. Quy định mới không còn hoàn thuế khi chuyển đổi sở hữu, chuyển đổi doanh nghiệp.",
  ref="NĐ hướng dẫn Luật GTGT (VBHN 18/VBHN-BTC)")
S("gtgt-d1g-15",
  explain="Hàng nhập khẩu: thời điểm xác định thuế GTGT là thời điểm xác định thuế nhập khẩu theo pháp luật thuế XNK, tức thời điểm đăng ký tờ khai hải quan.",
  ref="Khoản 2 Điều 15 NĐ hướng dẫn Luật GTGT (VBHN 18/VBHN-BTC); khoản 2 Điều 8 Luật Thuế XNK 107/2016/QH13")

# ---------- TNCN ----------
S("tncn-q56",
  answer="A",
  explain="Theo NĐ 253/2026, tổ chức chi trả tiền công, thù lao cho cá nhân không ký HĐLĐ (hoặc HĐLĐ dưới 3 tháng) dưới 05 triệu đồng/lần thì không phải khấu trừ thuế; 3 triệu đồng nên số khấu trừ là 0 đồng.",
  ref="Khoản 2 Điều 50 NĐ 253/2026/NĐ-CP")
S("tncn-q57",
  options=["Mỗi ngày tính 0,5 ngày", "Ngày đến và ngày đi mỗi ngày tính là 01 ngày; nhập cảnh và xuất cảnh trong cùng một ngày thì tính chung là 01 ngày", "Không tính", "Chỉ tính ngày đến"],
  answer="B",
  explain="Theo NĐ 253/2026, ngày đến tính 01 ngày, ngày đi tính 01 ngày; chỉ trường hợp nhập cảnh và xuất cảnh trong cùng một ngày mới tính chung là 01 ngày cư trú.",
  ref="Khoản 1 Điều 4 NĐ 253/2026/NĐ-CP")

# ---------- Quản lý thuế ----------
S("qlt-d1q-12",
  options=["03 ngày làm việc", "06 ngày làm việc kể từ ngày cơ quan thuế thông báo chấp nhận hồ sơ hoàn thuế", "15 ngày", "40 ngày"],
  answer="B",
  explain="Hoàn trước, kiểm tra sau: chậm nhất 06 ngày làm việc kể từ ngày cơ quan thuế có thông báo chấp nhận hồ sơ (không tính từ ngày nhận đủ hồ sơ).",
  ref="Điểm a khoản 2 Điều 31 NĐ 252/2026/NĐ-CP")
S("qlt-d1q-13",
  options=["15 ngày kể từ ngày nhận đủ hồ sơ", "Chậm nhất 10 ngày làm việc kể từ ngày cơ quan thuế ban hành kết luận hoặc quyết định xử lý sau kiểm tra tại trụ sở người nộp thuế", "40 ngày kể từ ngày nhận đủ hồ sơ", "60 ngày"],
  answer="B",
  explain="Kiểm tra trước, hoàn sau: chậm nhất 10 ngày làm việc kể từ ngày ban hành kết luận hoặc quyết định xử lý sau kiểm tra. Mốc 40 ngày của quy định cũ không còn.",
  ref="Điểm b khoản 2 Điều 31 NĐ 252/2026/NĐ-CP")

# ---------- Hóa đơn ----------
S("hoadon-d1h-2",
  q="Hộ, cá nhân kinh doanh có doanh thu năm bao nhiêu thì phải áp dụng hóa đơn điện tử có mã hoặc hóa đơn điện tử khởi tạo từ máy tính tiền có kết nối dữ liệu với cơ quan thuế?",
  options=["Trên 500 triệu đồng", "Trên 1 tỷ đồng", "Trên 3 tỷ đồng", "Trên 10 tỷ đồng"],
  answer="B",
  explain="Hộ, cá nhân kinh doanh có doanh thu năm trên 01 tỷ đồng (không phải từ 1 tỷ trở lên) phải áp dụng HĐĐT có mã hoặc HĐĐT khởi tạo từ máy tính tiền kết nối dữ liệu với CQT.",
  ref="NĐ 254/2026/NĐ-CP")
S("hoadon-d1h-9",
  q="Hóa đơn điện tử đã lập (kể cả đã được cơ quan thuế cấp mã) sai tên, địa chỉ người mua nhưng không sai mã số thuế, hàng hóa, số tiền, thuế suất, tiền thuế. Người bán:",
  options=["Lập hóa đơn điều chỉnh giảm toàn bộ", "Thông báo cho người mua và gửi cơ quan thuế Mẫu 04/SS-HĐĐT, không phải lập lại hóa đơn", "Hủy hóa đơn và lập hóa đơn mới", "Không phải xử lý"],
  answer="B",
  explain="Sai tên, địa chỉ (không sai MST, số tiền, thuế suất, tiền thuế, hàng hóa): gửi Mẫu 04/SS-HĐĐT, không phải lập lại hóa đơn. Sai MST, hàng hóa, số tiền, thuế suất, tiền thuế thì lập hóa đơn điều chỉnh hoặc thay thế.",
  ref="NĐ 254/2026/NĐ-CP")

# ---------- Hộ kinh doanh ----------
S("hkd-d2k-7",
  q="Hộ kinh doanh cho thuê bất động sản có doanh thu năm trên 01 tỷ đồng thì về hóa đơn:",
  options=["Không phải sử dụng hóa đơn điện tử vì là hoạt động cho thuê tài sản", "Phải áp dụng hóa đơn điện tử như hộ kinh doanh khác (không có miễn trừ riêng cho cho thuê BĐS)", "Chỉ dùng hóa đơn giấy mua của cơ quan thuế", "Chỉ phải lập bảng kê"],
  answer="B",
  explain="Nguồn không có quy định miễn hóa đơn điện tử riêng cho cho thuê BĐS. Hộ, cá nhân kinh doanh có doanh thu năm trên 01 tỷ đồng phải áp dụng HĐĐT; từ 01 tỷ trở xuống đăng ký sử dụng nếu đáp ứng điều kiện và có nhu cầu.",
  ref="Khoản 5 Điều 8 NĐ 68/2026/NĐ-CP (sửa đổi bởi khoản 2 Điều 1 NĐ 141/2026/NĐ-CP)")
S("hkd-d2k-4",
  options=["Doanh thu chưa bao gồm thuế GTGT", "Toàn bộ tiền bán hàng, gia công, hoa hồng, cung ứng dịch vụ, bao gồm cả các khoản phụ thu, phí thu thêm mà hộ được hưởng", "Lợi nhuận", "Doanh thu trừ chi phí"],
  answer="B",
  explain="Doanh thu tính thuế theo phương pháp tỷ lệ trên doanh thu là tổng số tiền bán hàng hóa, dịch vụ, bao gồm các khoản phụ thu, phí thu thêm mà cơ sở kinh doanh được hưởng.",
  ref="Điều 12 Luật Thuế GTGT (VBHN 114/VBHN-VPQH); NĐ 68/2026/NĐ-CP")

# ---------- TTĐB, XNK ----------
S("khac-d4k-1",
  options=["Điều hòa nhiệt độ công suất trên 90.000 BTU", "Điều hòa nhiệt độ công suất trên 24.000 BTU đến 90.000 BTU", "Xe máy điện mọi loại", "Tủ lạnh"],
  answer="B",
  explain="Theo Luật Thuế TTĐB 2025, điều hòa nhiệt độ công suất trên 24.000 BTU đến 90.000 BTU (trừ loại chỉ để lắp trên phương tiện vận tải) chịu thuế TTĐB.",
  ref="Điểm h khoản 1 Điều 2 Luật Thuế TTĐB (VBHN 111/VBHN-VPQH)")
S("khac-d4k-13",
  options=["Ngày hàng về cảng", "Thời điểm đăng ký tờ khai hải quan", "Ngày thanh toán", "Ngày nhập kho"],
  answer="B",
  explain="Thời điểm tính thuế xuất khẩu, nhập khẩu là thời điểm đăng ký tờ khai hải quan.",
  ref="Khoản 2 Điều 8 Luật Thuế XNK 107/2016/QH13")

# ---------- Nhà thầu nước ngoài ----------
S("ntnn-d2n-7",
  q="Doanh nghiệp Việt Nam nộp thuế GTGT theo phương pháp khấu trừ mua dịch vụ quảng cáo của nhà cung cấp nước ngoài trên nền tảng thương mại điện tử, nền tảng số thì:",
  options=["Nhà cung cấp nước ngoài tự khai, doanh nghiệp không phải làm gì", "Doanh nghiệp có trách nhiệm khấu trừ, nộp thay thuế GTGT và thuế TNDN cho nhà cung cấp nước ngoài", "Không phải hạch toán chi phí", "Chỉ nộp thay thuế TNDN"],
  answer="B",
  explain="Tổ chức kinh doanh tại Việt Nam áp dụng phương pháp khấu trừ thuế GTGT khi mua hàng hóa, dịch vụ của nhà cung cấp nước ngoài trên nền tảng TMĐT, nền tảng số vẫn có trách nhiệm khấu trừ, nộp thay thuế GTGT (đối với dịch vụ) và thuế TNDN. Nhà cung cấp nước ngoài chỉ trực tiếp khai, nộp với giao dịch còn lại.",
  ref="Luật QLT 108/2025/QH15; NĐ 252/2026/NĐ-CP")

# ---------- Kế toán ----------
S("luatkt-d3l-9",
  options=["Không được thuê", "Thuê doanh nghiệp dịch vụ kế toán, hoặc cá nhân kinh doanh dịch vụ kế toán đáp ứng tiêu chuẩn làm kế toán trưởng theo Luật 62/2026/QH16", "Chỉ thuê người nhà", "Chỉ khi có giấy phép riêng của Bộ Tài chính"],
  answer="B",
  explain="Đơn vị được ký hợp đồng thuê tổ chức, cá nhân kinh doanh dịch vụ kế toán làm kế toán trưởng. Luật 62/2026/QH16 (hiệu lực 01/3/2027) chuyển dịch vụ kế toán từ tiền kiểm sang hậu kiểm và quy định 3 loại cá nhân cung cấp dịch vụ kế toán; khái niệm “chứng chỉ hành nghề dịch vụ kế toán” cũ không còn dùng.",
  ref="Luật 62/2026/QH16 sửa đổi Luật Kế toán")
S("luatkt-q28",
  options=["30 ngày kể từ ngày kết thúc kỳ kế toán năm", "60 ngày", "90 ngày kể từ ngày kết thúc kỳ kế toán năm", "120 ngày"],
  answer="C",
  explain="Theo TT 99/2025/TT-BTC, BCTC năm nộp chậm nhất 90 ngày kể từ ngày kết thúc kỳ kế toán năm (bỏ mốc 30 ngày riêng cho DNTN, công ty hợp danh của chế độ cũ).",
  ref="Điều 25 TT 99/2025/TT-BTC; khoản 3 Điều 29 Luật Kế toán")
S("luatkt-q31",
  options=["Cải chính", "Ghi số âm", "Ghi điều chỉnh: lập chứng từ điều chỉnh và ghi thêm số chênh lệch cho đúng", "Không cần sửa"],
  answer="C",
  explain="Ghi đúng tài khoản nhưng số tiền nhỏ hơn thực tế: lập chứng từ điều chỉnh và ghi thêm số chênh lệch (Luật Kế toán gọi là ghi điều chỉnh, trước đây quen gọi là ghi bổ sung).",
  ref="Điểm c khoản 1 Điều 27 Luật Kế toán (VBHN 41/VBHN-VPQH)")
S("nghiepvu-d5-14",
  q="Nợ phải trả 5.000 USD ghi sổ 25.200 đ/USD. Cuối năm đánh giá lại theo tỷ giá chuyển khoản trung bình của ngân hàng thương mại nơi doanh nghiệp thường xuyên giao dịch là 25.500 đ/USD. Chênh lệch tỷ giá là:",
  explain="Theo TT 99/2025, nợ phải trả gốc ngoại tệ đánh giá lại theo tỷ giá chuyển khoản trung bình của NHTM (không theo tỷ giá bán). Nợ phải trả tăng 5.000 × 300 = 1.500.000 đồng, là lỗ tỷ giá.",
  ref="TT 99/2025/TT-BTC, Phụ lục II, nguyên tắc kế toán nợ phải trả")
S("nguyentac-d3v-25",
  options=["Ghi nhận ngay", "Không ghi nhận; chỉ thuyết minh khi có khả năng thu được lợi ích kinh tế (gần như chắc chắn thì ghi nhận tài sản)", "Ghi vào thu nhập khác", "Ghi giảm nợ"],
  answer="B",
  explain="VAS 18: không ghi nhận tài sản tiềm tàng; trình bày thuyết minh khi có khả năng thu được lợi ích kinh tế. Khi gần như chắc chắn thu được lợi ích thì tài sản đó không còn là tiềm tàng và được ghi nhận.",
  ref="VAS 18")

# ---------- Đồng bộ ghi chú, thẻ nhớ với các câu đã sửa ----------
def SN(pack, kind, id_, old, new):
    for x in pack[kind]:
        if x["id"] == id_:
            for k in ("body", "back", "front"):
                if k in x and old in x[k]:
                    x[k] = x[k].replace(old, new); return
    raise KeyError((kind, id_, old))

SN(T, "notes", "n25", "thu nhập từ 2 triệu đồng/lần trở lên", "thu nhập từ 05 triệu đồng/lần trở lên (NĐ 253/2026; dưới 05 triệu không khấu trừ)")
SN(T, "cards", "c48", "từ 2 triệu đồng/lần trở lên", "từ 05 triệu đồng/lần trở lên (NĐ 253/2026)")
SN(T, "notes", "n26", "Hộ có doanh thu năm từ 1 tỷ đồng trở lên phải dùng hóa đơn điện tử khởi tạo từ máy tính tiền", "Hộ có doanh thu năm trên 1 tỷ đồng phải áp dụng hóa đơn điện tử có mã hoặc khởi tạo từ máy tính tiền (NĐ 254/2026)")
SN(K, "notes", "n14", "Doanh nghiệp tư nhân, công ty hợp danh: nộp BCTC năm chậm nhất 30 ngày kể từ ngày kết thúc kỳ kế toán năm.", "Theo TT 99/2025: BCTC năm nộp chậm nhất 90 ngày kể từ ngày kết thúc kỳ kế toán năm (bỏ mốc 30 ngày riêng cho DNTN, công ty hợp danh).")
SN(K, "notes", "n15", "Phương pháp ghi bổ sung", "Phương pháp ghi điều chỉnh (trước gọi là ghi bổ sung)")
SN(K, "notes", "n15", "ghi số âm hoặc ghi bổ sung", "ghi số âm hoặc ghi điều chỉnh")
SN(K, "cards", "c27", "Cải chính; ghi số âm; ghi bổ sung.", "Cải chính; ghi số âm; ghi điều chỉnh (trước gọi là ghi bổ sung).")

# ---------- Đợt 2 (sau khi nạp thêm nguồn) ----------
S("gtgt-d1g-34",
  q="Theo Nghị quyết 204/2025/QH15 (giảm thuế suất GTGT từ 10% xuống 8%, áp dụng từ 01/7/2025 đến hết 31/12/2026), hàng hóa, dịch vụ nào sau đây KHÔNG được giảm?",
  options=["Dịch vụ ăn uống", "Dịch vụ viễn thông", "Dịch vụ vận tải hành khách", "Đồ dùng gia đình"],
  answer="B",
  explain="NQ 204/2025/QH15 không giảm thuế cho viễn thông, hoạt động tài chính, ngân hàng, chứng khoán, bảo hiểm, kinh doanh bất động sản, sản phẩm kim loại, khai khoáng (trừ than) và hàng chịu TTĐB (trừ xăng). Nghị quyết không loại trừ riêng nhóm công nghệ thông tin. Lưu ý: chính sách hết hiệu lực sau 31/12/2026, cần kiểm tra lại trước kỳ thi.",
  ref="Khoản 1 Điều 1 NQ 204/2025/QH15; NĐ 174/2025/NĐ-CP")
S("tndn-d2d-16", ref="Khoản 3 Điều 16 NĐ 255/2026/NĐ-CP (thay NĐ 132/2020/NĐ-CP)")
for _c in ("nguyentac-q7", "nghiepvu-q20", "luatkt-q32", "luatkt-d3l-3", "luatkt-d3l-8"):
    S(_c)

# ---------- Đợt 3: đã nạp toàn văn Luật 62/2026/QH16 ----------
S("luatkt-d3l-9", ref="Luật 62/2026/QH16: khoản 7 Điều 1 (sửa khoản 1 Điều 56), khoản 2 Điều 1 (bổ sung khoản 20 Điều 3 Luật Kế toán)")
S("luatkt-l62-1", ref="Khoản 1 Điều 3 Luật 62/2026/QH16")
S("luatkt-l62-2", ref="Luật 62/2026/QH16: khoản 15 Điều 1 (bãi bỏ Điều 58, 60-66), khoản 10, khoản 14 Điều 1")
S("luatkt-l62-3", ref="Luật 62/2026/QH16: khoản 2 Điều 1 (bổ sung khoản 19 Điều 3), khoản 11 Điều 1 (sửa Điều 68)")
S("luatkt-l62-4", ref="Khoản 8 Điều 1 Luật 62/2026/QH16 (sửa Điều 57 Luật Kế toán)")
S("luatkt-l62-5", ref="Khoản 8 Điều 1 Luật 62/2026/QH16 (sửa Điều 57 Luật Kế toán)")
S("luatkt-l62-6", ref="Khoản 4 Điều 1 Luật 62/2026/QH16")
S("luatkt-l62-7", ref="Khoản 1 Điều 2 Luật 62/2026/QH16 (sửa khoản 1 Điều 23 Luật Kiểm toán độc lập)")

# ---------- Anh Chung phát hiện 13/12/2026: ngưỡng HKD là 1 tỷ ----------
S("gtgt-d1g-9",
  explain="Hộ, cá nhân kinh doanh có doanh thu năm từ mức Chính phủ quy định trở xuống không chịu thuế GTGT. Mức hiện hành là từ 01 tỷ đồng/năm trở xuống (Luật 09/2026/QH16 giao Chính phủ quy định; NĐ 68/2026 sửa đổi bởi NĐ 141/2026 nâng từ 500 triệu lên 1 tỷ).",
  ref="Luật 09/2026/QH16; khoản 1 Điều 3 NĐ 68/2026/NĐ-CP (sđ bởi khoản 1 Điều 1 NĐ 141/2026/NĐ-CP)")
SN(T, "notes", "n26", "Hộ, cá nhân có doanh thu năm từ ngưỡng không chịu thuế trở xuống không phải nộp thuế GTGT, TNCN.", "Hộ, cá nhân có doanh thu năm từ 1 tỷ đồng trở xuống không chịu thuế GTGT, không phải nộp thuế TNCN (NĐ 68/2026 sđ bởi NĐ 141/2026). Trên 1 tỷ: GTGT tính trên toàn bộ doanh thu, TNCN tính trên phần doanh thu vượt 1 tỷ.")
