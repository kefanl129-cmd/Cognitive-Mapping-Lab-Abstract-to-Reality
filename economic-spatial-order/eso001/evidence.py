"""悦达889 到店路径证据检索。限单个同质消费群、单时段。仅处理已核实的观测。
每条记录含 poi,origin,entrance,slot,kind,value,source,verified。
kind 顺序见 PATH。value 依次为最大分钟数、步行分钟、室内分钟、开门布尔值、等候分钟。
slot 应含日期与时区。预算仅计入选证据 JSON 字符数。
"""
import json,math
PATH=('limit','walk','indoor','open','wait')
def retrieve(rows,poi,origin,entrance,slot,budget):
    scope=dict(poi=poi,origin=origin,entrance=entrance,slot=slot)
    if not all(scope.values()): raise ValueError('缺少路径标识')
    chosen=[]
    for k in PATH:
        matches=[r for r in rows if r.get('kind')==k and r.get('verified') is True
                 and r.get('source') and all(r.get(a)==b for a,b in scope.items())]
        if not matches:return dict(status='缺证据',field=k)
        vals=[r.get('value') for r in matches]
        if not all(type(v)==bool if k=='open' else type(v) in (int,float) and math.isfinite(v) and v>=0 for v in vals):
            return dict(status='无效值',field=k)
        if len(set(vals))>1:return dict(status='来源冲突',field=k)
        chosen.append(
                      min((json.dumps(r,ensure_ascii=False,sort_keys=True) for r in matches),key=len))
    payload='['+','.join(chosen)+']'
    if len(payload)>budget:return dict(status='预算不足',required=len(payload))
    return dict(status='证据齐全',payload=payload)
def check(result):
    if result['status']!='证据齐全':return result
    limit,walk,inside,opened,wait=[r['value'] for r in json.loads(result['payload'])]
    return dict(minutes=walk+inside+wait,feasible=opened and walk+inside+wait<=limit)
