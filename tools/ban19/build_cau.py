# Bản 20 (29/12/2026): trắc nghiệm (cau.txt) và bài tính (baitap.py) TNDN Buổi 7, 8 -> bo-sung-thue-9.json. Chỉ thêm câu vào CUỐI mỗi buổi để giữ mã.
import json, os, random, collections
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..",".."); OUT="data/dai-ly-thue/bo-sung-thue-9.json"; C=os.path.join(R,"data","catalog.json")
load=lambda p: json.load(open(p,encoding="utf-8"))
def dump(o,p):
    with open(p,"w",encoding="utf-8") as f: json.dump(o,f,ensure_ascii=False,indent=1)
exec(compile(open(os.path.join(H,"baitap.py"),encoding="utf-8").read(),"baitap.py","exec"))
c=load(C); s=c["exams"][0]["subjects"][0]
old={q["q"].rstrip(":?. ").lower() for fn in [s["file"]]+[x for x in s["extra"] if x!=OUT] for q in load(os.path.join(R,fn)).get("questions",[])}
ids={q["id"] for fn in [s["file"]]+[x for x in s["extra"] if x!=OUT] for k in ("questions","exercises") for q in load(os.path.join(R,fn)).get(k,[])}
rng=random.Random(19); cnt=collections.Counter(); Q=[]; pos=collections.Counter()
for l in open(os.path.join(H,"cau.txt"),encoding="utf-8"):
    l=l.rstrip("\n")
    if not l: continue
    if l.startswith("@@"): b,ls=l[2:].split("|"); continue
    if l.startswith("%"): ref=l[1:]; continue
    p=l.split("|"); assert len(p)==6,l
    q,a,*ws,ex=p; assert len({a,*ws})==4,l
    k=q.rstrip(":?. ").lower(); assert k not in old,("trùng",q); old.add(k)
    cnt[b]+=1; rng.shuffle(ws); op=ws[:]; op.insert(rng.randrange(4),a); pos[op.index(a)]+=1
    Q.append(dict(id=f"b19-tndn-{b}-{cnt[b]:02d}",topic="tndn",lesson=ls,q=q if q[-1] in "?." else q+":",options=op,answer=op.index(a),explain=ex,ref=ref))
assert not ids&{x["id"] for x in Q+XS} and len({x["id"] for x in XS})==len(XS)
dump(dict(questions=Q,exercises=XS),os.path.join(R,OUT))
if OUT not in s["extra"]: s["extra"].append(OUT)
c["updated"]=f"29/12/2026 (bản 20 – TNDN Buổi 7, 8: thêm {len(Q)} câu trắc nghiệm, {len(XS)} bài tính, 14 bài tự luận)"; dump(c,C)
print(len(Q),dict(cnt),"vị trí đáp án",dict(pos),"| bài tính",len(XS))
lg=sum(len(q["options"][q["answer"]])==max(map(len,q["options"])) and [len(o) for o in q["options"]].count(len(q["options"][q["answer"]]))==1 for q in Q); print("đáp án đúng dài nhất:",lg)
