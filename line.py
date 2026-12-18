"""One tick represents one planned second. Only the server advances the local line."""
from dataclasses import dataclass
from enum import Enum
from collections import deque
from random import Random
from uuid import uuid4

DEFECTS = dict(Band=['crack','dent','fit'], Drivers=['coil fault','distortion'],
               Cups=['split pad','poor seal'], Board=['power fault','bad connector'])
FINAL = ['pairing failed','channel imbalance','silent microphone']
class Quality(str, Enum):
    GOOD = 'accepted'
    BAD = 'rejected'

@dataclass(frozen=True)
class Component:
    serial: str
    kind: str
    reason: str = ''

    @property
    def quality(self):
        return Quality.BAD if self.reason else Quality.GOOD

@dataclass(frozen=True)
class Headset:
    serial: str
    parts: tuple
    reason: str

class ComponentMaker:
    def __init__(self, kind, rate, capacity):
        self.kind, self.rate, self.capacity = kind, rate, capacity
        self.buffer = deque()

    def produce(self, rng, serial):
        if len(self.buffer) >= self.capacity:
            return None
        reason = rng.choice(DEFECTS[self.kind]) if rng.random() < self.rate else ''
        part = Component(serial, self.kind, reason)
        if part.quality == Quality.GOOD:
            self.buffer.append(part)
        return part

class AssemblyStation:
    @staticmethod
    def assemble(makers, serial, rng, rate):
        if set(makers) != set(DEFECTS) or not all(m.buffer for m in makers.values()):
            return None
        parts = tuple(m.buffer.popleft() for m in makers.values())
        reason = rng.choice(FINAL) if rng.random() < rate else ''
        return Headset(serial, parts, reason)

class PackagingStation:
    @staticmethod
    def accepts(headset):
        return (not headset.reason and len(headset.parts) == 4
                and {p.kind for p in headset.parts} == set(DEFECTS)
                and all(p.quality == Quality.GOOD for p in headset.parts))

class ProductionLine:
    def __init__(self, target=40, seed=7, rates=None, assembly=.08, capacity=5):
        rates = {**dict.fromkeys(DEFECTS,.09), **(rates or {})}
        if (type(target) != int or not 1 <= target <= 10000 or type(capacity) != int
                or capacity < 1 or set(rates) != set(DEFECTS)
                or not all(0 <= n <= 1 for n in [assembly,*rates.values()])):
            raise ValueError('Check target, capacity and probabilities')
        self.target, self.rng, self.rate = target, Random(seed), assembly
        self.batch = uuid4().hex
        self.makers = {k:ComponentMaker(k,v,capacity) for k,v in rates.items()}
        self.capacity = capacity
        self.parts, self.headsets, self.shipped = [], [], []
        self.planned = self.run = self.bad = self.scrap = 0
        self.temp, self.state, self.alarm = 22., 'Standby', ''
        self.events = deque(['Ready for production'],maxlen=60)
        self.active = False
        self.idle = 0

    def log(self, message):
        self.events.appendleft(f'{self.planned:04d} s   {message}')

    def command(self, action):
        if action == 'clear' and self.alarm:
            self.alarm = ''
            self.state = 'Standby'
        elif self.alarm:
            raise ValueError('Clear the fault first')
        elif action == 'start' and len(self.shipped)<self.target:
            self.state, self.active = 'Productive', True
        elif action == 'stop':
            self.state = 'Standby'
        elif action == 'fault':
            self.state, self.alarm = 'Unscheduled Downtime','Feed drive jam'
        else:
            raise ValueError('Command unavailable. Reset for a new batch.')
        self.log(self.alarm or self.state)

    def tick(self):
        running = self.state == 'Productive'
        self.temp += ((64 if running else 22)-self.temp)*.08
        if not self.active:
            return
        self.planned += 1
        if not running:
            return
        self.run += 1
        for maker in self.makers.values():
            part = maker.produce(self.rng, f'C{len(self.parts)+1:06}')
            if part:
                self.parts.append(part)
                if part.reason:
                    self.bad += 1
                    self.log(f'{part.serial} {part.kind} rejected / {part.reason}')
        b = AssemblyStation.assemble(self.makers,f'H{len(self.headsets)+1:06}',self.rng,self.rate)
        self.idle += 1
        if b:
            self.headsets.append(b)
            if PackagingStation.accepts(b):
                self.shipped.append(b)
                self.idle = 0
                self.log(f'{b.serial} packed / '+ ' '.join(p.serial for p in b.parts))
            else:
                self.scrap += 1
                self.log(f'{b.serial} rejected / {b.reason}')
        if len(self.shipped) == self.target:
            self.active, self.state = False, 'Standby'
            self.log('Target reached')
        elif self.idle >= 100:
            self.alarm, self.state = 'No output for 100 cycles. Check defect settings.', 'Unscheduled Downtime'
            self.log(self.alarm)
            self.idle = 0

    def snapshot(self):
        n = len(self.headsets)
        a = self.run / max(1,self.planned)
        p = n / max(1,self.run)
        q = len(self.shipped) / max(1,n)
        return dict(batch=self.batch,state=self.state,alarm=self.alarm,target=self.target,
                    temperature=round(self.temp,1),components=len(self.parts),rejected=self.bad,
                    assembled=n,scrap=self.scrap,finished=len(self.shipped),availability=a,
                    performance=p,quality=q,oee=a*p*q,planned=self.planned,run=self.run,
                    wip=sum(len(m.buffer) for m in self.makers.values()),
                    levels={k:len(m.buffer) for k,m in self.makers.items()},
                    capacity=self.capacity,events=list(self.events))
