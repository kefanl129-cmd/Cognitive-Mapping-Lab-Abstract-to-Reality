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
  p.screenshot(path='/tmp/matcha'+str(width)+'.png')
  for i in range(19,34):
   p.evaluate('go('+str(i)+')')
   p.wait_for_timeout(130)
   assert p.frames[-1].evaluate('document.body.innerText.length>30 && document.documentElement.scrollWidth<=innerWidth'),i
  p.click('.chat');p.fill('#ask','我总是跟风');p.click('#talk button');p.click('#msgs button')
  p.fill('#note','独立核验');p.click('#board section .cta')
  f=p.frame_locator('iframe')
  f.locator('#life').select_option(index=0)
  assert f.locator('#rule').input_value()=='独立核验'
  f.locator('#lock').click();f.locator('#want').select_option('1');f.locator('#reason').select_option(index=1)
  f.locator('#commit').click();f.locator('#reveal').click();f.locator('#next').click()
  p.click('nav button:last-child');p.reload()
  assert '超限拦截 1 次' in p.inner_text('#view')
  assert not errors,errors
  print(width,'PASS')
  p.close()
 b.close()
