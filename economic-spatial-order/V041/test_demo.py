from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':900})
  errors=[]
  p.on('pageerror',lambda e:errors.append(str(e)))
  p.route('https://test.local/',lambda r:r.fulfill(content_type='text/html',body=Path(__file__).with_name('index.html').read_text()))
  p.goto('https://test.local/')
  p.set_default_timeout(4000)
  for i in (21,22,32,33):
   p.evaluate(f'go({i})')
   p.wait_for_selector('#start')
   assert not p.locator('iframe').count()
  p.reload()
  p.wait_for_selector('#start')
  p.evaluate("db.ticket={rule:'test',log:Array(3).fill({scene:'s',action:'a',reason:'r'})};save()")
  p.screenshot(path='/tmp/matcha'+str(width)+'.png')
  for i in range(19,34):
   p.evaluate('go('+str(i)+')')
   p.wait_for_function("i=>location.hash==='#'+i && document.querySelector('iframe')?.contentDocument?.body?.innerText.length>30 && document.querySelector('iframe').title===entry(i)[1]",arg=i)
   assert p.frames[-1].evaluate('document.body.innerText.length>30 && document.documentElement.scrollWidth<=innerWidth'),i
  p.click('.chat');p.fill('#ask','我总是跟风');p.click('#talk button');p.click('#msgs button')
  p.fill('#note','独立核验');p.click('#board section .cta')
  f=p.frame_locator('iframe')
  f.locator('#life').select_option(index=0)
  assert f.locator('#rule').input_value()=='独立核验'
  f.locator('#lock').click();f.locator('#want').select_option('1');f.locator('#reason').select_option(index=1)
  f.locator('#commit').click();f.locator('#reveal').click();f.locator('#next').click()
  p.wait_for_selector('#opts')
  p.evaluate('go(22)')
  p.reload()
  p.click('#opts button:first-child')
  assert not p.locator('#resume').count()
  p.click('#opts button:nth-child(2)')
  p.click('#resume')
  p.wait_for_selector('iframe')
  p.evaluate('go(33)')
  assert '第 2' in f.locator('#stage').inner_text()
  p.click('nav button:last-child');p.reload()
  assert '超限拦截 1 次' in p.inner_text('#view')
  assert not errors,errors
  print(width,'PASS')
  p.close()
 b.close()
