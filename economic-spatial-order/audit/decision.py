from fractions import Fraction as F

def choose(plans, current, mode, target, budget, scope=None):
    # plans[x] = (resource, scenarios), scenarios[s][(origin, store)] = (flow, minutes)
    if mode not in ("grow", "protect") or current not in plans:
        raise ValueError("missing mode or baseline")
    def qty(v):
        if type(v) not in (int, str, F):
            raise ValueError("use integers or decimal strings")
        v = F(v)
        if v < 0:
            raise ValueError("negative input")
        return v
    b = {i: qty(v) for i, v in target.items()}
    if not b or min(b.values()) <= 0:
        raise ValueError("positive tasks required")
    ref = plans[current][1]
    if not ref:
        raise ValueError("no scenarios")
    def evaluate(rows):
        if not rows or {i for i,j in rows} != set(b):
            raise ValueError("incomplete origins")
        if scope is not None and scope not in {j for i,j in rows}:
            raise ValueError("unknown store")
        flow = {k: qty(v) for k,(v,d) in rows.items()}
        served = {i: sum(v for (h,j),v in flow.items() if h == i) for i in b}
        cost = sum(qty(rows[i,j][1])*v*b[i]/served[i]
                   for (i,j),v in flow.items() if served[i])
        focus = sum(v for (i,j),v in flow.items() if scope is None or j == scope)
        return focus, sum(flow.values()), cost, served
    base = {s:evaluate(rows) for s,rows in ref.items()}
    scores = {}
    for name,(resource,scenarios) in plans.items():
        if scenarios.keys() != ref.keys():
            raise ValueError("scenario mismatch")
        resource = qty(resource)
        values = []
        for s,rows in scenarios.items():
            if rows.keys() != ref[s].keys():
                raise ValueError("route mismatch")
            focus,total,cost,served = evaluate(rows)
            if any(served[i] < b[i] for i in b) or total < base[s][1]:
                continue
            values.append(focus-base[s][0] if mode=="grow" else -cost)
        if len(values)==len(ref) and resource<=qty(budget):
            scores[name]=(min(values),-resource)
    return {k for k,v in scores.items() if v==max(scores.values())}

def plan(a,b,d=5,r=0):
    return r, {"normal":{("zone","A"):(a,d),("zone","B"):(b,d)}}

p = {"old":plan(30,50),"shift":plan(40,40),"net":plan(35,50,6),
     "loss":plan(60,10),"fast":plan(30,50,3),"over":plan(99,1,1,9)}
def check(mode,scope=None,n=60):
    return choose(p,"old",mode,{"zone":n},1,scope)
assert check("grow","A")=={"shift"}
assert check("grow")=={"net"}
assert check("protect")=={"fast"}
assert check("protect",n=101)==set()
p["tie"]=plan(35,50,6)
assert check("grow")=={"net","tie"}
p["net"][1]["normal"]["zone","A"]=(0,6)
assert check("grow")=={"tie"}

def allocate(demand, weights, capacity, minutes, beta):
    from math import exp, isfinite
    if not demand or not capacity or weights.keys()!=capacity.keys():
        raise ValueError("incomplete")
    pairs={(i,j) for i in demand for j in capacity}
    if minutes.keys()!=pairs:
        raise ValueError("unknown route")
    for v in [beta,*demand.values(),*capacity.values(),*weights.values(),
              *(d for d in minutes.values() if d is not None)]:
        if not isfinite(v) or v<0:
            raise ValueError("invalid quantity")
    if min(weights.values())<=0:
        raise ValueError("invalid attraction")
    # None is reserved for confirmed closure. weights = exp(theta)
    k={(i,j):0 if d is None else weights[j]*exp(-beta*d)
       for (i,j),d in minutes.items()}
    q={(i,j):demand[i]*k[i,j]/(1+sum(k[i,h] for h in capacity))
       for i,j in pairs}
    a={j:sum(q[i,j] for i in demand) for j in capacity}
    return {(i,j):(str(q[i,j]*min(1,capacity[j]/a[j]) if a[j] else 0),
                   str(minutes[i,j] or 0)) for i,j in pairs}

def feedback(expected_key, observed_key, served, tasks, spent, budget,
             effect_lower_bound, minimum_gain):
    # key includes site, boundary, metric, unit, horizon and assigned action
    if not tasks or expected_key!=observed_key or served.keys()!=tasks.keys():
        return "hold"
    if spent>budget or any(served[i]<tasks[i] for i in tasks):
        return "review"
    if effect_lower_bound is None or not effect_lower_bound>=minimum_gain:
        return "hold"
    return "eligible_for_review"

z=allocate({"i":100},{"a":1,"b":1},{"a":20,"b":80},
           {("i","a"):3,("i","b"):None},0)
assert F(z["i","a"][0])==20 and F(z["i","b"][0])==0
assert feedback("site1","site2",{1:6},{1:6},0,1,2,1)=="hold"
assert feedback("x","x",{1:5},{1:6},0,1,2,1)=="review"
assert feedback("x","x",{1:6},{1:6},0,1,None,1)=="hold"
assert feedback("x","x",{1:6},{1:6},0,1,2,1)=="eligible_for_review"

