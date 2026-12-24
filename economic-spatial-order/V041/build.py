from pathlib import Path
import json
base=Path(__file__).resolve().parent
mods={i:(base.parent/f'V{i:03}/index.html').read_text() for i in range(19,34)}
mods[35]=(base/"ticket.html").read_text()
mods[37]=(base/"eric.html").read_text()
mods[38]=(base/"board.html").read_text()
mods[41]=(base/"lucy.html").read_text()
def alias(s):
 return s.replace('悦达 889','睿熙商业集群').replace('悦达','睿熙').replace('盐城宝龙广场','泊御商业集群').replace('宝龙广场','泊御商业集群').replace('宝龙','泊御')
mods={i:alias(v) for i,v in mods.items()}
(base/'index.html').write_text(alias((base/'app.html').read_text()).replace('MODULE_DATA',json.dumps(mods,ensure_ascii=False).replace('<',r'\u003c')))
