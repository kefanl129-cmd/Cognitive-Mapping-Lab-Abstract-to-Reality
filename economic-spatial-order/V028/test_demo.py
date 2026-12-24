from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 p.set_content(Path(__file__).with_name('index.html').read_text())
 assert p.evaluate('''()=>{for(let a=0;a<4;a++)for(let b=0;b<3;b++)for(let c=0;c<3;c++)for(let d=0;d<3;d++){
 for(let j of [a,b,c,d]){$('options').children[j].click();$('next').click()}
 if($('review').hidden||$('choices').children.length!==4)return false
 $('again').click()}return true}''')
 for _ in range(4):
  p.locator('#options button').first.click();p.click('#next')
 assert '-500' in p.inner_text('#ledger')
 assert p.evaluate('document.documentElement.scrollWidth<=390')
 b.close()
