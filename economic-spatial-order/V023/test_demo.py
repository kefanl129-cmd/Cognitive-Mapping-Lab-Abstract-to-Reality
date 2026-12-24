from pathlib import Path
from playwright.sync_api import sync_playwright

with sync_playwright() as w:
    b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    p=b.new_page()
    errors=[]
    p.on('pageerror',lambda e:errors.append(str(e)))
    p.set_content(Path(__file__).with_name('index.html').read_text())
    for mode in ('fixed','open','split'):
        p.click('#'+mode)
        rows=p.evaluate('history23')
        assert len(rows)==25
        for r in rows:
            assert abs(r['W']-r['C']-r['v']-r['m'])<1e-9
            assert abs(r['I']-r['I0']-r['shift'])<1e-9
            assert r['v']>0
            for k in ('C','v','m'):
                assert abs(sum(i[k.lower()] for i in r['firms'])-r[k])<1e-9
        if mode=='open':
            assert [len(rows[i]['firms']) for i in (7,8,16,17)]==[2,3,3,2]
    assert all(r['R']==.5 for r in rows)
    assert [round(i['r'],4) for i in rows[-1]['firms']]==[.9,.1]
    p.click('#open')
    p.evaluate("()=>{$('cost').value=38;$('trend').value=-15;render()}")
    assert p.evaluate('history23.length<25 && model(history23.length)===null')
    p.set_viewport_size(dict(width=390,height=844))
    assert p.evaluate('document.documentElement.scrollWidth<=390')
    assert not errors,errors
    b.close()
    print('PASS')
