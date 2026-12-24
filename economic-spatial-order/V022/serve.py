"""Local same-origin viewer. Python 3.10+, curl."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
import re,subprocess
class Viewer(BaseHTTPRequestHandler):
 def do_GET(self):
  if self.headers.get('Host')!='127.0.0.1:8022':return self.send_error(403)
  if self.path=='/':
   data=Path(__file__).with_name('index.html').read_bytes()
   mime='text/html;charset=utf-8'
  elif re.fullmatch(r'/quote/(sh(600|601|603|605|688)|sz(000|001|002|003|300|301))[0-9]{3}',self.path):
   try:
    data=subprocess.check_output(['curl','-q','-fsS','--max-time','7','--max-filesize','32768','https://qt.gtimg.cn/q='+self.path[7:]],timeout=8)
   except (OSError,subprocess.SubprocessError):return self.send_error(502)
   mime='application/octet-stream'
  else:return self.send_error(404)
  self.send_response(200)
  self.send_header('Content-Type',mime)
  self.send_header('Cache-Control','no-store')
  self.end_headers()
  self.wfile.write(data)
if __name__=='__main__':
 ThreadingHTTPServer(('127.0.0.1',8022),Viewer).serve_forever()
