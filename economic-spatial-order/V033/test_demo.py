from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 p.set_content(Path(__file__).with_name('index.html').read_text())
 assert p.evaluate('''()=>{
 for(let i=0;i<92;i++){
 $('life').selectedIndex=0;$('rule').value='rule';$('lock').click()
 $('reason').selectedIndex=1;$('want').value=i%2?0:1;$('commit').click()
 if(item.window||item.actual!==(i%2?0:.25)||!$('result').hidden)return false
 $('reveal').click();$('rev').value='updated';$('next').click()
 if($('rule').value!=='updated')return false
 }
 return history33.length===92&&document.documentElement.scrollWidth<=390
 }''')
 b.close();print('PASS')
