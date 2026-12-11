import threading
class CountingSemaphore:
    def __init__(self, value): self._sem=threading.Semaphore(value); self._value=value; self._lock=threading.Lock()
    def acquire(self, timeout=None):
        got=self._sem.acquire(timeout=timeout) if timeout is not None else self._sem.acquire()
        if got:
            with self._lock: self._value-=1
        return got
    def release(self):
        with self._lock: self._value+=1
        self._sem.release()
    @property
    def value(self):
        with self._lock: return self._value
