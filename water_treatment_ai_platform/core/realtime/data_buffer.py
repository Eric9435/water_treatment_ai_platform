from collections import deque
from threading import Lock

class DataBuffer:
    def __init__(self, maxlen=500):
        self.buffer = deque(maxlen=maxlen)
        self.lock = Lock()

    def add(self, record: dict):
        with self.lock:
            self.buffer.append(record)

    def get_all(self):
        with self.lock:
            return list(self.buffer)


global_buffer = DataBuffer()
