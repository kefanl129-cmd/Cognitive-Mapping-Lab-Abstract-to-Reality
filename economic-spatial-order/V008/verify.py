from feedback import load,replay,score
from evaluate import evaluate
data=load()
rows=replay(data)
old,_=evaluate(data)
assert [round(r[4],6) for r in rows]==[r[5] for r in old if r[0]=='延迟滚动' and r[3]=='周期两组']
assert [r[2] for r in rows]==[0,0,0,1,2,3,4]
assert [round(r[5],2) for r in rows[:4]]==[0,0,0,-131.1]
assert [round(s[3],4) for s in score(rows)]==[8.2521,7.339,7.0931]
for day in data:
    changed=replay({**data,day:data[day]+100000})
    for a,b in zip(rows,changed):
        if day>a[1]:
            assert a[:7]==b[:7]
zero=dict.fromkeys(data,0)
assert all(s[3]=='NA' for s in score(replay(zero)))
spike={**zero,min(data):100000}
assert all(r[6]>=0 for r in replay(spike))
for invalid in ({d:v for d,v in data.items() if d!=rows[1][0]}, {**data,min(data):-1}):
    try:
        replay(invalid)
    except ValueError:
        continue
    raise AssertionError('未拦截异常数据')
print('OK')
