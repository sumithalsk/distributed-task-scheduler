import threading
import heapq
import time
from typing import Callable, Any, List, Tuple
import random


class Task:
    def __init__(self, task_id: int, priority: int, func: Callable, *args, **kwargs):
        self.task_id = task_id
        self.priority = priority
        self.func = func
        self.args = args
        self.kwargs = kwargs
        self.attempts = 0
        self.max_retries = 3
        
    def __lt__(self, other):
        return self.priority < other.priority
    
    def execute(self):
        try:
            result = self.func(*self.args, **self.kwargs)
            return True, result
        except Exception as e:
            return False, str(e)


class DistributedTaskScheduler:
    def __init__(self, num_workers: int = 4):
        self.task_queue = []
        self.lock = threading.Lock()
        self.condition = threading.Condition(self.lock)
        self.workers = []
        self.num_workers = num_workers
        self.running = False
        self.completed_tasks = []
        self.failed_tasks = []
        
    def add_task(self, task_id: int, priority: int, func: Callable, *args, **kwargs):
        with self.lock:
            task = Task(task_id, priority, func, *args, **kwargs)
            heapq.heappush(self.task_queue, task)
            self.condition.notify()
    
    def worker(self):
        while self.running:
            with self.condition:
                while not self.task_queue and self.running:
                    self.condition.wait()
                
                if not self.running:
                    break
                    
                if self.task_queue:
                    task = heapq.heappop(self.task_queue)
                else:
                    continue
            
            success, result = task.execute()
            
            with self.lock:
                if success:
                    self.completed_tasks.append((task.task_id, result))
                    print(f"Task {task.task_id} completed successfully")
                else:
                    task.attempts += 1
                    if task.attempts < task.max_retries:
                        print(f"Task {task.task_id} failed. Retry {task.attempts}/{task.max_retries}")
                        heapq.heappush(self.task_queue, task)
                        self.condition.notify()
                    else:
                        self.failed_tasks.append((task.task_id, result))
                        print(f"Task {task.task_id} failed after {task.max_retries} attempts")
    
    def start(self):
        self.running = True
        for i in range(self.num_workers):
            worker_thread = threading.Thread(target=self.worker, daemon=True)
            worker_thread.start()
            self.workers.append(worker_thread)
    
    def stop(self):
        with self.condition:
            self.running = False
            self.condition.notify_all()
        
        for worker in self.workers:
            worker.join()
    
    def wait_completion(self):
        while True:
            with self.lock:
                if not self.task_queue:
                    break
            time.sleep(0.1)
