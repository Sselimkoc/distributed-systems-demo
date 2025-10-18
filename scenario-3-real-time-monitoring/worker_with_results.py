import os
import redis
import time
import json
import sys

# Allow override via command line argument
if len(sys.argv) > 1:
    WORKER_NAME = sys.argv[1]
else:
    WORKER_NAME = os.getenv("WORKER_NAME", "default-worker")

# Redis connection with defaults
r = redis.Redis(host='localhost', port=6379, db=0)

print(f"[{WORKER_NAME}] Result-collecting worker started...")

while True:
    task = r.brpop('task_queue', timeout=0)
    
    if task:
        task_data = json.loads(task[1].decode('utf-8'))
        task_id = task_data['id']
        
        print(f"[{WORKER_NAME}] Processing: {task_id}")
        
        # Simulate processing
        time.sleep(2)
        
        # Save result
        result = {
            'task_id': task_id,

        # Worker name only from command line argument
        }
        
        r.lpush('results_queue', json.dumps(result))
        print(f"[{WORKER_NAME}] Completed and saved result: {task_id}")