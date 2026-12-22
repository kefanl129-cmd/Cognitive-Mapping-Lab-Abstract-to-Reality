"""python audit.py 门店.csv [分类统计.xlsx] > audit.json"""
import csv,io,json,re,sys,unicodedata
from pathlib import Path
from collections import Counter

def clean(v):
    s=str(v if v is not None else '').strip()
    return '' if s.lower() in ('na','n/a','null','-','未知') else s

def key(s):
    return re.sub(r'[\s_-]','',unicodedata.normalize('NFKC',clean(s))).lower()

def read_csv(path):
    raw=Path(path).read_bytes()
    for encoding in ['utf-8-sig','gb18030']:
        try:
            s=raw.decode(encoding)
            break
        except UnicodeError: continue
    else: raise ValueError('请使用 UTF-8 或 GB18030')
    return list(csv.reader(io.StringIO(s),delimiter='\t' if s.count('\t')>s.count(',') else ','))

fields={'名称':'名称 门店名称 店名 商户名称 POI名称 商家名称 name 标准名称 门店标准名称',
'ID':'id poiid 高德POIID','地址':'地址 address 详细地址 门店地址','类别':'分类 类别 type 业态 POI类型 主营商品类型',
'状态':'营业状态 状态 status','楼层':'楼层 floor','营业时间':'营业时间 opentime','位置':'经纬度 location 坐标',
'经度':'经度 lng longitude','纬度':'纬度 lat latitude','归属':'所属商业体 商业体 商场'}
def audit(rows):
    for n,h in enumerate(rows[:20]):
        mapping={f:i for f,names in fields.items() for i,v in enumerate(h) if key(v) in names.lower().split()}
        if '名称' in mapping: break
    else: raise ValueError('未找到门店名称列，请检查表头')
    nodes=[];seen={};repeat=[];bad=[]
    for line,row in enumerate(rows[n+1:],n+2):
        if not any(map(clean,row)): continue
        if len(row)!=len(h): bad.append(line);continue
        x={f:clean(row[mapping[f]]) if f in mapping else '' for f in fields}
        if not x['名称']: bad.append(line);continue
        signature=tuple(row)
        if signature in seen: repeat.append([line,seen[signature]]);continue
        seen[signature]=line
        nodes.append(dict(x,记录号=line))
    ids=Counter(x['ID'] for x in nodes)
    pairs=Counter((key(x['名称']),key(x['地址'])) for x in nodes)
    for x in nodes:
        issues=[]
        if not x['ID']:issues.append('缺ID')
        elif ids[x['ID']]>1:issues.append('同ID多条')
        if pairs[key(x['名称']),key(x['地址'])]>1:issues.append('同名同址待核')
        if not x['地址']:issues.append('缺地址')
        if '889' not in key(x['名称']+x['地址']+x['归属']):issues.append('归属待核')
        if x['状态'] not in ('正常营业','营业中','营业','正常'):issues.append('营业待核')
        x['核验']=issues
        x['优先查询']=not issues and bool(re.search('快餐|简餐|盖饭|盖浇|便当',x['名称']+x['类别']))
    return dict(字段映射={f:h[i] for f,i in mapping.items()},完全重复记录与原记录=repeat,异常记录号=bad,
        已知不同ID数=len(set(ids)-{''}),候选ID=[x['ID'] for x in nodes if x['优先查询']],记录=nodes)

def overview(path):
    from openpyxl import load_workbook
    wb=load_workbook(path,read_only=True,data_only=True)
    result={}
    for sheet in wb:
        rows=[list(map(clean,r)) for r in sheet.values if any(map(clean,r))]
        result[sheet.title]=dict(非空行数=len(rows),预览=rows[:12])
    wb.close()
    return result

if __name__=='__main__':
    result=audit(read_csv(sys.argv[1]))
    if len(sys.argv)>2: result['分类表预览']=overview(sys.argv[2])
    print(json.dumps(result,ensure_ascii=False,indent=2))
