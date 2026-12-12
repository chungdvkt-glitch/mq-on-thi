# Tiện ích thêm câu hỏi theo đợt với id cố định (không phụ thuộc thứ tự), dùng trong gen_dai_ly_thue.py
def add_batch(pack, prefix, items):
    """items: list of tuple (topic, question, [A,B,C,D], 'B', explain, ref[, review])"""
    for i, it in enumerate(items, 1):
        t, q, opts, ans, ex, ref = it[:6]
        review = len(it) > 6 and it[6]
        d = {"id": f"{prefix}-{i}", "topic": t, "q": q, "options": opts, "answer": "ABCD".index(ans), "explain": ex, "ref": ref}
        if review: d["review"] = True
        pack["questions"].append(d)
    return len(items)
