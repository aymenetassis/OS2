from dataclasses import dataclass, asdict
from typing import Optional
@dataclass
class WorkerState:
    id: int
    role: str
    state: str='idle'
    activity: str='Ready'
    last_item: Optional[str]=None
    operations: int=0
    def to_dict(self): return asdict(self)
