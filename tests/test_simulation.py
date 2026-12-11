import time
from simulation.engine import SimulationEngine
def test_step_preserves_bounds():
 e=SimulationEngine(); e.step(); assert len(e.buffer)<=e.config['capacity']; assert e.produced>=1
def test_run_produce_consume_and_reset():
 e=SimulationEngine(); e.start(); time.sleep(.5); e.pause(); s=e.snapshot(); assert s['produced']>=1; assert s['produced']-s['consumed']==len(s['buffer']); e.reset(); assert e.snapshot()['threads_alive']==0 and not e.snapshot()['buffer']
def test_config_requires_pause():
 e=SimulationEngine(); e.start()
 try: e.configure({'capacity':4}); assert False
 except ValueError: pass
 e.pause(); s=e.configure({'capacity':4}); assert s['config']['capacity']==4
