from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page()
 p.on('pageerror',lambda e:print(e))
 p.goto('http://127.0.0.1:8022/')
 assert p.evaluate('''()=>{let vs=[];for(let i=0;i<=100;i++){
 $('mix').value=i;let {V,x}=config();vs.push(V)
 if(Math.abs(cov(x,x)-V)>1e-10||Math.abs(avg(x.map(t=>t*t))-avg(x)**2-V)>1e-10)return false
 }optimize();return config().V===Math.min(...vs)}''')
 p.uncheck('#a');assert p.evaluate('config().v===1')
 p.uncheck('#b');assert p.is_disabled('#go')
 p.click('#restart');p.click('#go');assert p.evaluate('n===1')
 p.click('#restart');p.select_option('#lev','3');assert p.is_disabled('#go')
 assert p.evaluate('''()=>{let f=Array(31).fill('');f[1]='测试';f[2]='600519';f[3]='10';f[4]='11';f[30]='20250101090000'
 const read=()=>parseQuote('v_sh600519="'+f.join('~')+'";','sh600519')
 if(!read().includes('过期'))return false
 for(let i of [2,3,4,30]){let keep=f[i];f[i]='';try{read();return false}catch{}f[i]=keep}
 return true}''')
 p.set_viewport_size(dict(width=375,height=800))
 assert p.evaluate('document.documentElement.scrollWidth<=375')
 p.click('#market')
 p.on('requestfailed',lambda r:print(r.failure))
 p.click('#fetchQ');p.wait_for_function('!document.getElementById("fetchQ").disabled')
 print(p.inner_text('#quotes'))
 assert '600519' in p.inner_text('#quotes')
 p.fill('#ticker','sz000001');p.click('#fetchQ');p.wait_for_function('!document.getElementById("fetchQ").disabled')
 print(p.inner_text('#quotes'));assert 'sz000001' in p.inner_text('#quotes')
 b.close()
