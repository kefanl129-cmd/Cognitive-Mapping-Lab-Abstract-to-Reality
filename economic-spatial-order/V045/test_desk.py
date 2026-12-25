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
  for j in range(2):
   f.locator('.tile').first.click()
   f.locator('#lock').click()
   assert f.locator('#approve').is_disabled()
   f.locator('#auto').click()
   assert '拦截' in f.locator('#status').inner_text()
   f.locator('#goal').select_option(index=1)
   f.locator('#check').check()
   f.locator('#goal').select_option(index=2)
   assert f.locator('#approve').is_disabled()
   f.locator('#check').check()
   f.locator('#approve').evaluate('b=>b.click()')
   assert p.frames[-1].evaluate('players[0].move===-1')
   if j==0:f.locator('#veto').click()
  f.locator('#approve').click()
  assert '封驳 1 次' in p.frames[-1].evaluate('players[0].review')
  assert not errors,errors
  print(width,'PASS')
