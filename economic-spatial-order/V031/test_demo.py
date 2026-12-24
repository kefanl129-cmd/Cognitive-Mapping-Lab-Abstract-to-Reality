from pathlib import Path
from playwright.sync_api import sync_playwright
import csv
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 p.set_content(Path(__file__).with_name('index.html').read_text())
 print(p.inner_text('article:nth-of-type(2)'))
 assert p.evaluate('samples')==[[int(d[-2:]),int(a),int(b)] for d,a,b in list(csv.reader(Path(__file__).with_name('paired.csv').open()))[1:]]
 assert p.evaluate('''()=>{
 for(let [,m,n] of samples)for(let a=0;a<=10;a++)for(let b=0;b<=10;b++)for(let u of [true,false])for(let v of [true,false]){
 let rows=simulate(a,b,m/(m+n),u,v)
 for(let r of rows)if(r.visitA+r.visitB+r.dropA+r.dropB!==10000||r.visitA>r.ca||r.visitB>r.cb||Math.min(...Object.values(r))<0)return false
 if(!u&&!v&&rows[1].A!==Math.round(10000*m/(m+n)))return false
 }return true}''')
 p.click('#even')
 assert p.evaluate('total(simulate(5,5,.4,true,true))===8000 && document.documentElement.scrollWidth<=390')
 b.close()
