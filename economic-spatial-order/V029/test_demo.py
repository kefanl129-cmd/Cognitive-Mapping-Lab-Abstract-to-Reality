from pathlib import Path
from playwright.sync_api import sync_playwright
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
 p=b.new_page(viewport={'width':390,'height':844})
 for i in range(3):
  p=b.new_page(viewport={'width':390,'height':844});p.set_content(Path(__file__).with_name('index.html').read_text())
  p.locator('#options button').nth(i).click()
  if not i:
   p.click('#escalate')
   assert '未退 3000' in p.inner_text('#audit')
  p.click('#reconcile')
  assert '未退 0' in p.inner_text('#audit')
  assert p.evaluate('document.documentElement.scrollWidth<=390')
  assert p.evaluate('''()=>{for(let s of [true,false])for(let p=300;p<=1500;p+=50)for(let d of [20,0,-20,0,100]){
   $('signal').value=d;$('price').value=p;$('shock').checked=s;render()
   if(!$('calc').textContent.startsWith('公司可选 '+(!s&&bull&&p>500?4:2)+' 单'))return false
   if((s||d<=-20)&&bull)return false
  }return true}''')
 b.close()
 print('PASS')
