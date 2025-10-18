# Scenario 1: Basic Load Distribution

This scenario demonstrates the fundamental concept of distributed task processing using a simple task queue.

## What This Demonstrates

- **Load Distribution**: Tasks are distributed across multiple worker processes
- **Queue-based Communication**: Redis acts as a message broker
- **Horizontal Scaling**: Easy to add more workers to handle increased load
- **Asynchronous Processing**: Non-blocking task execution

## Components

- `worker_basic.py`: Worker process that consumes tasks from the queue
- `task_generator.py`: Script that creates and sends tasks to the queue
- `config.env`: Environment configuration

## How to Run

### Prerequisites
1. Ensure Redis is running (use `docker-compose up -d` from project root)
2. Install dependencies: `pip install -r requirements.txt`

### Step-by-Step Execution

1. **Start multiple workers** (in separate terminals):
```cmd
# Terminal 1
cd scenario-1-basic-load-distribution
python worker_basic.py worker-1

# Terminal 2  
python worker_basic.py worker-2

# Terminal 3
python worker_basic.py worker-3
```

**Note:** In each terminal, make sure to change to the relevant scenario directory (`scenario-1-basic-load-distribution`) before running the commands:
```cmd
cd scenario-1-basic-load-distribution
```

2. **Start the task generator** (in another terminal):
```cmd
cd scenario-1-basic-load-distribution
python task_generator.py
```

## What to Observe

- Tasks are distributed among available workers
- Each worker processes tasks independently
- You can add/remove workers dynamically
- Tasks are processed in FIFO order
- Workers block when no tasks are available

## Expected Output

**Worker Output:**
```
[basic-worker-1] Started. Waiting for tasks...
[basic-worker-1] Processing: data_processing_task_0001
[basic-worker-1] Completed: data_processing_task_0001
```

**Task Generator Output:**
```
Task Generator Started
Sending tasks to basic queue...
Sent: data_processing_task_0001
Sent: image_resize_task_0002
```

## Key Concepts Demonstrated

1. **Message Queuing**: Tasks are stored in Redis and consumed by workers
2. **Worker Pool**: Multiple workers can process tasks concurrently
3. **Load Balancing**: Redis automatically distributes tasks to available workers
4. **Fault Isolation**: If one worker fails, others continue processing

## Experiment Ideas

- Add more workers and observe load distribution
- Stop a worker and see how tasks are redistributed
- Monitor Redis queue length: `redis-cli llen task_queue`
- Check task processing order and timing
