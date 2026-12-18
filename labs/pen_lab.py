"""Run from the course BallPenProductionLine checkout at 8e8f3ca."""
from pathlib import Path
import random,runpy,sys
def build():
    s=Path('prod.py').read_text()
    s=s.replace('    cap: Optional','    spring: Optional[Component] = None\n    cap: Optional').replace('self.cap])','self.cap, self.spring])').replace('"cartridge", "cap")','"cartridge", "cap", "spring")').replace('cap=parts','spring=parts["spring"], cap=parts')
    s=s.replace('while not self.bins[name]:','for attempt in range(100):\n                if self.bins[name]: break').replace('    def _assemble_one','            if not self.bins[name]: raise RuntimeError("Starvation")\n\n    def _assemble_one')
    Path('spring.py').write_text(s)
    a=Path('anim.py').read_text().replace('SPEED  = 0.13','SPEED  = 0.25').replace('TOTAL_FRAMES = 260','TOTAL_FRAMES = 150').replace('ax.text(7.75, 9.5','title = ax.text(7.75, 9.5').replace('"Bin",','"",')
    a=a[:a.index('        for i in range(min(bins')] + """        level=min(5,bins[ct])
        bar=ax.bar(X_BIN,level*.16,bottom=LANE_Y[ct]-.4,width=.7,color='gold' if level==5 else 'teal',zorder=4)
        frame_artists.extend(bar.patches)
""" + a[a.index('        bin_labels[ct].set_text'):]
    a=a.replace('    m = counters["made"]','    if counters["rejected"] > 5:\n        title.set(color="red",text="Ball Pen Production Line - HIGH REJECT RATE")\n    m = counters["made"]')
    Path('faster.py').write_text(a)
def test_block(monkeypatch):
    build()
    monkeypatch.setattr(random,'random',lambda:0.)
    m=runpy.run_path('spring.py')['ProductionLine']()
    import pytest
    with pytest.raises(RuntimeError):m.run(5)
    assert not m.shipped
if __name__=='__main__':
    build()
    for file,seed,rate in [('prod',42,.05),('prod',1,.05),('spring',42,.05),('prod',42,.4)]:
        random.seed(seed)
        m=runpy.run_path(file+'.py')['ProductionLine']()
        for x in m.makers.values(): x.defect_rate=rate
        m.run(5)
        print('Ratio',file,seed,rate,sum(x.processed for x in m.makers.values())/len(m.shipped))
