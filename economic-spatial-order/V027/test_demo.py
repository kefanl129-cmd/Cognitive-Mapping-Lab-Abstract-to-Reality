from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 errors=[]
 p.on('pageerror',lambda e:errors.append(e))
 p.set_content(Path(__file__).with_name('index.html').read_text())
 for j,s in enumerate(['7.50','36.0','60.0']):
  p.click('#define');p.click('#reveal')
  assert s in p.inner_text('#check')
  assert p.evaluate('document.documentElement.scrollWidth<=390')
  p.evaluate("()=>{$('q').value=100;score()}")
  assert '0.000 bit' in p.inner_text('#metric')
  assert ('更接近' in p.inner_text('#why'))==(j==1)
  p.click('#advance')
 p.evaluate("()=>{$('initial').value=0;$('restart').click()}")
 assert p.is_disabled('#iterate')
 assert p.evaluate("()=>{$('initial').value=.01;$('restart').click();for(let i=0;i<20;i++)$('iterate').click();return Math.abs(x*x-2)<1e-9}")
 assert not errors,errors
 b.close()
 print('PASS')
