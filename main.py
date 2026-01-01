from scheduler import DistributedTaskScheduler
import time
import random


def sample_task(task_name: str, duration: float, should_fail: bool = False):
    print(f"Executing {task_name}...")
    time.sleep(duration)
    
    if should_fail and random.random() < 0.5:
        raise Exception(f"{task_name} encountered an error")
    
    return f"{task_name} completed in {duration}s"


def compute_task(x: int, y: int):
    time.sleep(0.5)
    result = x * y + (x ** 2)
    return f"Computed: {result}"


def data_processing_task(data_size: int):
    time.sleep(1)
    processed = sum(range(data_size))
    return f"Processed {data_size} items: {processed}"


if __name__ == "__main__":
    scheduler = DistributedTaskScheduler(num_workers=3)
    scheduler.start()
    
    print("Adding tasks to scheduler...")
    print("-" * 50)
    
    scheduler.add_task(1, priority=5, func=sample_task, task_name="Low Priority Task", duration=0.5)
    scheduler.add_task(2, priority=1, func=sample_task, task_name="High Priority Task", duration=0.3)
    scheduler.add_task(3, priority=3, func=compute_task, x=10, y=20)
    scheduler.add_task(4, priority=2, func=data_processing_task, data_size=1000)
    scheduler.add_task(5, priority=4, func=sample_task, task_name="Medium Priority Task", duration=0.7)
    scheduler.add_task(6, priority=1, func=sample_task, task_name="Critical Task", duration=0.2, should_fail=True)
    scheduler.add_task(7, priority=6, func=compute_task, x=5, y=8)
    scheduler.add_task(8, priority=2, func=data_processing_task, data_size=500)
    
    print("Waiting for all tasks to complete...")
    print("-" * 50)
    
    scheduler.wait_completion()
    time.sleep(1)
    
    scheduler.stop()
    
    print("\n" + "=" * 50)
    print(f"Completed Tasks: {len(scheduler.completed_tasks)}")
    print(f"Failed Tasks: {len(scheduler.failed_tasks)}")
    print("=" * 50)
