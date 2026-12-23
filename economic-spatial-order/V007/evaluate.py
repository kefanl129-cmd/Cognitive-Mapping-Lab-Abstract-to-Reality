import csv
from datetime import date,timedelta
from statistics import mean
from pathlib import Path

root=Path(__file__).parent
def forecast(history,target):
    same=history[target-timedelta(days=7)]
    def grouped(split):
        def group(d):
            return 'weekend' if d.weekday()>4 else 'Friday' if split and d.weekday()==4 else 'weekday'
        return mean(v for d,v in history.items() if group(d)==group(target))
    return {'上周同日':same,'可见历史均值':mean(history.values()),'末次可见值':history[max(history)],
            '周期两组':grouped(False),'周五单列三组':grouped(True)}

def evaluate(data):
    days=sorted(data)
    if len(days)!=14 or (days[-1]-days[0]).days!=13 or min(data.values())<0:
        raise ValueError('需要连续14天非负计数')
    rows=[]
    scores=[]
    for mode in ['固定留出','延迟滚动']:
        errors={}
        for d in days[7:]:
            cutoff=days[6] if mode=='固定留出' else d-timedelta(days=3)
            pred=forecast({k:v for k,v in data.items() if k<=cutoff},d)
            for model,p in pred.items():
                e=p-data[d]
                errors.setdefault(model,[]).append(e)
                rows.append([mode,d,cutoff,model,data[d],round(p,6),round(e,6),round(abs(e),6)])
        total=sum(data[d] for d in days[7:])
        for model,es in errors.items():
            ae=sum(map(abs,es))
            scores.append([mode,model,len(es),round(ae/len(es),2),round(100*ae/total,4) if total else 'NA',round(mean(es),2)])
    return rows,scores

if __name__=='__main__':
    with (root/'input.csv').open(encoding='utf-8-sig') as f:
        records=list(csv.DictReader(f))
    if len(records)!=14:
        raise ValueError('输入必须恰好14行，日期不能重复')
    rows,scores=evaluate({date.fromisoformat(r['日期']):int(r['实测']) for r in records})
    for name,header,body in [('daily','协议 日期 可见截止 模型 实测 预测 预测减实测 绝对误差',rows),
                             ('scores','协议 模型 天数 MAE WAPE百分数 平均偏差',scores)]:
        with (root/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
            w=csv.writer(f)
            w.writerow(header.split())
            w.writerows(body)
