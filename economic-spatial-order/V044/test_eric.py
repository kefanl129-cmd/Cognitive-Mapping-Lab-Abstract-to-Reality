from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':900})
  p.route('https://test.local/',lambda r:r.fulfill(content_type='text/html',body=Path(__file__).with_name('index.html').read_text()))
  p.goto('https://test.local/')
  p.set_default_timeout(4000)
  p.evaluate('go(37)')
  f=p.frame_locator('iframe')
  for j in range(3):
   assert '100,000' not in f.locator('body').inner_text()
   for i in [j,j,j,j,j,j%2]:
    f.locator('button').nth(i).click()
    assert f.locator('body').evaluate('b=>b.scrollWidth<=innerWidth')
   assert '26532.98' in f.locator('output').inner_text()
   f.locator('#r').fill('-5')
   assert '3584.86' in f.locator('output').inner_text()
   f.locator('button').nth(1).click()
  assert p.evaluate('db.notes.length')==3
  p.evaluate('go(33)')
  p.wait_for_selector('#start')
  print(width,'PASS')
