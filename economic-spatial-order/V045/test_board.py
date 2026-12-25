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
  for n in range(1,5):
   for seat in range(n):f.locator('select').nth(seat).select_option(index=1)
   f.locator('#play').click(force=True)
   for r in range(6):
    for j in range(n):
     if n>1:
      assert not f.locator('.tile').count()
      f.locator('#take').click(force=True)
     f.locator("#persona").select_option(index=(j+r+1)%4)
     if r%2:
      f.locator('#handle').select_option(index=1)
     if r==2:assert f.locator('.tile').nth(1).is_disabled()
     assert f.locator('body').evaluate('b=>b.scrollWidth<=innerWidth')
     f.locator('.tile').nth(1 if r<2 else 2).click(force=True)
     f.locator('#lock').click(force=True)
     f.locator('#goal').select_option(index=1)
     f.locator('#check').check()
     f.locator('#approve').click()
    assert p.frames[-1].evaluate("Math.abs(players.reduce((a,p)=>a+p.attention,0)-1)<1e-10 && players[0].close===(round%2===0) && effect(-1,0,false).salience===effect(1,0,false).salience && effect(-1,0,false).visit<0 && effect(1,0,false).visit>0 && effect(-1,1,true).salience===0")
    assert p.frames[-1].evaluate("malls.every((m,i)=>Math.abs(players.filter(p=>p.id%2===i).reduce((a,p)=>a+p.share,0)-m.share)<1e-10) && players[0].role===(round%4)")
    assert p.frames[-1].evaluate('Math.abs(players.reduce((a,p)=>a+p.share,0)-1)<1e-12')
    f.locator('#next').click(force=True)
   assert p.evaluate('db.notes.length')==n
  assert not errors,errors
  print(width,'PASS')
