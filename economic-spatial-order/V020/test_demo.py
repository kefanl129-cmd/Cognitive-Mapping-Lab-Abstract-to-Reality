from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page()
 p.on('pageerror',lambda e:print(e))
 p.set_default_timeout(4000)
 p.set_content(Path('index.html').read_text())
 def ask(q):
  p.fill('#query',q)
  p.press('#query','Enter')
  return p.locator('section').last.inner_text()
 for width in [1280,375]:
  p.set_viewport_size(dict(width=width,height=740))
  p.click('#reset')
  assert '7.41%' in ask('回测')
  assert '40.63%' in ask('12月11日')
  assert 'P5' in ask('对手前置，我保守')
  assert '对手前置' in ask('换成进取')
  assert 'P25' in ask('为什么')
  assert '确认' in ask('模拟合规退出')
  assert '储备' in ask('确认虚拟A退出')
  assert '禁止' in ask('比较投放')
  assert '永久' in ask('恢复')
  assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.click('#reset')
  assert '参与中' in p.inner_text('#state')
 b.close()
