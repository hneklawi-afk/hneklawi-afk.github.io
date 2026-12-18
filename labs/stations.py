"""Small list-based pen line. Any station can emit zero, one or several parts."""
from dataclasses import dataclass
from datetime import date,timedelta
from copy import deepcopy

@dataclass(frozen=True)
class Part:
    kind:str
    batch_date:date
    lot:str

class Maker:
    def process(self,order):
        return [Part(kind,order,'LOT-42') for kind in ('barrel','cap','tip','cartridge','spring')]

class Inspection:
    def process(self,parts):
        return [p for p in parts if 0 <= (date.today()-p.batch_date).days <= 30]

class Assembly:
    def process(self,parts):
        return [tuple(parts)] if len(parts)==5 and len({p.kind for p in parts})==5 else []

class SimulationState:
    def __init__(self):
        self.items=[]
        self.bins=[]
        self.counters=dict(shipped=0,rejected=0)
    def tick(self,stamp):
        self.items=Maker().process(stamp)
        self.bins=Inspection().process(self.items)
        self.counters['rejected']+=len(self.items)-len(self.bins)
        self.counters['shipped']+=len(Assembly().process(self.bins))
    def snapshot(self):
        # A web page or Tkinter view can render a copy without changing the model.
        return deepcopy(vars(self))

def render(model):
    return str(model.snapshot()['counters'])

if __name__=='__main__':
    line=SimulationState()
    for age in [30,31]:
        line.tick(date.today()-timedelta(days=age))
        print(render(line))
    assert line.counters==dict(shipped=1,rejected=5)
