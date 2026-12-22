# Lịch học bản 14: mỗi môn một lộ trình riêng, app tự rải vào khoảng ngày anh Chung đặt.
import json,os
P=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","data","dai-ly-thue","lich-hoc.json")
old=json.load(open(P,encoding="utf-8"))
L=[]
def a(topics,lt,bt,tl,tn="Trắc nghiệm 40 câu cùng chuyên đề, chép lại câu sai vào sổ bẫy"): L.append(dict(phase="Thuế",topics=topics.split(),do=[lt,bt,tl,tn]))
a("gtgt","GTGT: thi thử 30 câu + tình huống + tự luận (90 phút)","Chấm theo barem, đọc lại tóm tắt phần làm sai","GTGT: 2 bài tự luận (giá tính thuế, khấu trừ đầu vào)")
a("gtgt","GTGT: đọc lại phần yếu; hoàn thuế, kê khai","GTGT: 6 bài tình huống khấu trừ, phân bổ, hoàn thuế","GTGT: thi thử đề thứ 2, từ 70 điểm thì qua TNDN")
a("tndn","TNDN: người nộp thuế, kỳ tính thuế, thuế suất 15/17/20%, miễn và giảm 30%","TNDN: 6 bài xác định thuế suất, tính thuế","TNDN: chép công thức, tự đặt 2 ví dụ và giải")
a("tndn","TNDN: doanh thu, thời điểm ghi nhận, bán trả góp, cho thuê trả trước","TNDN: 6 bài về doanh thu","TNDN: 1 bài tự luận")
a("tndn","TNDN: 3 điều kiện chi phí được trừ, Bảng kê thu mua, thanh toán không tiền mặt","TNDN: 6 bài chi phí được trừ","TNDN: 1 bài tự luận")
a("tndn","TNDN: chi phí bị khống chế và không được trừ (phúc lợi, ô tô, lãi vay, bảo hiểm)","TNDN: 8 bài loại chi phí","TNDN: 1 bài tự luận quyết toán")
a("tndn","TNDN: thu nhập khác, thu nhập miễn thuế, chuyển nhượng vốn, bất động sản","TNDN: 6 bài thu nhập khác","TNDN: 1 bài tự luận")
a("tndn","TNDN: chuyển lỗ, quỹ KH&CN, ưu đãi thuế","TNDN: 6 bài chuyển lỗ, ưu đãi","TNDN: 1 bài tự luận")
a("tndn","TNDN: tạm nộp 80%, quyết toán, giao dịch liên kết 30% EBITDA","TNDN: 5 bài tạm nộp, lãi vay liên kết","TNDN: làm lại bài tự luận điểm thấp nhất")
a("tndn","TNDN: thi thử 30 câu + tình huống + tự luận (90 phút)","Chấm theo barem, ghi sổ bẫy","Học lại phần sai, làm 3 bài cùng dạng")
a("tncn","TNCN: cư trú và không cư trú, 10 nhóm thu nhập chịu thuế","TNCN: 6 bài xác định cư trú, phạm vi thu nhập","TNCN: thu nhập miễn thuế, nhà ở duy nhất, quan hệ gia đình")
a("tncn","TNCN: tiền lương, khoản không tính thuế, bảo hiểm, giảm trừ 15,5 và 6,2 triệu","TNCN: 8 bài tính thuế lương tháng","TNCN: 1 bài tự luận")
a("tncn","TNCN: biểu 5 bậc, giảm trừ y tế, giáo dục, từ thiện, hưu trí","TNCN: 6 bài quyết toán năm","TNCN: 1 bài tự luận")
a("tncn","TNCN: đầu tư vốn, chuyển nhượng, trúng thưởng, bản quyền, thừa kế","TNCN: 8 bài thuế suất toàn phần","TNCN: 1 bài tự luận")
a("tncn","TNCN: khấu trừ 10%, ủy quyền quyết toán, thời hạn","TNCN: 5 bài khấu trừ, vãng lai","TNCN: làm lại bài tự luận điểm thấp nhất")
a("tncn","TNCN: thi thử 30 câu + tình huống + tự luận (90 phút)","Chấm theo barem, ghi sổ bẫy","Học lại phần sai, làm 3 bài cùng dạng")
a("hkd","Hộ kinh doanh: ngưỡng 1 tỷ, tỷ lệ GTGT và TNCN, giảm 30%","HKD: 8 bài tính theo tỷ lệ và theo thu nhập","HKD: 1 bài tự luận")
a("hkd","Hộ kinh doanh: kê khai, hóa đơn, thương mại điện tử, cho thuê nhà, lên doanh nghiệp","HKD: 5 bài nhiều ngành, nhiều địa điểm","HKD: thi thử theo chuyên đề")
a("ntnn","Nhà thầu nước ngoài: đối tượng, trường hợp không áp dụng, tỷ lệ GTGT và TNDN","Nhà thầu: 8 bài giá gross, tách hợp đồng","Nhà thầu: 1 bài tự luận")
a("ntnn","Nhà thầu nước ngoài: quy đổi giá net 2 bước, khai nộp, khấu trừ","Nhà thầu: 8 bài giá net","Nhà thầu: thi thử theo chuyên đề")
a("khac","Thuế TTĐB: đối tượng, thuế suất 2026–2027, giá tính thuế, khấu trừ","TTĐB: 8 bài hàng trong nước, nhập khẩu","TTĐB: 1 bài tự luận")
a("khac","Thuế xuất nhập khẩu, BVMT, tài nguyên, lệ phí","6 bài hàng nhập khẩu chịu nhiều loại thuế","Thuế khác: thi thử theo chuyên đề")
a("hoadon","Hóa đơn: thời điểm lập, ký hiệu, trường hợp không phải lập","Hóa đơn: tình huống xử lý sai sót, điều chỉnh, thay thế","Hóa đơn: 1 bài tự luận + thi thử theo chuyên đề")
a("qlt","Quản lý thuế: đăng ký, khai thuế, khai bổ sung, nộp thuế, chậm nộp","QLT: 8 bài tiền chậm nộp, thời hạn","QLT: 1 bài tự luận")
a("qlt","Quản lý thuế: hoàn thuế, kiểm tra, cưỡng chế, xử phạt, đại lý thuế","QLT: 8 bài mức phạt","QLT: thi thử theo chuyên đề")
thue=L
F=[dict(phase="Thuế – luyện đề",topics=["all"],do=["Thi thử tổng hợp môn Thuế (150 phút)","Chấm theo barem, ghi sổ bẫy","Học lại chuyên đề yếu nhất trong tab Báo cáo","Sổ câu sai: làm lại tất cả"]),
   dict(phase="Thuế – ôn yếu",topics=["gtgt","tndn"],do=["Đọc lại tóm tắt GTGT, TNDN","4 bài tình huống + 1 bài tự luận GTGT hoặc TNDN","Thi thử chuyên đề có điểm thấp hơn","Sổ câu sai: làm lại tất cả"]),
   dict(phase="Thuế – ôn yếu",topics=["tncn","hkd","ntnn"],do=["Đọc lại tóm tắt TNCN, hộ kinh doanh, nhà thầu","4 bài tình huống + 1 bài tự luận TNCN","Thi thử chuyên đề có điểm thấp hơn","Sổ câu sai: làm lại tất cả"])]
