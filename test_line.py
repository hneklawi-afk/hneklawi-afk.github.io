import unittest, json, os
from pathlib import Path
from unittest.mock import patch
from line import ProductionLine, DEFECTS, PackagingStation, Headset, Component
from server import TelemetryWriter

class Tests(unittest.TestCase):
    def make(self, steps=1, **options):
        m = ProductionLine(**options)
        m.command('start')
        for _ in range(steps):
            m.tick()
        return m

    def test_completion_and_serials(self):
        m = self.make(500,target=100)
        self.assertEqual(len(m.shipped),100)
        self.assertEqual(m.state,'Standby')
        self.assertEqual(len({x.serial for x in m.parts+m.headsets}),len(m.parts+m.headsets))
        self.assertTrue(all(PackagingStation.accepts(b) for b in m.shipped))
        self.assertEqual(len({p.serial for b in m.headsets for p in b.parts}),4*len(m.headsets))

    def test_missing_component_capacity_watchdog(self):
        m = self.make(120,rates={'Drivers':1},capacity=2)
        self.assertEqual(len(m.headsets),0)
        self.assertEqual(m.run,100)
        self.assertTrue(m.alarm)
        self.assertEqual(m.snapshot()['levels'],dict(Band=2,Drivers=0,Cups=2,Board=2))
        self.assertTrue(all(p.reason in DEFECTS['Drivers'] for p in m.parts if p.kind=='Drivers'))

    def test_final_rejection(self):
        m = self.make(80,assembly=1)
        self.assertGreater(m.scrap,0)
        self.assertFalse(m.shipped)
        self.assertTrue(all(b.reason for b in m.headsets))
        parts = tuple(Component(k,k,'dent' if k=='Band' else '') for k in DEFECTS)
        for group in [parts,parts[:-1]]:
            self.assertFalse(PackagingStation.accepts(Headset('B',group,'')))

    def test_stop_fault_recovery(self):
        m = self.make(10)
        before = len(m.parts)
        m.command('stop')
        m.tick()
        m.command('fault')
        for command in ['stop','start','reset']:
            with self.assertRaises(ValueError):
                m.command(command)
        m.tick()
        m.command('clear')
        m.tick()
        self.assertEqual(len(m.parts),before)
        m.command('start')
        m.tick()
        self.assertGreater(len(m.parts),before)

    def test_oee(self):
        m = self.make(4,rates=dict.fromkeys(DEFECTS,0),assembly=0)
        m.command('stop')
        m.tick()
        self.assertAlmostEqual(m.snapshot()['oee'],.8)
        m = self.make(50,assembly=.4)
        self.assertAlmostEqual(m.snapshot()['oee'],len(m.shipped)/m.planned)

    def test_repeatability(self):
        a,b = self.make(70),self.make(70)
        self.assertEqual(a.headsets,b.headsets)
        self.assertEqual(a.parts,b.parts)
        self.assertNotEqual(a.batch,b.batch)

    def test_limits(self):
        for opts in [dict(target=0),dict(capacity=0),dict(assembly=2),dict(rates={'Drivers':-1})]:
            with self.assertRaises(ValueError):
                ProductionLine(**opts)

    def test_config(self):
        files = [Path('compose.yaml'),*Path('monitoring').rglob('*.yaml'),Path('monitoring/headset.json')]
        db,_,_,dash = [json.loads(p.read_text()) for p in files]
        self.assertEqual(set(db['services']),{'grafana','influxdb'})
        self.assertEqual(len(dash['panels']),7)
        for field in TelemetryWriter.fields:
            self.assertIn('"'+field+'"',' '.join(p['targets'][0]['query'] for p in dash['panels']))

    @patch.dict(os.environ,INFLUX_TOKEN='test-only',INFLUX_ORG='lab',INFLUX_BUCKET='factory')
    @patch('server.urlopen')
    def test_mock_write(self,send):
        send.return_value.__enter__.return_value.status = 204
        TelemetryWriter().write(self.make().snapshot(),123)
        request = send.call_args.args[0]
        self.assertIn('bucket=factory',request.full_url)
        self.assertTrue(request.data.endswith(b' 123'))
        for k in TelemetryWriter.fields:
            self.assertIn((k+'=').encode(),request.data)

if __name__ == '__main__':
    unittest.main()
