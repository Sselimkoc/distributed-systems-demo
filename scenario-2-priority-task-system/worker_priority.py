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

print(f"[{WORKER_NAME}] Priority worker started...")

while True:
    # Check urgent queue first, then normal queue
    task = r.brpop(['urgent_queue', 'normal_queue'], timeout=0)
    
    if task:
        queue_name = task[0].decode('utf-8')
        task_name = task[1].decode('utf-8')
        
        print(f"[{WORKER_NAME}] Processing from {queue_name}: {task_name}")
        
        if 'URGENT' in task_name:
            print(f"[{WORKER_NAME}] URGENT task - processing quickly...")
            time.sleep(1)  # Faster processing for urgent tasks
        else:
            time.sleep(2)  # Standard processing for normal tasks
        print(f"[{WORKER_NAME}] Completed: {task_name}")