from pathlib import Path
import json
base=Path(__file__).resolve().parent
mods={i:(base.parent/f'V{i:03}/index.html').read_text() for i in range(19,34)}
mods[35]=(base/"ticket.html").read_text()
mods[37]=(base/"eric.html").read_text()
mods[38]=(base/"board.html").read_text()
(base/'index.html').write_text((base/'app.html').read_text().replace('MODULE_DATA',json.dumps(mods,ensure_ascii=False).replace('<',r'\u003c')))
