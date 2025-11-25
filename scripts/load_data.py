#!/usr/bin/env python3
"""
Data loader script for music recommendation system demo.
Loads songs, users, and ratings from CSV files into the database.
"""

import csv
import os
import sys
from datetime import datetime

# Add support for different database backends
DB_TYPE = os.environ.get('DB_TYPE', 'sqlite')  # sqlite, postgresql, mysql

def get_database_connection():
    """Get database connection based on DB_TYPE environment variable."""
    if DB_TYPE == 'sqlite':
        import sqlite3
        db_path = os.environ.get('DB_PATH', 'music_recommendations.db')
        return sqlite3.connect(db_path)
    elif DB_TYPE == 'postgresql':
        import psycopg2
        return psycopg2.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            port=os.environ.get('DB_PORT', 5432),
            database=os.environ.get('DB_NAME', 'music_rec'),
            user=os.environ.get('DB_USER', 'postgres'),
            password=os.environ.get('DB_PASSWORD', '')
        )
    elif DB_TYPE == 'mysql':
        import mysql.connector
        return mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            port=os.environ.get('DB_PORT', 3306),
            database=os.environ.get('DB_NAME', 'music_rec'),
            user=os.environ.get('DB_USER', 'root'),
            password=os.environ.get('DB_PASSWORD', '')
        )
    else:
        raise ValueError(f"Unsupported DB_TYPE: {DB_TYPE}")

def create_tables(conn, cursor):
    """Create database tables if they don't exist."""
    print("Creating tables...")
    
    # Create songs table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS songs (
            song_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            artist TEXT NOT NULL,
            album TEXT,
            genre TEXT,
            year INTEGER,
            duration_seconds INTEGER,
            popularity_score INTEGER
        )
    """)
    
    # Create users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            join_date TEXT,
            favorite_genres TEXT
        )
    """)
    
    # Create ratings table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS ratings (
            rating_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            song_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            timestamp TEXT,
            FOREIGN KEY (user_id) REFERENCES users (user_id),
            FOREIGN KEY (song_id) REFERENCES songs (song_id)
        )
    """)
    
    conn.commit()
    print("✓ Tables created successfully")

def load_songs(conn, cursor, data_dir):
    """Load songs from CSV file."""
    print("\nLoading songs...")
    songs_file = os.path.join(data_dir, 'songs.csv')
    
    with open(songs_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        count = 0
        for row in reader:
            cursor.execute("""
                INSERT OR REPLACE INTO songs 
                (song_id, title, artist, album, genre, year, duration_seconds, popularity_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                int(row['song_id']),
                row['title'],
                row['artist'],
                row['album'],
                row['genre'],
                int(row['year']),
                int(row['duration_seconds']),
                int(row['popularity_score'])
            ))
            count += 1
    
    conn.commit()
    print(f"✓ Loaded {count} songs")

def load_users(conn, cursor, data_dir):
    """Load users from CSV file."""
    print("\nLoading users...")
    users_file = os.path.join(data_dir, 'users.csv')
    
    with open(users_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        count = 0
        for row in reader:
            cursor.execute("""
                INSERT OR REPLACE INTO users 
                (user_id, username, email, join_date, favorite_genres)
                VALUES (?, ?, ?, ?, ?)
            """, (
                int(row['user_id']),
                row['username'],
                row['email'],
                row['join_date'],
                row['favorite_genres']
            ))
            count += 1
    
    conn.commit()
    print(f"✓ Loaded {count} users")

def load_ratings(conn, cursor, data_dir):
    """Load ratings from CSV file."""
    print("\nLoading ratings...")
    ratings_file = os.path.join(data_dir, 'ratings.csv')
    
    with open(ratings_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        count = 0
        for row in reader:
            cursor.execute("""
                INSERT OR REPLACE INTO ratings 
                (rating_id, user_id, song_id, rating, timestamp)
                VALUES (?, ?, ?, ?, ?)
            """, (
                int(row['rating_id']),
                int(row['user_id']),
                int(row['song_id']),
                int(row['rating']),
                row['timestamp']
            ))
            count += 1
    
    conn.commit()
    print(f"✓ Loaded {count} ratings")

def print_summary(cursor):
    """Print database summary."""
    print("\n" + "="*50)
    print("DATABASE SUMMARY")
    print("="*50)
    
    cursor.execute("SELECT COUNT(*) FROM songs")
    print(f"Total songs: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT COUNT(*) FROM users")
    print(f"Total users: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT COUNT(*) FROM ratings")
    print(f"Total ratings: {cursor.fetchone()[0]}")
    
    cursor.execute("SELECT genre, COUNT(*) as count FROM songs GROUP BY genre ORDER BY count DESC LIMIT 5")
    print("\nTop genres:")
    for genre, count in cursor.fetchall():
        print(f"  - {genre}: {count} songs")
    
    print("="*50)

def main():
    """Main function to load all data."""
    print("="*50)
    print("Music Recommendation System - Data Loader")
    print("="*50)
    
    # Get data directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    project_dir = os.path.dirname(script_dir)
    data_dir = os.path.join(project_dir, 'data')
    
    if not os.path.exists(data_dir):
        print(f"Error: Data directory not found: {data_dir}")
        sys.exit(1)
    
    # Connect to database
    print(f"\nConnecting to database (type: {DB_TYPE})...")
    try:
        conn = get_database_connection()
        cursor = conn.cursor()
        print("✓ Connected successfully")
    except Exception as e:
        print(f"Error connecting to database: {e}")
        sys.exit(1)
    
    try:
        # Create tables
        create_tables(conn, cursor)
        
        # Load data
        load_songs(conn, cursor, data_dir)
        load_users(conn, cursor, data_dir)
        load_ratings(conn, cursor, data_dir)
        
        # Print summary
        print_summary(cursor)
        
        print("\n✓ Data loading completed successfully!")
        
    except Exception as e:
        print(f"\n✗ Error during data loading: {e}")
        conn.rollback()
        sys.exit(1)
    finally:
        conn.close()

if __name__ == '__main__':
    main()
