"""Optional local AI coach. Only sends typed question and module title."""
import os,json,urllib.request
from pathlib import Path
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
origin='http://127.0.0.1:8034'
class Handler(BaseHTTPRequestHandler):
 def reply(self,body,kind):
  self.send_response(200)
  self.send_header('Content-Type',kind+'; charset=utf-8')
  self.send_header('Content-Length',str(len(body)))
  self.end_headers()
  self.wfile.write(body)
 def do_GET(self):
  if self.path!='/':return self.send_error(404)
  self.reply(Path(__file__).with_name('index.html').read_bytes(),'text/html')
 def do_POST(self):
  if self.path!='/coach' or self.headers.get('Origin')!=origin or self.headers.get('Host')!='127.0.0.1:8034':return self.send_error(403)
  try:
   n=int(self.headers.get('Content-Length',0))
   if not 0<n<=4096:raise ValueError
   req=json.loads(self.rfile.read(n))
   prompt=req['topic'][:60]+'：'+req['question'][:500]
  except Exception:return self.send_error(400)
  try:
   payload=dict(model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'),store=False,max_output_tokens=450,instructions='你是抹茶猎金游戏的决策教练。用简洁中文，给一项可执行的跨学科练习和一个追问。不编造行情，不提供具体交易指令。',input=prompt)
   call=urllib.request.Request('https://api.openai.com/v1/responses',json.dumps(payload).encode(),{'Authorization':'Bearer '+os.environ['OPENAI_API_KEY'],'Content-Type':'application/json'})
   with urllib.request.urlopen(call,timeout=25) as r:data=json.load(r)
   text=next(c['text'] for m in data['output'] for c in m.get('content',[]) if c['type']=='output_text')
  except Exception:return self.send_error(502)
  self.reply(json.dumps(dict(text=text)).encode(),'application/json')
if __name__=='__main__':
 if not os.getenv('OPENAI_API_KEY'):raise SystemExit('请在本机环境中配置 OPENAI_API_KEY')
 print(origin)
 ThreadingHTTPServer(('127.0.0.1',8034),Handler).serve_forever()
