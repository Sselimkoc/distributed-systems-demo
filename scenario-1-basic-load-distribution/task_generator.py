"""
Task Generator for Basic Load Distribution Scenario
Creates and sends tasks to the basic task queue
"""

import redis
import time
import random

# Redis connection with defaults
r = redis.Redis(host='localhost', port=6379, db=0)

def generate_tasks():
    """Generate and send tasks to the queue"""
    task_types = [
        "data_processing",
        "image_resize", 
        "email_send",
        "report_generation",
        "data_validation",
        "file_upload",
        "user_notification",
        "system_backup"
    ]
    
    print("Task Generator Started")
    print("Sending tasks to basic queue...")
    print("Press Ctrl+C to stop\n")
    
    task_count = 0
    
    try:
        while True:
            # Generate random task
            task_type = random.choice(task_types)
            task_id = f"task_{task_count:04d}"
            task_name = f"{task_type}_{task_id}"
            
            # Send to queue
            r.lpush('task_queue', task_name)
            task_count += 1
            
            print(f"Sent: {task_name}")
            
            # Random delay between tasks (1-3 seconds)
            time.sleep(random.uniform(1, 3))
            
    except KeyboardInterrupt:
        print(f"\nTask generation stopped. Total tasks sent: {task_count}")

if __name__ == "__main__":
    generate_tasks()
