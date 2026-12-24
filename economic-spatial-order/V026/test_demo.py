from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 errors=[]
 p.on('pageerror',lambda e:errors.append(e))
 p.set_content(Path(__file__).with_name('index.html').read_text())
 p.click('#end')
 print(p.inner_text('#compare'),p.inner_text('#effect'))
 print(p.evaluate('sets[3].map(x=>x.n)'))
 assert p.evaluate('document.documentElement.scrollWidth<=390')
 assert p.evaluate('''()=>{
 for(let j=0;j<=60;j+=10)for(let o=0;o<=35;o+=5)for(let f=0;f<=10;f++)for(let s of [0,20,300,600]){
 let rows=run(j,o,f/10,s)
 for(let r of rows)if(r.error>1e-7||r.idle<0||r.n+r.work+r.idle!==100||((r.t<6||r.t>15)&&(r.work||r.exp)))return false
 }
 return true
 }''')
 p.click('#reset')
 assert p.evaluate('v("month")===5') and not errors
 b.close()
