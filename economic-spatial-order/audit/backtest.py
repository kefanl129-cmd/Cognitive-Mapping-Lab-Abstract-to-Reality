from math import log1p
from statistics import mean

# 12 月 7 日（周一）起，连续 14 天
q = [10185,10713,10788,10920,13795,19035,16486,
     11018,11032,13194,11959,14022,18019,18731]
x = list(map(log1p, [10.7,1.9,.1,0,0,6.4,18,.8,0,.3,0,1.6,6.7,.1]))
errors = [0.0] * 6
for t in range(7, 14):
    history = range(t - 2)
    def avg(z, i, groups=2):
        def key(j):
            return (j % 7 >= 5) if groups == 2 else (0, 0, 0, 0, 1, 2, 2)[j % 7]
        return mean(z[j] for j in history if key(j) == key(i))

    dx = [x[i] - avg(x, i) for i in history]
    b = sum(dx[i] * (q[i] - avg(q, i)) for i in history) / sum(v*v for v in dx)
    base = avg(q, t)
    predictions = [q[t-3], mean(q[i] for i in history), q[t-7], base,
                   base + b * (x[t] - avg(x, t)), avg(q, t, 3)]
    for k, p in enumerate(predictions):
        errors[k] += abs(q[t] - p)
print([f"{e / sum(q[7:]):.2%}" for e in errors])
