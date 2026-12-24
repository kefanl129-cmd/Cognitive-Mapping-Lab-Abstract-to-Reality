from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for i in range(3):
  p=b.new_page(viewport={'width':390,'height':844})
  p.set_content(Path(__file__).with_name('index.html').read_text())
  p.locator('#answers button').nth(i).click()
  p.fill('#sum','3');p.click('#uncover')
  assert p.inner_text('#equation')=='1 + 1 = 2'
  p.select_option('#op',index=1)
  assert '3' in p.inner_text('#equation')
  p.select_option('#fn',index=1)
  assert '0.1' in p.inner_text('#slope')
  p.select_option('#transfer',index=i+1)
  assert p.inner_text('#feedback')
  assert p.evaluate('document.documentElement.scrollWidth<=390')
 b.close()
 print('PASS')
