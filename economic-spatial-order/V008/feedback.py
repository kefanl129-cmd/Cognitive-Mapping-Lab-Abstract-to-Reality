import csv
from statistics import mean
from datetime import date,timedelta
from evaluate import forecast,root

def load():
    with (root/'input.csv').open(encoding='utf-8-sig') as f:
        pairs=[(date.fromisoformat(r['日期']),int(r['实测'])) for r in csv.DictReader(f)]
    if len(dict(pairs))!=len(pairs):
        raise ValueError('日期重复')
    return dict(pairs)

def replay(data):
    days=sorted(data)
    if len(days)<14 or (days[-1]-days[0]).days!=len(days)-1 or min(data.values())<0:
        raise ValueError('需要至少14天连续非负计数')
    saved={}
    rows=[]
    for t in days[7:]:
        cutoff=t-timedelta(days=3)
        history={d:data[d] for d in days if d<=cutoff}
        preds=forecast(history,t)
        base=preds['周期两组']
        residuals=[history[d]-v for d,v in saved.items() if d in history]
        shift=mean(residuals)/2 if residuals else 0
        corrected=max(0,base+shift)
        saved[t]=base
        rows.append([t,cutoff,len(residuals),preds['上周同日'],base,corrected-base,corrected,
                     data[t],abs(base-data[t]),abs(corrected-data[t])])
    return rows

def score(rows):
    total=sum(r[7] for r in rows)
    for i,name in [(3,'上周同日'),(4,'周期两组'),(6,'延迟反馈')]:
        errors=[r[i]-r[7] for r in rows]
        ae=sum(map(abs,errors))
        yield [name,len(rows),ae/len(rows),100*ae/total if total else 'NA',mean(errors)]

def write(name,header,rows):
    with (root/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f)
        w.writerow(header.split())
        for row in rows:
            w.writerow([round(v,5) if isinstance(v,float) else v for v in row])

if __name__=='__main__':
    rows=replay(load())
    write('daily.csv','日期 可见截止 已知残差数 上周同日 周期两组 修正量 修正预测 实测 原绝对误差 修正绝对误差',rows)
    write('scores.csv','模型 天数 MAE WAPE百分数 平均偏差',score(rows))
