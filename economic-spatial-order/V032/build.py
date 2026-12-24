import json,subprocess,sys,pathlib,datetime
url='https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=sh000300,day,2024-01-01,2025-12-31,640,qfq'
data=json.loads(pathlib.Path(sys.argv[1]).read_bytes() if len(sys.argv)>1 else subprocess.check_output(['curl','-fsSL',url]))['data']['sh000300']['day']
assert len(data)==485 and data[-1][0]=='2025-12-31'
assert all(a[0]<b[0] for a,b in zip(data,data[1:]))
out=[]
for year in ['2024','2025']:
 d=[x for x in data if x[0].startswith(year)]
 for t in range(9,len(d)-5,5):
  price=[float(x[2]) for x in d[t-9:t+1]]
  vol=[float(x[5]) for x in d[t-9:t+1]]
  assert min(price+vol)>0
  out.append(dict(year=year,date=d[t][0],start=d[t+1][0],end=d[t+5][0],path=[round(100*x/price[0],4) for x in price],momentum=round(price[-1]/price[-6]-1,7),volume=round(sum(vol[5:])/sum(vol[:5]),6),ret=round(float(d[t+5][2])/float(d[t+1][1])-1,7)))
print(len(out))
pathlib.Path('index.html').write_text(pathlib.Path('template.html').read_text().replace('DATA_HERE',json.dumps(out)).replace('URL_HERE',url))
