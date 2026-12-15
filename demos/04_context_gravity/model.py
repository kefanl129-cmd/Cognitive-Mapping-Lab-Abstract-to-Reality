"""Context Gravity spatial model: posets, weighted connectivity and feedback."""
from dataclasses import dataclass, field
from math import exp, log

@dataclass(frozen=True)
class ContextNode:
    id: str; label: str; subspaces: tuple[str, ...]
    frequency: float; evidence: float; goal_relevance: float; user_weight: float = 0.0
    def mass(self, decay=.08):
        return max(0., (1-decay)*(.30*self.frequency+.35*self.evidence+.25*self.goal_relevance+.10*self.user_weight))

@dataclass(frozen=True)
class ContextEdge:
    source: str; target: str; relation: str
    probability: float; evidence: float; stitch_cost: float
    deviation: float=0.; required: bool=False
    def score(self):
        return log(max(self.probability,1e-9))+1.4*self.evidence-.8*self.stitch_cost-2.2*self.deviation

@dataclass
class ContextField:
    nodes: dict[str,ContextNode]; edges: list[ContextEdge]
    precedence: set[tuple[str,str]]=field(default_factory=set)
    def respects_poset(self,path):
        order={node:i for i,node in enumerate(path)}
        return all(a not in order or b not in order or order[a]<=order[b] for a,b in self.precedence)
    def path_score(self,path):
        if not self.respects_poset(path): return float("-inf")
        lookup={(e.source,e.target):e for e in self.edges}; total=0.
        for a,b in zip(path,path[1:]):
            edge=lookup.get((a,b))
            if edge is None:return float("-inf")
            total+=edge.score()+.12*self.nodes[b].mass()
        required={e.source for e in self.edges if e.required}|{e.target for e in self.edges if e.required}
        return total-1.8*len(required.difference(path))
    def softmax(self,paths,beta=1.):
        scores=[self.path_score(p) for p in paths]; finite=[s for s in scores if s!=float("-inf")]
        anchor=max(finite) if finite else 0.; weights=[0. if s==float("-inf") else exp(beta*(s-anchor)) for s in scores]; z=sum(weights) or 1.
        return {" → ".join(p):w/z for p,w in zip(paths,weights)}

def demo_field():
    N=ContextNode
    nodes={
      "fail":N("fail","刷卡失败",("event","station"),.22,1,.95),
      "short":N("short","缺少300日元",("event","object"),.10,1,.95),
      "promise":N("promise","约定归还",("dialogue","constraint"),.12,1,1,.8),
      "search":N("search","寻找零钱",("event","space"),.28,.9,.88),
      "coin":N("coin","发现500日元",("event","object"),.09,1,.92),
      "walk":N("walk","夜间步行",("visual-prior","space"),.92,.35,.62),
      "return":N("return","返回车站",("event","station"),.58,1,1),
      "handover":N("handover","完成交付",("event","dialogue"),.82,1,1)}
    E=ContextEdge
    edges=[E("fail","short","causal",.82,1,.08,required=True),E("short","promise","dialogue",.75,1,.10,required=True),E("promise","search","goal",.71,.95,.12,required=True),E("search","coin","discovery",.64,1,.10,required=True),E("coin","walk","decision",.59,.9,.14,required=True),E("walk","return","spatial",.88,.75,.06,required=True),E("return","handover","resolution",.91,1,.04,required=True),E("fail","walk","high-frequency shortcut",.94,.18,.02,.72),E("walk","handover","visual shortcut",.96,.15,.02,.86)]
    precedence={("fail","short"),("short","promise"),("promise","search"),("search","coin"),("coin","return"),("return","handover")}
    paths=[["fail","short","promise","search","coin","walk","return","handover"],["fail","walk","handover"]]
    return ContextField(nodes,edges,precedence),paths
