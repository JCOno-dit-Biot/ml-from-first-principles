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


class PriorityQueue():

    def __init__(self):
        # init empty MinHeap
        self._heap = MinHeap[PriorityEntry]()
        self._next_sequence = 0

    def push(self, task, priority):
        task = PriorityEntry(
            task= task,
            priority=priority,
            sequence=self._next_sequence
        )
        self._heap.push(task)
        self._next_sequence += 1 #increment sequence

    def pop(self):
        # never decrement the sequence otherwise it could create ties
        return self._heap.pop().task
    



def main():

    queue = PriorityQueue()

    queue.push("Send email", priority=2)
    queue.push("Process payment", priority=1)
    queue.push("Generate report", priority=2)

    print(queue.pop())
    print(queue.pop())
    print(queue.pop())


if __name__ == "__main__":
    main()



    