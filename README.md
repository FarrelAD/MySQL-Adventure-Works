# Adventure Works Database Import Script

This Python script automatically executes SQL scripts to set up the Adventure Works database in MySQL.

## Prerequisites

- Python 3.7 or higher
- MySQL Server (5.7 or 8.0+)
- MySQL Server running on your machine

## Installation

### 1. Install Python Dependencies

Open your terminal/command prompt and run:

```bash
pip install pymysql
```

### 2. Configure MySQL Connection

Open `main.py` and update the database configuration:

```python
DB_CONFIG = {
    'host': 'localhost',      # MySQL server address
    'user': 'root',           # Your MySQL username
    'password': 'your_password'  # Your MySQL password
}
```

**Important:** Replace `'your_password'` with your actual MySQL root password.

## Directory Structure

Make sure your project has the following structure:

