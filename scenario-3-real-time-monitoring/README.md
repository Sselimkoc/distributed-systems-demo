# Scenario 3: Real-time Monitoring

This scenario demonstrates real-time monitoring and result collection in a distributed task system.

## What This Demonstrates

- **Result Collection**: Workers save processing results to a results queue
- **Real-time Monitoring**: Live monitoring of system performance
- **Task Metadata**: Rich task information for tracking and analysis
- **System Statistics**: Live queue lengths and processing metrics

## Components

- `worker_with_results.py`: Worker that processes tasks and saves results
- `monitor.py`: Real-time monitoring system
- `task_generator.py`: Creates tasks with rich metadata
- `config.env`: Environment configuration

## How to Run

### Prerequisites
1. Ensure Redis is running (use `docker-compose up -d` from project root)
2. Install dependencies: `pip install -r requirements.txt`

### Step-by-Step Execution

1. **Start the monitor** (in one terminal):
```cmd
cd scenario-3-real-time-monitoring
python monitor.py
```

**Note:** In each terminal, make sure to change to the relevant scenario directory (`scenario-3-real-time-monitoring`) before running the commands:
```cmd
cd scenario-3-real-time-monitoring
```

2. **Start workers** (in separate terminals):
```cmd
# Terminal 1
cd scenario-3-real-time-monitoring
python worker_with_results.py monitoring-worker-1

# Terminal 2
python worker_with_results.py monitoring-worker-2
```

3. **Start the task generator** (in another terminal):
```cmd
cd scenario-3-real-time-monitoring
python task_generator.py
```


## What to Observe

- Real-time monitoring of system status
- Task processing with result collection
- Live statistics (pending tasks, processed results)
- Rich task metadata (complexity, priority, timing)
- Result data structure with worker information

## Expected Output

**Monitor Output:**
```
Monitoring system started...
Listening for results... (Press Ctrl+C to stop)
NEW RESULT: monitoring-worker-1 -> monitored_task_0001
SYSTEM STATUS - Pending tasks: 3, Processed results: 1
NEW RESULT: monitoring-worker-2 -> monitored_task_0002
SYSTEM STATUS - Pending tasks: 2, Processed results: 2
```

**Worker Output:**
```
[monitoring-worker-1] Result-collecting worker started...
[monitoring-worker-1] Processing: monitored_task_0001
[monitoring-worker-1] Completed and saved result: monitored_task_0001
```

**Task Generator Output:**
```
Monitoring Task Generator Started
Sent: monitored_task_0001 (data_processing) - high complexity
Sent: monitored_task_0002 (image_processing) - medium complexity
```

## Key Concepts Demonstrated

1. **Result Persistence**: Results are stored in Redis for later analysis
2. **Real-time Monitoring**: Live system status and performance metrics
3. **Rich Metadata**: Tasks include complexity, priority, timing information
4. **System Observability**: Complete visibility into task processing pipeline

## Experiment Ideas

- Monitor system performance under different loads
- Analyze result data structure and timing
- Test with different task complexities
- Observe how monitoring handles multiple workers
- Check Redis queues: `redis-cli llen task_queue` and `redis-cli llen results_queue`
- Examine result data: `redis-cli lrange results_queue 0 -1`
