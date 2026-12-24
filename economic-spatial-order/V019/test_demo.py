from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page()
 p.set_content(Path('index.html').read_text())
 print(p.inner_text('#score'),p.inner_text('#rows'),p.inner_text('#plans'))
 assert p.locator('#rows tr').count()==3
 p.eval_on_selector('#effect','e=>{e.value=0;refresh()}')
 assert p.inner_text('#plans').count('0.00%')==4
 print(p.inner_text('#metrics'),p.inner_text('#future'),p.inner_text('#gate'))
 assert p.evaluate('''()=>D.every((_,i)=>control(D,.1,2).hist[i].p===control(D.map((v,j)=>j>i-3?v*2:v),.1,2).hist[i].p)''')
 p.select_option('#tol',label='5')
 p.select_option('#quota',label='1')
 print(p.inner_text('#gate'),p.inner_text('#decision'))
 assert '暂停' in p.inner_text('#decision')
 p.select_option('#tol',label='15')
 p.select_option('#quota',label='3')
 assert '不追加' in p.inner_text('#decision')
 print(p.inner_text('#risk'),p.inner_text('#evidence'))
 assert p.evaluate('''()=>{let a=audit17(D);return a.win+a.loss<=16&&a.model.hits===5&&a.base.hits===3&&a.recent===4&&!a.auto&&audit17(D.slice(0,7)).E===1}''')
 p.eval_on_selector('#day','e=>{e.value=7;report()}')
 assert '未满' in p.inner_text('#reason')
 p.eval_on_selector('#day','e=>{e.value=22;report()}')
 print(p.inner_text('#ranking'),p.inner_text('#cover'),p.inner_text('#drift'))
 assert p.evaluate('''()=>{let a=shadow(D);return a.count===10&&a.trace.every((r,i)=>{
 const b=shadow(D.map((v,j)=>j>i-3?v*2:v)).trace[i]
 return r.forecast===b.forecast&&r.radius===b.radius&&Math.abs(sum(r.weights)-1)<1e-12
 })}''')
 import csv
 with open("audit.csv","w",encoding="utf-8-sig") as f:
  w=csv.writer(f); w.writerow("12月日期,可见截止日,实测,同日,混动,卡尔曼,同日权重,混动权重,卡尔曼权重,组合,区间半径,偏差,EWMA,上行,下行,预警".split(","))
  for r in p.evaluate("shadow(D).trace"):
   w.writerow([r["t"],r["cut"] if r["cut"]>=7 else "10月",r["y"],*r["experts"],*r["weights"],*[r[k] for k in "forecast radius e ew up down alert".split()]])
 print(p.inner_text('#score'),p.inner_text('#snapshot'))
 assert p.evaluate('''()=>pathsFor(13,29).every(a=>a.every((x,i)=>x>=0&&x<=1&&a.cap[i]>=.7&&a.cap[i]<=1.3))''')
 p.select_option('#coupling',label='关闭耦合')
 assert '100.00' in p.inner_text('#snapshot')
 assert p.locator('#play19').count()
 b.close()
