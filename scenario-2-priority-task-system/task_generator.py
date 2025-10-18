#!/usr/bin/env python3
"""
Task Generator for Priority Task System Scenario
Creates and sends tasks to both urgent and normal queues
"""

import redis
import time
import random

# Redis connection with defaults
r = redis.Redis(host='localhost', port=6379, db=0)

def generate_priority_tasks():
    """Generate and send tasks to priority queues"""
    normal_tasks = [
        "data_backup",
        "report_generation", 
        "user_analytics",
        "system_maintenance",
        "log_analysis",
        "performance_metrics"
    ]
    
    urgent_tasks = [
        "URGENT_payment_processing",
        "URGENT_security_alert",
        "URGENT_system_crash",
        "URGENT_user_complaint",
        "URGENT_database_error",
        "URGENT_api_timeout"
    ]
    
    print("Priority Task Generator Started")
    print("Sending tasks to priority queues...")
    print("Press Ctrl+C to stop\n")
    
    normal_count = 0
    urgent_count = 0
    
    try:
        while True:
            # 70% chance for normal task, 30% for urgent
            if random.random() < 0.7:
                task_type = random.choice(normal_tasks)
                task_id = f"normal_{normal_count:04d}"
                task_name = f"{task_type}_{task_id}"
                queue_name = 'normal_queue'
                normal_count += 1
                priority = "NORMAL"
            else:
                task_type = random.choice(urgent_tasks)
                task_id = f"urgent_{urgent_count:04d}"
                task_name = f"{task_type}_{task_id}"
                queue_name = 'urgent_queue'
                urgent_count += 1
                priority = "URGENT"
            
            # Send to appropriate queue
            r.lpush(queue_name, task_name)
            
            print(f"{priority} Sent: {task_name} -> {queue_name}")
            
            # Random delay between tasks (1-4 seconds)
            time.sleep(random.uniform(1, 4))
            
    except KeyboardInterrupt:
        print(f"\nTask generation stopped.")
        print(f"Normal tasks sent: {normal_count}")
        print(f"Urgent tasks sent: {urgent_count}")

if __name__ == "__main__":
    generate_priority_tasks()
