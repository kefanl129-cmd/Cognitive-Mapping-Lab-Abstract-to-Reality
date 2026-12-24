from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 errors=[]
 p.on('pageerror',lambda e:errors.append(e))
 p.set_content(Path(__file__).with_name('index.html').read_text())
 p.click('#final')
 print(p.inner_text('#compare'))
 assert p.evaluate('document.documentElement.scrollWidth<=390')
 assert p.evaluate('''()=>{
 for(let s=1;s<=100;s++){
 seed=s
 for(let k=0;k<3;k++){
 let rows=run(k)
 for(let i=1;i<=20;i++){
 let a=rows[i-1],b=rows[i]
 if(b.out!==a.out+b.count||b.out>24||b.count<0||Math.abs(b.allocation-(a.out<24?1:0))>1e-8)return false
 if(i<5&&JSON.stringify(b)!==JSON.stringify(run(0)[i]))return false
 }
 }
 }
 return true
 }''')
 p.click('#idol');p.select_option('#rule',index=2)
 p.click('#reset')
 assert p.evaluate('v("week")===0') and not errors
 b.close()
