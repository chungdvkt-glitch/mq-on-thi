# Loại khỏi ngân hàng các câu trắc nghiệm, bài tập anh Chung đã thuộc (danh sách tools/da_thuoc.json).
# Tiêu chí (việc hàng tháng): câu n ≥ 3, ok = n, không nằm trong state.wrong; bài tập n ≥ 3, ok = n
# (bản sao lưu cũ không có n: best = 1 và last = 1). Mỗi mục bị loại đã có câu/bài thay thế cùng chủ đề (mã hậu tố -mYYMM).
# Dùng:  python3 tools/ap_dung_da_thuoc.py      (chạy lại nhiều lần vẫn cho cùng kết quả)
# gen_dai_ly_thue.py cũng gọi loc(pack, mon) trước khi ghi phap-luat-thue.json, ke-toan.json.
import json, os

_H = os.path.dirname(os.path.abspath(__file__))
_R = os.path.join(_H, "..")
DS = os.path.join(_H, "da_thuoc.json")

def _ds():
    return json.load(open(DS, encoding="utf-8")) if os.path.exists(DS) else {}

def loc(pack, mon, ds=None):
    """Bỏ khỏi pack (dict) các questions/exercises có id trong danh sách của môn. Trả về số mục đã bỏ."""
    ds = _ds() if ds is None else ds
    m = ds.get(mon, {})
    n = 0
    for k in ("questions", "exercises"):
        bo = {x["id"] for x in m.get(k, [])}
        if k in pack and bo:
            truoc = len(pack[k]); pack[k] = [x for x in pack[k] if x["id"] not in bo]; n += truoc - len(pack[k])
    return n

def ap_dung():
    ds = _ds(); cat = json.load(open(os.path.join(_R, "data", "catalog.json"), encoding="utf-8")); tong = 0
    for ex in cat["exams"]:
        for s in ex["subjects"]:
            mon = f'{ex["id"]}/{s["id"]}'
            for f in [s["file"]] + s.get("extra", []):
                p = os.path.join(_R, f); d = json.load(open(p, encoding="utf-8")); n = loc(d, mon, ds)
                if n:
                    mot_dong = "\n" not in open(p, encoding="utf-8").read().strip()
                    with open(p, "w", encoding="utf-8") as g: json.dump(d, g, ensure_ascii=False, **({} if mot_dong else {"indent": 1}))
                    tong += n; print(f"{f}: bỏ {n} mục đã thuộc")
    return tong

if __name__ == "__main__":
    print("Tổng đã bỏ:", ap_dung())
