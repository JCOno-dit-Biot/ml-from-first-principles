from typing import Generic, TypeVar

K = TypeVar("K")
V = TypeVar("V")

LOAD_RATIO_THRESHOLD = 0.75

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

        # first search the table and update if key exists
        i = hash(key) % self._capacity
        for idx, item in enumerate(self._data[i]):
            if item[0] == key:
                self._data[i][idx] = (key, value)
                return

        # check load factor and resize if needed
        if (self._size + 1) / self._capacity > LOAD_RATIO_THRESHOLD:
            self._resize()
            i = hash(key) % self._capacity

        # append new item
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
        for idx, item in enumerate(bucket):
            if item[0] == key:
                bucket.pop(idx)
                self._size -= 1
                return

        raise KeyError("Key does not exists")

    def contains(self, key: K) -> bool:
        try:
            self.get(key)
            return True
        except KeyError:
            return False

    def _resize(self):
        temp = self._data
        self._data = [[] for _ in range(2 * self._capacity)]
        self._size = 0
        self._capacity = 2 * self._capacity
        for bucket in temp:
            for item in bucket:
                self.put(item[0], item[1])


def main():

    table = HashTable[str, int]()

    table.put("alice", 20)
    table.put("alice", 50)

    list_tuple = [("key1", 1)]
    print(table.get("alice"))

    print(hash(1))


if __name__ == "__main__":
    main()
