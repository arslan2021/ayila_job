"""
Script to view database entries (users, resumes, and optimization results)
Run this from the backend directory: python view_database.py
"""

import sqlite3
import os
from datetime import datetime

# Database path
DB_PATH = os.path.join(os.path.dirname(__file__), 'instance', 'resume_optimizer.db')

def view_users():
    """Display all users in the database"""
    print("\n" + "="*80)
    print("USERS TABLE")
    print("="*80)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("SELECT id, email, full_name, created_at FROM users")
    users = cursor.fetchall()
    
    if not users:
        print("No users found in database.")
    else:
        print(f"\nTotal Users: {len(users)}\n")
        for user in users:
            print(f"ID: {user[0]}")
            print(f"Email: {user[1]}")
            print(f"Full Name: {user[2]}")
            print(f"Created: {user[3]}")
            print("-" * 80)
    
    conn.close()

def view_resumes():
    """Display all resumes in the database"""
    print("\n" + "="*80)
    print("RESUMES TABLE")
    print("="*80)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT r.id, r.user_id, u.email, r.original_filename, r.file_type, 
               r.file_size, r.uploaded_at
        FROM resumes r
        JOIN users u ON r.user_id = u.id
    """)
    resumes = cursor.fetchall()
    
    if not resumes:
        print("No resumes found in database.")
    else:
        print(f"\nTotal Resumes: {len(resumes)}\n")
        for resume in resumes:
            print(f"Resume ID: {resume[0]}")
            print(f"User ID: {resume[1]}")
            print(f"User Email: {resume[2]}")
            print(f"Filename: {resume[3]}")
            print(f"Type: {resume[4]}")
            print(f"Size: {resume[5]} bytes")
            print(f"Uploaded: {resume[6]}")
            print("-" * 80)
    
    conn.close()

def view_optimization_results():
    """Display all optimization results in the database"""
    print("\n" + "="*80)
    print("OPTIMIZATION RESULTS TABLE")
    print("="*80)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT o.id, o.resume_id, r.original_filename, o.ats_score, o.analysis_date
        FROM optimization_results o
        JOIN resumes r ON o.resume_id = r.id
    """)
    results = cursor.fetchall()
    
    if not results:
        print("No optimization results found in database.")
    else:
        print(f"\nTotal Optimization Results: {len(results)}\n")
        for result in results:
            print(f"Result ID: {result[0]}")
            print(f"Resume ID: {result[1]}")
            print(f"Resume File: {result[2]}")
            print(f"ATS Score: {result[3]:.2f}")
            print(f"Analyzed: {result[4]}")
            print("-" * 80)
    
    conn.close()

def view_tables_info():
    """Display information about database tables"""
    print("\n" + "="*80)
    print("DATABASE STRUCTURE")
    print("="*80)
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get table names
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    
    print(f"\nDatabase Location: {DB_PATH}\n")
    print(f"Tables in database: {len(tables)}\n")
    
    for table in tables:
        table_name = table[0]
        print(f"\nTable: {table_name}")
        
        # Get column info
        cursor.execute(f"PRAGMA table_info({table_name})")
        columns = cursor.fetchall()
        
        print("Columns:")
        for col in columns:
            col_id, col_name, col_type, not_null, default, pk = col
            print(f"  - {col_name} ({col_type})", end="")
            if pk:
                print(" [PRIMARY KEY]", end="")
            if not_null:
                print(" [NOT NULL]", end="")
            print()
        
        # Get row count
        cursor.execute(f"SELECT COUNT(*) FROM {table_name}")
        count = cursor.fetchone()[0]
        print(f"Total rows: {count}")
        print("-" * 80)
    
    conn.close()

def main():
    """Main function to display all database information"""
    print("\n" + "="*80)
    print("RESUGENIOUS DATABASE VIEWER")
    print("="*80)
    print(f"Database: {DB_PATH}")
    
    if not os.path.exists(DB_PATH):
        print(f"\n❌ ERROR: Database file not found at {DB_PATH}")
        print("Make sure the backend server has been started at least once to create the database.")
        return
    
    print("\n✅ Database file found!")
    
    # View all data
    view_tables_info()
    view_users()
    view_resumes()
    view_optimization_results()
    
    print("\n" + "="*80)
    print("END OF DATABASE VIEWER")
    print("="*80 + "\n")

if __name__ == "__main__":
    main()
