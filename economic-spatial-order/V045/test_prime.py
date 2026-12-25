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
  for i in (38,21,22,32,33):
   p.evaluate(f'go({i})')
   p.wait_for_selector('#start')
   assert not p.locator('iframe').count()
  p.reload()
  p.wait_for_selector('#start')
  p.evaluate("db.ticket={rule:'test',log:Array(3).fill({scene:'s',action:'a',reason:'r'})};save()")
  p.evaluate('go(38)')
  f=p.frame_locator('iframe')
  f.locator('#play').click()
  f.locator('.skill').nth(4).click()
  assert '餐馆' in f.locator('body').inner_text()
  f.locator('#lang').select_option(index=1)
  f.get_by_text('Apple',exact=True).click()
  assert 'Apple → 🍎' in f.locator('body').inner_text()
  assert f.locator('body').evaluate('b=>b.scrollWidth<=innerWidth')
  f.locator('#lang').select_option(index=0)
  assert '苹果 → 🍎' in f.locator('body').inner_text()
  f.locator('.tile').nth(3).click()
  p.frames[-1].evaluate('players.slice(1).forEach(p=>{p.move=3;p.card=0})')
  f.locator('#lock').click()
  f.locator('#goal').select_option(index=1)
  f.locator('#check').check()
  f.locator('#approve').click()
  assert p.frames[-1].evaluate('players.map(p=>p.priming)')==[.4,.15,.15,.15]
  assert not errors,errors
  print(width,'PASS')
