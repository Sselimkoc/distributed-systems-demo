import redis
import json
import time

# Redis connection with defaults
r = redis.Redis(host='localhost', port=6379, db=0)

print("Monitoring system started...")
print("Listening for results... (Press Ctrl+C to stop)")

try:
    while True:
        # Check for new results
        result = r.brpop('results_queue', timeout=5)
        
        if result:
            result_data = json.loads(result[1].decode('utf-8'))
            print(f"NEW RESULT: {result_data['worker']} -> {result_data['task_id']}")
            
        # Show system statistics
        task_count = r.llen('task_queue')
        result_count = r.llen('results_queue')
        
        print(f"SYSTEM STATUS - Pending tasks: {task_count}, Processed results: {result_count}")
        time.sleep(2)
        
except KeyboardInterrupt:
    print("Monitoring stopped.")