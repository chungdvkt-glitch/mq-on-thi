# Bản 21 (29/12/2026): TNDN Buổi 4, 5, 6 – tự luận tndn.py (tv21-*), trắc nghiệm cau.txt và bài tính baitap.py (b21-*) -> bo-sung-thue-10.json.
# Chỉ thêm bài, câu vào CUỐI mỗi phần để giữ mã. Chạy: python3 tools/ban21/build.py
import json, os, random, collections
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..",".."); TL=os.path.join(R,"data","dai-ly-thue","tu-luan-thue.json"); OUT="data/dai-ly-thue/bo-sung-thue-10.json"; CAT=os.path.join(R,"data","catalog.json")
load=lambda p: json.load(open(p,encoding="utf-8"))
def dump(o,p):
    with open(p,"w",encoding="utf-8") as g: json.dump(o,g,ensure_ascii=False,indent=1)
ES=[]
def E(title,minutes,prompt,asks,rub,sol,ref):
    ES.append(dict(id=f"tv21-tndn-{len(ES)+1:02d}",topic="tndn",title=title,minutes=minutes,unit="triệu đồng",prompt=prompt.strip(),
      asks=[f"{'abcdef'[i]}) {x}" for i,x in enumerate(asks)],rubric=[dict(a=a,t=t,pts=p,key=list(k)) for a,t,p,*k in rub],
      points=round(sum(r[2] for r in rub),2),solution=sol.strip(),ref=ref))
    assert {r[0] for r in rub}==set(range(len(asks))),title
def eq(a,b): assert abs(a-b)<.0006,(a,b)
for fn in ("tndn.py","baitap.py"): exec(compile(open(os.path.join(H,fn),encoding="utf-8").read(),fn,"exec"))
for x in XS: x["id"]=x["id"].replace("b19-","b21-")
o=load(TL); o["essays"]=[e for e in o["essays"] if not e["id"].startswith("tv21-")]+ES; dump(o,TL)
c=load(CAT); s=c["exams"][0]["subjects"][0]; packs=[s["file"]]+[x for x in s["extra"] if x!=OUT]
old={q["q"].rstrip(":?. ").lower() for fn in packs for q in load(os.path.join(R,fn)).get("questions",[])}
ids={q["id"] for fn in packs for k in ("questions","exercises") for q in load(os.path.join(R,fn)).get(k,[])}
rng=random.Random(21); cnt=collections.Counter(); Q=[]; pos=collections.Counter()
for l in open(os.path.join(H,"cau.txt"),encoding="utf-8"):
    l=l.rstrip("\n")
    if not l: continue
    if l.startswith("@@"): b,ls=l[2:].split("|"); continue
    if l.startswith("%"): ref=l[1:]; continue
    p=l.split("|"); assert len(p)==6,l
    q,a,*ws,ex=p; assert len({a,*ws})==4,l
    k=q.rstrip(":?. ").lower(); assert k not in old,("trùng",q); old.add(k)
    cnt[b]+=1; rng.shuffle(ws); op=ws[:]; op.insert(rng.randrange(4),a); pos[op.index(a)]+=1
    Q.append(dict(id=f"b21-tndn-{b}-{cnt[b]:02d}",topic="tndn",lesson=ls,q=q if q[-1] in "?." else q+":",options=op,answer=op.index(a),explain=ex,ref=ref))
assert not ids&{x["id"] for x in Q+XS} and len({x["id"] for x in XS})==len(XS)
dump(dict(questions=Q,exercises=XS),os.path.join(R,OUT))
if OUT not in s["extra"]: s["extra"].append(OUT)
c["updated"]=f"29/12/2026 (bản 21 – TNDN Buổi 4, 5, 6: thêm {len(Q)} câu trắc nghiệm, {len(XS)} bài tính, {len(ES)} bài tự luận)"; dump(c,CAT)
print(len(Q),dict(cnt),dict(pos),"| bài tính",len(XS),"| tự luận",len(ES))