M_=dict(phase="Thuế – thi thử",topics=["all"],do=["Thi thử tổng hợp môn Thuế (150 phút)","Chấm theo barem, ghi sổ bẫy","Học lại phần sai trong đề","Sổ câu sai: làm lại tất cả"])
TH=[M_,F[1],M_,F[2],M_]
if "sessions" in old: json.dump(old,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"lich-cu.json"),"w",encoding="utf-8"),ensure_ascii=False)
else: old=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"lich-cu.json"),encoding="utf-8"))
def kt(t):
    u=t.lower()
    if t.startswith("Luật KT"): return ["luatkt"]
    if t.startswith("TT99"): return ["tt99"]
    if "BCTC" in t: return ["bctc"]
    if "chuẩn mực chung" in u or "vas" in u: return ["nguyentac"]
    return ["nghiepvu"]
K=[]
for s in old["sessions"][:40]:
    t=s["do"][2]
    K.append(dict(phase="Kế toán",topics=kt(t),do=[t,"Bài tập, định khoản cùng nội dung (mục 3)","1 bài tự luận kế toán hoặc làm lại bài điểm thấp","Trắc nghiệm 40 câu cùng chuyên đề, ghi sổ bẫy"]))
KF=[dict(phase="Kế toán – luyện đề",topics=["all"],do=["Thi thử tổng hợp môn Kế toán (150 phút)","Chấm theo barem, ghi sổ bẫy","Học lại chuyên đề yếu nhất","Sổ câu sai: làm lại tất cả"])]
de=[]; 
for i in range(7):
    for sid,n in (("thue","Thuế"),("ketoan","Kế toán")):
        de.append(dict(phase="Luyện đề",sid=sid,topics=["all"],do=[f"Thi thử tổng hợp môn {n} (150 phút)","Chấm theo barem, ghi sổ bẫy","Ôn lại lý thuyết các câu sai trong đề","Sổ câu sai: làm lại tất cả"]))
nr=[dict(phase="Nước rút",sid="thue" if i%2==0 else "ketoan",topics=["all"],do=["Ôn phần yếu môn Thuế theo sổ bẫy","Ôn phần yếu môn Kế toán theo sổ bẫy","3 bài tự luận dạng hay sai","Sổ câu sai: làm lại tất cả"]) for i in range(7)]
nr.append(dict(phase="Nước rút",sid="thue",topics=["all"],do=["Ôn nhẹ, đọc tóm tắt cả hai môn","Chuẩn bị giấy tờ dự thi, máy tính cầm tay","","Nghỉ ngơi, ngủ sớm"]))
new=dict(title="Lịch học ôn thi Đại lý thuế 2027",weekend=[0],holidays=old["holidays"],
 slots=["08:00–09:45 Lý thuyết","10:00–11:30 Bài tập","13:30–15:00 Tự luận, đề thi","15:00–16:00 Ôn trên app"],legalAsOf="23/12/2026",
 ranges=[dict(id="thue",name="Môn Thuế",sid="thue",**{"from":"2026-12-23","to":"2027-01-31"}),dict(id="ketoan",name="Môn Kế toán",sid="ketoan",**{"from":"2027-02-01","to":"2027-03-31"}),dict(id="tonghop",name="Luyện đề cả 2 môn",sid="",**{"from":"2027-04-01","to":"2027-05-14"})],
 tracks=dict(thue=dict(core=thue,filler=F,tail=TH),ketoan=dict(core=K,filler=KF,tail=KF*4),tonghop=dict(core=[],filler=de,tail=nr)))
json.dump(new,open(P,"w",encoding="utf-8"),ensure_ascii=False,indent=1); print(len(thue),len(K))
