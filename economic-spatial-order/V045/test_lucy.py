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
  p.evaluate('go(41)')
  f=p.frame_locator('iframe')
  for i in range(3):
   f.locator('button').nth(i).click()
   assert '850' in f.locator('output').inner_text()
   f.locator('input').first.fill('0')
   assert '-150' in f.locator('output').inner_text()
   f.locator('button').first.click()
   f.locator('button').nth(i).click()
   f.locator('button').nth(1).click()
  p.evaluate('go(38)')
  f.locator('#play').click()
  for i in range(2):
   f.locator('.tile').first.click()
   p.frames[-1].evaluate('board.fill(0);board[0]=round*40;players.slice(1).forEach(p=>p.move=3)')
   f.locator('#lock').click()
   f.locator('#goal').select_option(index=1)
   f.locator('#check').check()
   f.locator('#approve').click()
   if not i:f.locator('#next').click()
  assert p.frames[-1].evaluate('!eligible({human:true,share:.01,previous:.2}) && !eligible({human:true,share:.4,previous:.5})')
  f.locator('.restart').click()
  f.locator('select').select_option(index=1)
  f.get_by_text('确认归零').click()
  p.reload()
  f.locator('.restart').wait_for()
  assert p.frames[-1].evaluate('players[0].used && players[0].total===0 && round===2')
  assert not errors,errors
  print(width,'PASS')
