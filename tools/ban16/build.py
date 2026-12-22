# Bản 16: thêm bài tự luận cho GTGT, TNCN, HKD, nhà thầu, QLT, hóa đơn, thuế khác.
# Chạy: python3 tools/ban16/build.py (chạy lại nhiều lần cho cùng kết quả). Đề nằm trong các file cùng thư mục.
import json, os
H=os.path.dirname(os.path.abspath(__file__)); FILE_TL=os.path.join(H,"..","..","data","dai-ly-thue","tu-luan-thue.json")
ES=[]
def E(topic,title,minutes,prompt,asks,rub,sol,ref):
    n=1+sum(e["topic"]==topic for e in ES)
    ES.append(dict(id=f"tv16-{topic}-{n:02d}",topic=topic,title=title,minutes=minutes,unit="triệu đồng",prompt=prompt.strip(),
      asks=[f"{'abcdef'[i]}) {x}" for i,x in enumerate(asks)],rubric=[dict(a=a,t=t,pts=p,key=list(k)) for a,t,p,*k in rub],
      points=round(sum(r[2] for r in rub),2),solution=sol.strip(),ref=ref))
    assert {r[0] for r in rub}==set(range(len(asks))),title
def eq(a,b): assert abs(a-b)<.0006,(a,b)
for f in ("gtgt","tncn","hkd","ntnn","qlt","hoadon","khac"):
    p=os.path.join(H,f+".py")
    if os.path.exists(p): exec(compile(open(p,encoding="utf-8").read(),p,"exec"))
o=json.load(open(FILE_TL,encoding="utf-8")); o["essays"]=[e for e in o["essays"] if not e["id"].startswith("tv16-")]+ES
json.dump(o,open(FILE_TL,"w",encoding="utf-8"),ensure_ascii=False,indent=1)
import collections; print(len(ES),dict(collections.Counter(e["topic"] for e in o["essays"])))
