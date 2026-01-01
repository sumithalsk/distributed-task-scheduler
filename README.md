# Distributed Task Scheduler

A simple priority-based task scheduler that executes tasks concurrently using worker threads.
The scheduler supports retry handling for failed tasks and ensures higher-priority tasks are executed first.

## Features
- Priority queue-based task scheduling
- Concurrent task execution using worker threads
- Automatic retry for failed tasks
- Thread-safe task management

## Tech Stack
- Python
- threading
- heapq (priority queue)

## How It Works
Tasks are submitted with a priority and executed by background worker threads.
If a task fails, it is retried up to a fixed number of attempts.

## How to Run
```bash
python main.py
```

## Project Structure
```
distributed-task-scheduler/
├── scheduler.py       # Core scheduler implementation
├── main.py           # Example usage
├── requirements.txt  # Dependencies
└── README.md        # Documentation
```

## Usage Example
```python
from scheduler import DistributedTaskScheduler

def my_task(x, y):
    return x + y

scheduler = DistributedTaskScheduler(num_workers=3)
scheduler.start()

scheduler.add_task(task_id=1, priority=1, func=my_task, x=10, y=20)

scheduler.wait_completion()
scheduler.stop()
```