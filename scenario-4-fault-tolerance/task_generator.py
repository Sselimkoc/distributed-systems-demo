#!/usr/bin/env python3
"""
Task Generator for Fault Tolerance Scenario
Creates tasks to test fault tolerance and retry mechanisms
"""

import redis
import time
import random

# Redis connection with defaults
r = redis.Redis(host='localhost', port=6379, db=0)

def generate_fault_test_tasks():
    """Generate tasks to test fault tolerance"""
    task_types = [
        "critical_data_processing",
        "important_calculation", 
        "essential_backup",
        "vital_notification",
        "crucial_validation",
        "key_file_operation",
        "significant_report",
        "important_cleanup"
    ]
    
    print("Fault Tolerance Task Generator Started")
    print("Sending tasks to test fault tolerance...")
    print("Workers will simulate 20% failure rate")
    print("Press Ctrl+C to stop\n")
    
    task_count = 0
    
    try:
        while True:
            # Generate task
            task_type = random.choice(task_types)
            task_id = f"fault_test_{task_count:04d}"
            task_name = f"{task_type}_{task_id}"
            
            # Add retry metadata
            task_with_metadata = f"{task_name}|retry_count:0|max_retries:3"
            
            # Send to queue
            r.lpush('task_queue', task_with_metadata)
            task_count += 1
            
            print(f"Sent: {task_name} (with retry metadata)")
            
            # Random delay between tasks (1-3 seconds)
            time.sleep(random.uniform(1, 3))
            
    except KeyboardInterrupt:
        print(f"\nTask generation stopped. Total tasks sent: {task_count}")
        print("Watch the workers - some tasks will fail and retry!")

if __name__ == "__main__":
    generate_fault_test_tasks()
