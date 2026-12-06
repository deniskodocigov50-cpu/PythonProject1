from collections import deque
class TaskQueue:
    def __init__(self, max_len):
        self.queue = deque(maxlen=max_len)
    def add_task(self, task):
        self.queue.append(task)
    def get_task(self):
        return list(self.queue)

tq = TaskQueue(10)
tq.add_task(1)
tq.add_task("Помыть пол")
tq.add_task(3)
print(tq.get_task())