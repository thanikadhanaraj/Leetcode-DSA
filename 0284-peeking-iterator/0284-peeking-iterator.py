class PeekingIterator:
    def __init__(self, iterator):
        self.iterator = iterator
        self.buffer = self.iterator.next() if self.iterator.hasNext() else None

    def peek(self) -> int:
        return self.buffer

    def next(self) -> int:
        current = self.buffer
        self.buffer = self.iterator.next() if self.iterator.hasNext() else None
        return current

    def hasNext(self) -> bool:
        return self.buffer is not None
