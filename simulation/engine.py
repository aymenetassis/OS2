import threading, time, random
from collections import deque
from .models import WorkerState
from .synchronization import CountingSemaphore

class SimulationEngine:
    def __init__(self):
        self._lock=threading.RLock(); self._pause_gate=threading.Event(); self._stop=threading.Event()
        self._workers=[]; self._threads=[]; self._events=deque(maxlen=180); self._seq=0
        self.config={'producers':3,'consumers':2,'capacity':8,'producer_delay':0.35,'consumer_delay':0.55}
        self.status='idle'; self.buffer=deque(); self.produced=0; self.consumed=0
        self._build_sync(); self._log('system','Simulation initialized')
    def _build_sync(self):
        self.empty=CountingSemaphore(self.config['capacity']); self.full=CountingSemaphore(0); self.mutex=threading.Lock()
    def _log(self,kind,message,worker=None):
        with self._lock: self._events.appendleft({'time':time.strftime('%H:%M:%S'),'kind':kind,'message':message,'worker':worker})
    def events(self):
        with self._lock: return list(self._events)
    def _set_worker(self, role, wid, **kwargs):
        with self._lock:
            for w in self._workers:
                if w.role==role and w.id==wid: 
                    for k,v in kwargs.items(): setattr(w,k,v)
                    return
    def _worker(self, role, wid):
        delay_key='producer_delay' if role=='producer' else 'consumer_delay'
        while not self._stop.is_set():
            if not self._pause_gate.wait(0.1):
                self._set_worker(role,wid,state='idle',activity='Paused'); continue
            sem=self.empty if role=='producer' else self.full
            waitmsg='Waiting for an empty slot' if role=='producer' else 'Waiting for an available item'
            self._set_worker(role,wid,state='waiting',activity=waitmsg); self._log('wait',f'{role.title()} {wid} blocked: {waitmsg}',f'{role}-{wid}')
            if not sem.acquire(timeout=.2): continue
            if self._stop.is_set(): sem.release(); break
            self._set_worker(role,wid,state='running',activity='Entering critical section'); self._log('lock',f'{role.title()} {wid} acquired semaphore',f'{role}-{wid}')
            with self.mutex:
                self._set_worker(role,wid,activity='Inside critical section')
                time.sleep(min(.04, self.config[delay_key]/5))
                with self._lock:
                    if role=='producer':
                        self._seq+=1; item=f'P{wid}-{self._seq:03d}'; self.buffer.append(item); self.produced+=1; msg=f'Producer {wid} inserted {item}'
                    else:
                        item=self.buffer.popleft() if self.buffer else None
                        if item: self.consumed+=1
                        msg=f'Consumer {wid} removed {item or "nothing"}'
                    for w in self._workers:
                        if w.role==role and w.id==wid: w.operations+=1; w.last_item=item
                self._log('operation',msg,f'{role}-{wid}')
            (self.full if role=='producer' else self.empty).release(); self._set_worker(role,wid,state='idle',activity='Ready')
            time.sleep(self.config[delay_key])
    def _launch(self):
        self._stop.clear(); self._pause_gate.set(); self._threads=[]
        for w in self._workers:
            t=threading.Thread(target=self._worker,args=(w.role,w.id),daemon=True,name=f'{w.role}-{w.id}'); t.start(); self._threads.append(t)
    def start(self):
        with self._lock:
            if self.status=='running': return
            if not self._workers: self._workers=[WorkerState(i,'producer') for i in range(1,self.config['producers']+1)]+[WorkerState(i,'consumer') for i in range(1,self.config['consumers']+1)]
            self.status='running'; self._log('system','Simulation started')
            if not any(t.is_alive() for t in self._threads): self._launch()
    def pause(self):
        self._pause_gate.clear(); self.status='paused'; self._log('system','Simulation paused')
    def resume(self):
        if not self._workers: self.start(); return
        self.status='running'; self._pause_gate.set(); self._log('system','Simulation resumed')
    def step(self):
        if self.status=='running': raise ValueError('Pause the simulation before stepping.')
        if not self._workers: self._workers=[WorkerState(i,'producer') for i in range(1,self.config['producers']+1)]+[WorkerState(i,'consumer') for i in range(1,self.config['consumers']+1)]
        # deterministic single operation, preserving semaphore invariants
        if len(self.buffer)<self.config['capacity']:
            self.empty.acquire(); self._seq+=1; item=f'STEP-{self._seq:03d}'; self.buffer.append(item); self.produced+=1; self.full.release(); self._log('operation',f'Step inserted {item}','step')
        if len(self.buffer)>max(1,self.config['capacity']//2) and self.consumed<self.produced:
            self.full.acquire(); item=self.buffer.popleft(); self.consumed+=1; self.empty.release(); self._log('operation',f'Step removed {item}','step')
        self.status='paused'
    def configure(self,payload):
        with self._lock:
            if self.status=='running': raise ValueError('Pause or reset before changing configuration.')
            vals={k:int(payload[k]) if k in ('producers','consumers','capacity') else float(payload[k]) for k in payload if k in self.config}
            merged={**self.config,**vals}
            if not (1<=merged['producers']<=8 and 1<=merged['consumers']<=8 and 2<=merged['capacity']<=16 and .05<=merged['producer_delay']<=3 and .05<=merged['consumer_delay']<=3): raise ValueError('Configuration is outside the allowed range.')
            self.config=merged; self.reset(); self._log('system','Configuration updated'); return self.snapshot()
    def reset(self):
        self._stop.set(); self._pause_gate.set()
        for t in self._threads:
            if t.is_alive(): t.join(timeout=.4)
        with self._lock:
            self._threads=[]; self._workers=[]; self.buffer.clear(); self.produced=0; self.consumed=0; self._seq=0; self.status='idle'; self._build_sync(); self._log('system','Simulation reset')
    def snapshot(self):
        with self._lock:
            workers=[w.to_dict() for w in self._workers]; active=sum(w['state']=='running' for w in workers); waiting=sum(w['state']=='waiting' for w in workers)
            mutex_available=self.mutex.acquire(blocking=False)
            if mutex_available: self.mutex.release()
            return {'status':self.status,'config':dict(self.config),'buffer':list(self.buffer),'produced':self.produced,'consumed':self.consumed,'workers':workers,'stats':{'active':active,'waiting':waiting,'buffer_occupancy':len(self.buffer)},'sync':{'empty':self.empty.value,'full':self.full.value,'mutex':'available' if mutex_available else 'locked','critical_section':'idle'},'threads_alive':sum(t.is_alive() for t in self._threads)}
