import csv
from datetime import date
from fractions import Fraction
from pathlib import Path

root = Path(__file__).parent
prev = None
with (root/'paired.csv').open(encoding='utf-8-sig') as f, (root/'results.csv').open('w',encoding='utf-8-sig',newline='') as out:
    w = csv.writer(out)
    w.writerow(['日期','A','B','A份额%','日差_百分点','二阶差_百分点','A日差','总量项','份额项'])
    for r in csv.DictReader(f):
        d = date.fromisoformat(r['date'])
        a,b = int(r['A']),int(r['B'])
        n = a+b
        if min(a,b)<0 or not n or (prev and d<=prev[0]):
            raise ValueError(r)
        s = Fraction(a,n)
        v = acc = delta = scale = mix = None
        if prev and (d-prev[0]).days==1:
            _,a0,n0,s0,v0 = prev
            v = 100*(s-s0)
            if v0 is not None:
                acc = v-v0
            delta = a-a0
            scale = (s+s0)*(n-n0)/2
            mix = (n+n0)*(s-s0)/2
            if scale+mix != delta:
                raise ArithmeticError(d)
        w.writerow([d,a,b]+[round(float(x),5) if x is not None else '' for x in (100*s,v,acc,delta,scale,mix)])
        prev = d,a,n,s,v
