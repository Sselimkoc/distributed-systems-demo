# Distributed Task Queue Demo

This project demonstrates a distributed task queue system using Redis as the message broker. It includes multiple scenarios showing different aspects of distributed systems.

## Overview

This demo showcases:
- **Basic Load Distribution**: Simple task distribution across multiple workers
- **Priority Task System**: Handling urgent vs normal tasks
- **Real-time Monitoring**: Live system monitoring and result collection
- **Fault Tolerance**: Handling worker failures and task retries

## Prerequisites

- Python 3.7+
- Redis server
- Docker (optional, for easy Redis setup)

## Quick Start

### Option 1: Using Docker (Recommended)

1. Start Redis using Docker Compose:
```bash
docker-compose up -d
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

3. Run any scenario (see individual scenario READMEs for details)

### Option 2: Manual Setup

1. Install and start Redis server locally
2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Scenarios

### 1. Basic Load Distribution
Demonstrates simple task distribution across multiple workers.
- **Location**: `scenario-1-basic-load-distribution/`
- **Features**: Basic task queue, multiple workers, load balancing

### 2. Priority Task System
Shows how to handle different priority levels for tasks.
- **Location**: `scenario-2-priority-task-system/`
- **Features**: Priority queues, urgent task handling

### 3. Real-time Monitoring
Demonstrates monitoring and result collection in real-time.
- **Location**: `scenario-3-real-time-monitoring/`
- **Features**: Live monitoring, result tracking, system statistics

### 4. Fault Tolerance
Shows how the system handles worker failures and task retries.
- **Location**: `scenario-4-fault-tolerance/`
- **Features**: Failure simulation, automatic retries, fault recovery

## Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   Task Generator│───▶│   Redis Server │◀───│   Worker Nodes  │
│                 │    │                 │    │                 │
│ - Creates tasks │    │ - Message Queue │    │ - Process tasks │
│ - Sends to queue│    │ - Priority Queues│    │ - Return results│
└─────────────────┘    └─────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   Monitor       │
                       │                 │
                       │ - System stats  │
                       │ - Result tracking│
                       └─────────────────┘
```

## Key Components

- **Redis**: Message broker and task queue
- **Workers**: Python processes that consume and process tasks
- **Monitors**: Components that track system performance
- **Task Generators**: Scripts that create and send tasks to the queue

## Getting Started

### Quick Setup (Windows)

1. **Install dependencies:**
```cmd
pip install -r requirements.txt
```

2. **Start Redis:**
```cmd
docker-compose up -d
```

3. **Run any scenario:**
```cmd
# Example: Scenario 1 - Basic Load Distribution
cd scenario-1-basic-load-distribution
python worker_basic.py worker-1
python worker_basic.py worker-2
python task_generator.py
```

### General Steps

1. Choose a scenario to run
2. Navigate to the scenario directory
3. Follow the scenario-specific README
4. Start the required components in the specified order

### Common Windows Issues

1. **Environment Variable Syntax:**
   - ❌ Wrong: `WORKER_NAME=worker-1 python worker_basic.py`
   - ✅ Correct: `python worker_basic.py worker-1`
   - ✅ Alternative: `set WORKER_NAME=worker-1 && python worker_basic.py`

2. **PowerShell vs Command Prompt:**
   - **PowerShell:** `$env:WORKER_NAME="worker-1"; python worker_basic.py`
   - **Command Prompt:** `set WORKER_NAME=worker-1 && python worker_basic.py`

3. **Redis Connection:**
   - Make sure Redis is running: `docker-compose up -d`
   - Test connection: `redis-cli ping`

### Quick Windows Test

```cmd
# Test basic functionality
cd scenario-1-basic-load-distribution
python worker_basic.py test-worker
```

## Troubleshooting


### Windows Usage Notes

- **Worker names:** Use command line arguments: `python worker_basic.py worker-name`

### General Steps

1. Choose a scenario to run
2. Navigate to the scenario directory
3. Follow the scenario-specific README
4. Start the required components in the specified order

## Windows-Specific Notes

### Common Windows Issues

3. **Redis Connection:**
    - Make sure Redis is running: `docker-compose up -d`
    - Test connection: `redis-cli ping`

### Quick Windows Test

```cmd
# Test basic functionality
cd scenario-1-basic-load-distribution
python worker_basic.py test-worker
```

## Troubleshooting

- Ensure Redis is running on localhost:6379
- Check that all Python dependencies are installed
- Check Redis connection with: `redis-cli ping`

