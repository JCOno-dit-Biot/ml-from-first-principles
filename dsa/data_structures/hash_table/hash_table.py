from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")

class HashTable(Generic[K, V]):

    def __init__(self, capacity: int = 8):

        if capacity < 1:
            raise ValueError("Capacity must be positive")

        self._capacity = capacity
        self._data = [[] for _ in range(capacity)]
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def _is_bucket_empty(self, idx: int) -> bool:
        return len(self._data[idx]) == 0
    
    def put(self, key: K, value: V) -> None:
        i = hash(key) % self._capacity
        
        for idx, item in enumerate(self._data[i]):
            if item[0] == key:
                self._data[i][idx] = (key, value)
                return
        self._data[i].append((key, value))
        self._size += 1

    def get(self, key: K) -> V:
        bucket = self._data[hash(key) % self._capacity]
        for item in bucket:
            if item[0] == key:
                return item[1]

        raise KeyError("Key does not exists")

    def delete(self, key: K):
        bucket = self._data[hash(key) % self._capacity]
        if bucket is not None:
            for item in bucket:
                if item[0] == key:
                    bucket.remove(item)
                    self._size -= 1
                    return
        
        raise KeyError("Key does not exists")



def main():

    table = HashTable[str, int]()

    table.put("alice", 20)
    table.put("alice", 50)

    list_tuple =[("key1", 1)]
    print(table.get("alice"))

    print(hash(1))

if __name__ == "__main__":
    main()