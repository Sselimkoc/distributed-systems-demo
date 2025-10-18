# Scenario 4: Fault Tolerance

This scenario demonstrates how a distributed system handles worker failures and implements fault tolerance mechanisms.

## What This Demonstrates

- **Fault Simulation**: Workers randomly fail during task processing
- **Task Retry**: Failed tasks are returned to the queue for retry
- **Fault Recovery**: System continues operating despite worker failures
- **Retry Logic**: Tasks can be retried multiple times

## Components

- `worker_fault.py`: Worker that simulates failures (20% failure rate)
- `task_generator.py`: Creates tasks with retry metadata
- `config.env`: Environment configuration

## How to Run

### Prerequisites
1. Ensure Redis is running (use `docker-compose up -d` from project root)
2. Install dependencies: `pip install -r requirements.txt`

### Step-by-Step Execution

1. **Start fault-tolerant workers** (in separate terminals):
```cmd
# Terminal 1
cd scenario-4-fault-tolerance
python worker_fault.py faulty-worker-1

# Terminal 2
python worker_fault.py faulty-worker-2

# Terminal 3
python worker_fault.py faulty-worker-3
```

**Note:** In each terminal, make sure to change to the relevant scenario directory (`scenario-4-fault-tolerance`) before running the commands:
```cmd
cd scenario-4-fault-tolerance
```

2. **Start the task generator** (in another terminal):
```cmd
cd scenario-4-fault-tolerance
python task_generator.py
```


## What to Observe

- Workers will randomly fail during task processing (20% chance)
- Failed tasks are returned to the queue for retry
- Other workers can pick up failed tasks
- System continues operating despite individual worker failures
- Task retry attempts and eventual success

## Expected Output

**Worker Output (Success):**
```
[faulty-worker-1] Processing: critical_data_processing_fault_test_0001
[faulty-worker-1] Success: critical_data_processing_fault_test_0001
```

**Worker Output (Failure):**
```
[faulty-worker-1] FAILURE! Task failed: critical_data_processing_fault_test_0002
[faulty-worker-1] Returning task to queue for retry...
```

**Task Generator Output:**
```
Fault Tolerance Task Generator Started
Sent: critical_data_processing_fault_test_0001 (with retry metadata)
Watch the workers - some tasks will fail and retry!
```

## Key Concepts Demonstrated

1. **Fault Simulation**: Random failures simulate real-world conditions
2. **Task Retry**: Failed tasks are returned to queue for another attempt
3. **Fault Isolation**: One worker's failure doesn't affect others
4. **System Resilience**: Overall system continues operating despite failures
5. **Retry Logic**: Tasks can be retried until successful

## Experiment Ideas

- Observe failure patterns and retry behavior
- Stop a worker and see how tasks are redistributed
- Monitor queue length during failures: `redis-cli llen task_queue`
- Test with different numbers of workers
- Observe how retry attempts affect system performance
- Check task retry metadata in the queue

## Advanced Experiments

- Modify failure rate in `worker_fault.py` (change `0.2` to different values)
- Add retry count tracking to prevent infinite retries
- Implement exponential backoff for retries
- Add dead letter queue for permanently failed tasks
