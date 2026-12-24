from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 p.set_content(Path(__file__).with_name('index.html').read_text())
 p.click('#end')
 print(p.inner_text('#compare'))
 assert p.evaluate('document.documentElement.scrollWidth<=390')
 assert p.evaluate('''()=>{
 for(let s=0;s<100;s++)for(let k=0;k<3;k++)for(let f of [true,false]){
 seed=s
 let a=run(k,f,s,35,28)
 if(a.some(r=>r.a<(k===2?6:0)||r.b<0||r.cash!==36-r.paid+r.back)||a[28].pending||a[28].verified)return false
 }
 return run(0,true,100,0,28)[28].cash===0&&run(1,true,100,0,28)[28].cash===27
 }''')
 p.click('#reset');p.click('#step')
 assert p.evaluate('t===1')
 b.close()
