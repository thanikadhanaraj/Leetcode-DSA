from collections import OrderedDict

class LRUCache:
    def __init__(self, cap: int):
        self.cap, self.store = cap, OrderedDict()

    def get(self, k: int) -> int:
        if k not in self.store: return -1
        self.store.move_to_end(k)
        return self.store[k]

    def put(self, k: int, val: int) -> None:
        self.store[k] = val
        self.store.move_to_end(k)
        if len(self.store) > self.cap: self.store.popitem(last=False)
