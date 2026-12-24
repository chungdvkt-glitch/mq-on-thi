# Bản 17 (24/12/2026): CHỈ THÊM bài tự luận dạng đề thi các năm và bài bẫy (tv17-*), thêm trắc nghiệm bẫy (b17-*).
# Không sửa bài, câu, chức năng cũ. Chạy: python3 tools/ban17/build.py (chạy lại nhiều lần cho cùng kết quả).
import json, os, random, collections
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..",".."); FILE_TL=os.path.join(R,"data","dai-ly-thue","tu-luan-thue.json")
load=lambda p: json.load(open(p,encoding="utf-8"))
def dump(o,p):
    with open(p,"w",encoding="utf-8") as f: json.dump(o,f,ensure_ascii=False,indent=1)
ES=[]
def E(topic,title,minutes,prompt,asks,rub,sol,ref):
    n=1+sum(e["topic"]==topic for e in ES)
    ES.append(dict(id=f"tv17-{topic}-{n:02d}",topic=topic,title=title,minutes=minutes,unit="triệu đồng",prompt=prompt.strip(),
      asks=[f"{'abcdef'[i]}) {x}" for i,x in enumerate(asks)],rubric=[dict(a=a,t=t,pts=p,key=list(k)) for a,t,p,*k in rub],
      points=round(sum(r[2] for r in rub),2),solution=sol.strip(),ref=ref))
    assert {r[0] for r in rub}==set(range(len(asks))),title
def eq(a,b): assert abs(a-b)<.0006,(a,b)
for f in ("gtgt","tndn","tncn","hkd","ntnn","qlt","hoadon","khac"): exec(compile(open(os.path.join(H,f+".py"),encoding="utf-8").read(),f,"exec"))
o=load(FILE_TL); o["essays"]=[e for e in o["essays"] if not e["id"].startswith("tv17-")]+ES; dump(o,FILE_TL)
# trắc nghiệm: @@chủ đề, %căn cứ, câu|đúng|sai|sai|sai|giải thích. Chỉ thêm câu vào CUỐI mỗi chủ đề để giữ id.
me="data/dai-ly-thue/bo-sung-thue-7.json"; C=os.path.join(R,"data","catalog.json"); c=load(C); s=c["exams"][0]["subjects"][0]
old={q["q"].rstrip(":?. ").lower() for fn in [s["file"]]+[x for x in s["extra"] if x!=me] for q in load(os.path.join(R,fn)).get("questions",[])}
rng=random.Random(17); cnt=collections.Counter(); Q=[]; t=ref=None
for l in open(os.path.join(H,"cau.txt"),encoding="utf-8"):
    l=l.rstrip("\n")
    if not l: continue
    if l.startswith("@@"): t=l[2:]; continue
    if l.startswith("%"): ref=l[1:]; continue
    p=l.split("|"); assert len(p)==6,l
    q,a,*ws,ex=p; assert len({a,*ws})==4,l
    k=q.rstrip(":?. ").lower(); assert k not in old,("trùng",q); old.add(k)
    cnt[t]+=1; op=[a]+ws; rng.shuffle(op)
    Q.append(dict(id=f"b17-{t}-{cnt[t]}",topic=t,q=q if q[-1] in "?." else q+":",options=op,answer=op.index(a),explain=ex,ref=ref))
dump({"questions":Q},os.path.join(R,me))
if me not in s["extra"]: s["extra"].append(me)
c["updated"]="24/12/2026 (bản 17 – thêm 32 bài tự luận dạng đề thi các năm và bài bẫy, %d câu trắc nghiệm bẫy)"%len(Q); dump(c,C)
print("tự luận",len(ES),dict(collections.Counter(e["topic"] for e in o["essays"]))); print("trắc nghiệm",len(Q),dict(cnt))
