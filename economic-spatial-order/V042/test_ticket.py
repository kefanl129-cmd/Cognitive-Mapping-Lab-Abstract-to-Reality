from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 for width in [390,1280]:
  p=b.new_page(viewport={'width':width,'height':900})
  p.route('https://test.local/',lambda r:r.fulfill(content_type='text/html',body=Path(__file__).with_name('index.html').read_text()))
  p.goto('https://test.local/')
  p.click('.hero button')
  f=p.frame_locator('iframe')
  for i in range(3):
   f.locator('#action').select_option(index=i+1)
   f.locator('#why').select_option(index=i+1)
   f.locator('#submit').click()
   f.locator('#next').click()
  assert '90.0%' in f.locator('#ratio').inner_text()
  assert f.locator('body').evaluate('b=>b.scrollWidth<=innerWidth')
  f.locator('#check').select_option(index=2)
  f.locator('#verify').click()
  assert f.locator('#pass').is_hidden()
  f.locator('#check').select_option(index=3)
  f.locator('#rule').fill('查独立证据')
  f.locator('#verify').click()
  f.locator('#transfer').click()
  assert f.locator('#cap').input_value()=='0.25'
  assert f.locator('#rule').input_value()=='查独立证据'
  p.click('nav button:last-child');p.reload()
  assert '查独立证据' in p.inner_text('#view')
  print(width,'PASS')
