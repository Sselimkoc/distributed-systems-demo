import redis
import time
import sys

# Worker name only from command line argument
if len(sys.argv) > 1:
    WORKER_NAME = sys.argv[1]
else:
    print("Worker name must be provided as a command line argument.")
    sys.exit(1)

# Redis connection with defaults
r = redis.Redis(host='localhost', port=6379, db=0)

print(f"[{WORKER_NAME}] Started. Waiting for tasks...")

while True:
    # Wait for tasks (blocks until task available)
    task = r.brpop('task_queue', timeout=0)
    
    if task:
        task_name = task[1].decode('utf-8')
        print(f"[{WORKER_NAME}] Processing: {task_name}")
        
        # Simulate work
        time.sleep(2)
        
        print(f"[{WORKER_NAME}] Completed: {task_name}")