from dsa.data_structures.heap.heap import MinHeap
from dataclasses import dataclass

### Note: when using data class, specify (order=True) would create comparison operatot
@dataclass
class PriorityEntry:
    task: str # to exclude the task from comparion set field(compare = False)
    priority: int 
    sequence: int # insert order

    def __eq__(self, other):
        if not isinstance(other, PriorityEntry):
            return NotImplemented
        return (self.priority, self.sequence) == (other.priority, other.sequence)

    def __gt__(self, other):
        if not isinstance(other, PriorityEntry):
             return NotImplemented
        return (self.priority, self.sequence) > (other.priority, other.sequence)

    def __lt__(self, other):
        if not isinstance(other, PriorityEntry):
            return NotImplemented
        return (self.priority, self.sequence) < (other.priority, other.sequence)