"""Context Sovereignty model over polymorphic attention-economic regions."""
from dataclasses import dataclass

@dataclass(frozen=True)
class Signal:
    name: str
    density: float
    structure: float
    evidence: float
    objective_fit: float
    execution_volume: float
    reference_rate: float
    def sovereignty(self):
        core=self.density*self.structure*self.evidence*self.objective_fit
        return core+.20*self.reference_rate+.05*self.execution_volume
    def surface_power(self):
        return .75*self.execution_volume+.25*self.reference_rate

@dataclass(frozen=True)
class Morph:
    name: str; settlement_unit: str; transport_friction: float; gate: str
    def market_radius(self,signal):
        return (signal.sovereignty()+signal.reference_rate)/max(self.transport_friction,1e-9)

MORPHS=(
 Morph("口语/印刷","复述率与引述率",.82,"记忆与编辑"),
 Morph("互联网/搜索","点击率与停留时长",.58,"排序与推荐"),
 Morph("AI/Agent","模型参照率",.36,"召回、Context与推理"),
 Morph("AI短剧","生成保留率",.44,"分镜、生成、剪辑与平台"))
HIGH_DENSITY=Signal("高密度约束信号",.95,.94,.98,.96,.35,.72)
HIGH_VOLUME=Signal("高执行量通用模板",.28,.22,.35,.30,.98,.84)
def decision(signal):
    return {"name":signal.name,"context_sovereignty":round(signal.sovereignty(),4),"surface_power":round(signal.surface_power(),4),"market_radii":{m.name:round(m.market_radius(signal),4) for m in MORPHS}}
