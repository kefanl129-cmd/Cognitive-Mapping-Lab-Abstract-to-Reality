from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 p.set_content(Path(__file__).with_name('index.html').read_text())
 assert p.is_hidden('#results') and p.is_disabled('#freeze')
 assert p.evaluate('data.every((d,i)=>d.date<d.start&&d.start<d.end&&(!i||data[i-1].end<=d.date))')
 p.click('#reveal');assert p.is_disabled('#p')
 p.click('#next');p.click('#reveal');p.click('#freeze')
 print(p.inner_text('#results'))
 assert p.is_disabled('#hot') and p.evaluate('document.documentElement.scrollWidth<=390')
 assert p.evaluate('record.plans[3].net===0&&log.length===2&&Math.abs(record.plans[0].avg-record.plans[2].avg)<1e-9')
 b.close()
