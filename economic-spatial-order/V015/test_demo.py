from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page()
 p.set_content(Path('index.html').read_text())
 print(p.inner_text('#score'),p.inner_text('#rows'),p.inner_text('#plans'))
 assert p.locator('#rows tr').count()==3
 p.eval_on_selector('#effect','e=>{e.value=0;refresh()}')
 assert p.inner_text('#plans').count('0.00%')==4 and '不追加' in p.inner_text('#decision')
 b.close()
