import pymysql
import os
from pathlib import Path

# MySQL connection configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'password'
}

# Directory containing SQL scripts
SQL_DIR = Path(__file__).parent / 'database'
CREATES_DIR = SQL_DIR / 'creates'
INSERTS_DIR = SQL_DIR / 'inserts'

def execute_sql_file(cursor, conn, filepath) -> None:
    """Execute SQL commands from a file."""
    print(f"Executing: {filepath.name}") 
    
    with open(filepath, 'r', encoding='utf-8') as f:
        sql_content = f.read()
    
    # Split by semicolon and execute each statement
    statements = [s.strip() for s in sql_content.split(';') if s.strip()]
    
    for i, statement in enumerate(statements, 1):
        try:
            cursor.execute(statement)
            conn.commit()
            print(f"  ✓ Statement {i}/{len(statements)} executed successfully")
        except pymysql.Error as err:
            print(f"  ✗ Error in statement {i}: {err}")
            # Continue with next statement even if one fails

def main() -> None:
    # Check if directories exist
    if not SQL_DIR.exists():
        print(f"Directory '{SQL_DIR}' not found. Creating it...")
        SQL_DIR.mkdir(exist_ok=True)
        CREATES_DIR.mkdir(exist_ok=True)
        INSERTS_DIR.mkdir(exist_ok=True)
        print("Please add your .sql files to the appropriate directories")
        return
    
    if not CREATES_DIR.exists():
        print(f"Directory '{CREATES_DIR}' not found. Creating it...")
        CREATES_DIR.mkdir(exist_ok=True)
        
    if not INSERTS_DIR.exists():
        print(f"Directory '{INSERTS_DIR}' not found. Creating it...")
        INSERTS_DIR.mkdir(exist_ok=True)
    
    # Define execution order
    create_database_file = CREATES_DIR / 'create-database-tables.sql'
    add_constraints_file = CREATES_DIR / 'add-constraints.sql'
    insert_files = sorted(INSERTS_DIR.glob('*.sql'))
    
    # Check if required files exist
    if not create_database_file.exists():
        print(f"Error: {create_database_file} not found!")
        return
    
    if not add_constraints_file.exists():
        print(f"Error: {add_constraints_file} not found!")
        return
    
    if not insert_files:
        print(f"Warning: No insert files found in '{INSERTS_DIR}'")
    
    print(f"Execution plan:")
    print(f"  1. Create database and tables")
    print(f"  2. Insert data from {len(insert_files)} file(s)")
    print(f"  3. Add constraints")
    print()
    
    # Connect to MySQL
    try:
        conn = pymysql.connect(**DB_CONFIG)
        cursor = conn.cursor()
        print("Connected to MySQL database\n")
        
        # Step 1: Create database and tables
        print("=" * 60)
        print("STEP 1: Creating database and tables")
        print("=" * 60)
        execute_sql_file(cursor, conn, create_database_file)
        print()
        
        # Step 2: Insert data
        if insert_files:
            print("=" * 60)
            print("STEP 2: Inserting data")
            print("=" * 60)
            for insert_file in insert_files:
                execute_sql_file(cursor, conn, insert_file)
                print()
        
        # Step 3: Add constraints
        print("=" * 60)
        print("STEP 3: Adding constraints")
        print("=" * 60)
        execute_sql_file(cursor, conn, add_constraints_file)
        print()
        
        print("=" * 60)
        print("All SQL scripts executed successfully!")
        print("=" * 60)
        
    except pymysql.Error as err:
        print(f"Database error: {err}")
    
    finally:
        if 'cursor' in locals():
            cursor.close()
        if 'conn' in locals():
            conn.close()
            print("\nDatabase connection closed")

if __name__ == "__main__":
    main()
