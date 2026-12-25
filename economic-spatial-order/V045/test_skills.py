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
  for r in range(6):
   cards=f.locator('.skill')
   if r==0:cards.nth(2).click()
   elif r<5:cards.nth(1).click()
   else:assert cards.nth(1).is_disabled()
   if r:assert cards.nth(2).is_disabled()
   f.locator('.tile').first.click()
   f.locator('#lock').click()
   f.locator('#goal').select_option(index=1)
   f.locator('#check').check()
   f.locator('#approve').click()
   a=p.frames[-1].evaluate('players[0]')
   assert a['hp']==100-min(4,r)*20
   assert '回访 +'+str([0,2,1,0,0,0][r]) in a['report']
   if 1<=r<=4:assert '利润 +0 /' in a['event']
   if r==1:
    p.reload()
    f.locator('#next').wait_for()
    assert p.frames[-1].evaluate('players[0].hp===80')
   f.locator('#next').click()
  assert not errors,errors
  print(width,'PASS')
