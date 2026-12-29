# Bản 19 (29/12/2026): CHỈ THÊM bài tự luận TNDN theo Buổi 7 (thuế đã nộp ở nước ngoài) và Buổi 8 (ưu đãi, miễn, giảm) trong NotebookLM (tv19-tndn-*).
# Không sửa bài cũ. Chạy: python3 tools/ban19/build.py (chạy lại nhiều lần cho cùng kết quả). Thêm bài mới vào CUỐI tndn.py để giữ mã.
import json, os
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..",".."); F=os.path.join(R,"data","dai-ly-thue","tu-luan-thue.json"); C=os.path.join(R,"data","catalog.json")
load=lambda p: json.load(open(p,encoding="utf-8"))
def dump(o,p):
    with open(p,"w",encoding="utf-8") as f: json.dump(o,f,ensure_ascii=False,indent=1)
ES=[]
def E(title,minutes,prompt,asks,rub,sol,ref):
    ES.append(dict(id=f"tv19-tndn-{len(ES)+1:02d}",topic="tndn",title=title,minutes=minutes,unit="triệu đồng",prompt=prompt.strip(),
      asks=[f"{'abcdef'[i]}) {x}" for i,x in enumerate(asks)],rubric=[dict(a=a,t=t,pts=p,key=list(k)) for a,t,p,*k in rub],
      points=round(sum(r[2] for r in rub),2),solution=sol.strip(),ref=ref))
    assert {r[0] for r in rub}==set(range(len(asks))),title
def eq(a,b): assert abs(a-b)<.0006,(a,b)
exec(compile(open(os.path.join(H,"tndn.py"),encoding="utf-8").read(),"tndn.py","exec"))
o=load(F); o["essays"]=[e for e in o["essays"] if not e["id"].startswith("tv19-")]+ES
assert len({e["id"] for e in o["essays"]})==len(o["essays"]); dump(o,F)
c=load(C); c["updated"]=f"29/12/2026 (bản 19 – thêm {len(ES)} bài tự luận TNDN: ưu đãi, miễn, giảm thuế và thuế đã nộp ở nước ngoài)"; dump(c,C)
print("thêm",len(ES),"| tự luận tndn:",sum(e["topic"]=="tndn" for e in o["essays"]),"| tổng:",len(o["essays"]))
