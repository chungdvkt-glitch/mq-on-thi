# Bản 14 (23/12/2026): bổ sung lớn trắc nghiệm môn Thuế. Chạy: python3 tools/ban14/build.py
# Câu mới: thêm vào CUỐI cau1.txt, cau2.txt, tinh.py để giữ nguyên id câu đã có.
import json, os, random, sys, collections
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H); sys.dont_write_bytecode=True
D=os.path.join(H,"..","..","data","dai-ly-thue")
from tinh import OUT
rows=[]; t=ref=None
for n in ("cau1.txt","cau2.txt"):
    for l in open(os.path.join(H,n),encoding="utf-8"):
        l=l.rstrip("\n")
        if not l: continue
        if l.startswith("@@"): t=l[2:]
        elif l.startswith("%"): ref=l[1:]
        else:
            p=l.split("|"); assert len(p)==6,l
            rows.append(("a",t,p[0],p[1],p[2:5],p[5],ref))
rows+=[("b",)+x for x in OUT]
c=json.load(open(os.path.join(D,"..","catalog.json"),encoding="utf-8")); s=c["exams"][0]["subjects"][0]; me="data/dai-ly-thue/bo-sung-thue-6.json"
old=set()
for fn in [s["file"]]+[x for x in s["extra"] if x!=me]:
    for q in json.load(open(os.path.join(H,"..","..",fn),encoding="utf-8")).get("questions",[]): old.add(q["q"].rstrip(":?. ").lower())
rng=random.Random(14); cnt=collections.Counter(); Q=[]
for k,t,q,a,ws,ex,ref in rows:
    cnt[k+t]+=1; assert len({a,*ws})==4 and len(ws)==3,(q,a,ws)
    key=q.rstrip(":?. ").lower(); assert key not in old,("trùng",q); old.add(key)
    o=[a]+list(ws); rng.shuffle(o)
    Q.append(dict(id=f"b14{k}-{t}-{cnt[k+t]}",topic=t,q=q if q.endswith("?") else q+":",options=o,answer=o.index(a),explain=ex,ref=ref))
json.dump({"questions":Q},open(os.path.join(H,"..","..",me),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
if me not in s["extra"]: s["extra"].append(me)
json.dump(c,open(os.path.join(D,"..","catalog.json"),"w",encoding="utf-8"),ensure_ascii=False,indent=1)
tot=collections.Counter()
for fn in [s["file"]]+s["extra"]:
    for q in json.load(open(os.path.join(H,"..","..",fn),encoding="utf-8")).get("questions",[]): tot[q["topic"]]+=1
print("thêm",len(Q),"| tổng",sum(tot.values()),dict(tot))
