#!/usr/bin/env python3
"""
Task Generator for Real-time Monitoring Scenario
Creates tasks with metadata for monitoring and result tracking
"""

import redis
import time
import random
import json

# Redis connection with defaults
r = redis.Redis(host='localhost', port=6379, db=0)

def generate_monitored_tasks():
    """Generate tasks with full metadata for monitoring"""
    task_types = [
        {"name": "data_processing", "complexity": "high", "expected_time": 5},
        {"name": "image_processing", "complexity": "medium", "expected_time": 3},
        {"name": "email_sending", "complexity": "low", "expected_time": 1},
        {"name": "report_generation", "complexity": "high", "expected_time": 8},
        {"name": "data_validation", "complexity": "medium", "expected_time": 2},
        {"name": "file_upload", "complexity": "low", "expected_time": 1},
        {"name": "user_notification", "complexity": "low", "expected_time": 1},
        {"name": "system_backup", "complexity": "high", "expected_time": 10}
    ]
    
    print("Monitoring Task Generator Started")
    print("Sending tasks with metadata for monitoring...")
    print("Press Ctrl+C to stop\n")
    
    task_count = 0
    
    try:
        while True:
            # Select random task type
            task_info = random.choice(task_types)
            task_id = f"monitored_task_{task_count:04d}"
            
            # Create task with metadata
            task_data = {
                "id": task_id,
                "type": task_info["name"],
                "complexity": task_info["complexity"],
                "expected_time": task_info["expected_time"],
                "created_at": time.time(),
                "priority": random.choice(["low", "medium", "high"]),
                "source": "task_generator",
                "metadata": {
                    "user_id": random.randint(1000, 9999),
                    "session_id": f"session_{random.randint(100, 999)}",
                    "request_id": f"req_{random.randint(10000, 99999)}"
                }
            }
            
            # Send to queue
            r.lpush('task_queue', json.dumps(task_data))
            task_count += 1
            
            print(f"Sent: {task_id} ({task_info['name']}) - {task_info['complexity']} complexity")
            
            # Random delay between tasks (2-5 seconds)
            time.sleep(random.uniform(2, 5))
            
    except KeyboardInterrupt:
        print(f"\nTask generation stopped. Total tasks sent: {task_count}")

if __name__ == "__main__":
    generate_monitored_tasks()
