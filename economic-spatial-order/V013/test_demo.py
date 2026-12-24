from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium')
 t=b.new_page();t.on('pageerror',lambda e:print(e));t.set_content(Path('index.html').read_text())
 for i in range(3):
  t.locator('#tabs button').nth(i).click()
  print(t.inner_text("#summary"))
  print(t.inner_text('#nums'),t.inner_text('#verdict'),t.inner_text('#note'),t.evaluate('paths.slice(-7).map(r=>Math.round(r.p))'))
  assert t.evaluate('paths.length')==[63,7,7][i]
  assert t.evaluate('paths.filter(d=>d.y).length')==[14,7,0][i]
 t.click('#play');t.wait_for_timeout(1050);t.click('#play');assert t.input_value('#time')=='1'
 t.click('#end');t.click('#reroll');t.select_option('#a','J');t.click('#reset')
 with t.expect_download() as d:t.click('#export')
 assert len(d.value.path().read_text().splitlines())==8
 for w in [375,1280]:
  t.set_viewport_size({'width':w,'height':900});assert t.evaluate('document.documentElement.scrollWidth<=innerWidth')
 assert t.evaluate('''()=>{
 for(let h of [0,.01,.1,.4])for(let i=-10000;i<=10000;i++){
 let e=i/1000,f=fold(e,h)
 if(Math.abs(f)>h+1e-14||Math.abs(fold(f,h)-f)>1e-14||fold(-e,h)!==-f)return false
 }
 let data=[100,100,100,100].map((y,t)=>({t,y,p:t?100:115}))
 feedback(data,.1)
 return data.slice(0,3).every(d=>d.shift===0)&&Math.abs(data[3].adjusted-95)<1e-10
 }''')
 t.locator('#tabs button').first.click()
 t.click('#jump')
 assert t.evaluate("over(paths[+$('time').value])")
 assert t.evaluate("""()=>{
 const valid=q=>[q.w,q.eng].every(a=>a.every(x=>x>=0)&&Math.abs(sum(a)-1)<1e-10)&&q.D>=0&&q.D<=1
 if(!paths.every(d=>valid(d.A)&&valid(d.B)&&d.first>0&&d.first<1))return false
 if(!paths.at(-2).A.guard||paths.at(-2).risk.k!==4)return false
 const runTest=()=>simulate(0,889,'S','C',1).at(-1).p
 let base=runTest()
 if(base!==runTest())return false
 $('damp').value=.8
 if(base===runTest())return false
 $('damp').value=.42
 $('memory').value=.1
 return base!==runTest()
 }""")
 t.click('#reset');t.click('#rebound');t.wait_for_function('document.getElementById("phase").textContent.includes("二次反弹")',timeout=9000)
 assert '转防守' in t.inner_text('#mix')
 t.click('#demo')
 assert t.evaluate('paths.at(-1).A.D>paths.at(-1).B.D')
 t.click('#contrast')
 print(t.inner_text('#report'))
 assert t.locator('#report tr').count()==5
 t.click('#reset')
 assert not t.inner_text('#report')
 t.locator('#tabs button').nth(1).click()
 t.click('#contrast')
 print(t.inner_text('#report'))
