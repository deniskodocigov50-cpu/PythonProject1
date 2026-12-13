import queue
import threading
import time
class ThreadPool:
    def __init__(self, max_threads):
        self.max_Threads = max_threads
        self.task_queue = queue.Queue()
        self.running_threads = 0

    def add_task(self, task_func, *args):
        self.task_queue.put((task_func, args))
        self._try_run_task()

    def _worker(self):
        task_funk, args = self.task_queue.get()
        task_funk(*args)
        self.task_queue.task_done()
        with threading.Lock():
            self.running_threads -= 1
        self._try_run_task()
    def _try_run_task(self):
        if self.running_threads < self.max_Threads:
            with threading.Lock():
                self.running_threads += 1
            threading.Thread(target=self._worker)

def process_task(task_id):
    print(f"Processing task {task_id}")
    time.sleep(1)
    print(f"Finished processing task {task_id}")

pool = ThreadPool(max_threads=3)

for i in range(10):
    pool.add_task(process_task, i)