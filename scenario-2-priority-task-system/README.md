# Scenario 2: Priority Task System

This scenario demonstrates how to handle different priority levels in a distributed task queue system.

## What This Demonstrates

- **Priority Queues**: Separate queues for urgent and normal tasks
- **Priority Processing**: Urgent tasks are processed before normal tasks
- **Queue Selection**: Workers check urgent queue first, then normal queue
- **Different Processing Times**: Urgent tasks get faster processing

## Components

- `worker_priority.py`: Worker that processes both urgent and normal tasks
- `task_generator.py`: Creates tasks with different priority levels
- `config.env`: Environment configuration

## How to Run

### Prerequisites
1. Ensure Redis is running (use `docker-compose up -d` from project root)
2. Install dependencies: `pip install -r requirements.txt`

### Step-by-Step Execution

1. **Start priority workers** (in separate terminals):
```cmd
# Terminal 1
cd scenario-2-priority-task-system
python worker_priority.py priority-worker-1

# Terminal 2
python worker_priority.py priority-worker-2
```

**Note:** In each terminal, make sure to change to the relevant scenario directory (`scenario-2-priority-task-system`) before running the commands:
```cmd
cd scenario-2-priority-task-system
```

2. **Start the task generator** (in another terminal):
```cmd
cd scenario-2-priority-task-system
python task_generator.py
```


## What to Observe

- Urgent tasks (🔴) are processed before normal tasks (🟡)
- Urgent tasks get faster processing (1 second vs 2 seconds)
- Workers always check urgent queue first
- Normal tasks wait when urgent tasks are available
- Task distribution between workers

## Expected Output

**Worker Output:**
```
[priority-worker-1] Priority worker started...
[priority-worker-1] Processing from urgent_queue: URGENT_payment_processing_urgent_0001
[priority-worker-1] URGENT task - processing quickly...
[priority-worker-1] Completed: URGENT_payment_processing_urgent_0001
[priority-worker-1] Processing from normal_queue: data_backup_normal_0001
[priority-worker-1] Completed: data_backup_normal_0001
```

**Task Generator Output:**
```
Priority Task Generator Started
URGENT Sent: URGENT_payment_processing_urgent_0001 -> urgent_queue
NORMAL Sent: data_backup_normal_0001 -> normal_queue
```

## Key Concepts Demonstrated

1. **Priority Queues**: Separate Redis lists for different priority levels
2. **Queue Selection**: `brpop(['urgent_queue', 'normal_queue'])` checks urgent first
3. **Processing Differentiation**: Different processing times based on priority
4. **Load Balancing**: Multiple workers can handle both queue types

## Experiment Ideas

- Send only urgent tasks and observe processing speed
- Send only normal tasks and see they get processed normally
- Mix urgent and normal tasks to see priority handling
- Monitor both queues: `redis-cli llen urgent_queue` and `redis-cli llen normal_queue`
- Add more workers and observe load distribution
