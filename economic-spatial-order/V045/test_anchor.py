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
  for r in range(3):
   card=f.locator('.skill').nth(3)
   if r==0:card.click()
   else:assert card.is_disabled()
   f.locator('.tile').first.click()
   f.locator('#lock').click()
   f.locator('#goal').select_option(index=1)
   f.locator('#check').check()
   f.locator('#approve').click()
   a=p.frames[-1].evaluate('players[0]')
   assert a['anchor']['left']==2-r
   if r==0:
    assert a['visibility']==1 and a['anchor']['value']==a['attention']
    p.reload()
    f.locator('#next').wait_for()
   else:assert abs(a['visibility']-(.75+.5*(prev['share']+prev['attention'])))<1e-10
   prev=a
   f.locator('#next').click()
  assert p.frames[-1].evaluate('''[.1,.5].every(v=>Math.sign(adjust({anchor:{value:v,left:2},visibility:1,attention:.25,report:""}))===Math.sign(v-.25))''')
  assert not errors,errors
  print(width,'PASS')
