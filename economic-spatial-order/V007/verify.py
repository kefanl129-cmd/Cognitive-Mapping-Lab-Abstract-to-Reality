from evaluate import evaluate,root,csv,date
with (root/'input.csv').open(encoding='utf-8-sig') as f:
    data={date.fromisoformat(r['日期']):int(r['实测']) for r in csv.DictReader(f)}
rows,scores=evaluate(data)
assert len(rows)==70 and len(scores)==10
assert [s[4] for s in scores]==[8.2521,17.173,25.4994,7.22,6.1781,8.2521,15.8385,30.2118,7.339,6.1033]
for day in data:
    changed,_=evaluate({**data,day:data[day]+10000})
    for before,after in zip(rows,changed):
        if day>before[2]:
            assert before[5]==after[5]
assert all(s[4]=='NA' for s in evaluate(dict.fromkeys(data,0))[1])
print('OK')
