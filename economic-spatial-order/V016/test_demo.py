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
 b.close()
