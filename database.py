import sqlite3
import os
from contextlib import contextmanager

DATABASE_PATH = os.getenv('DB_PATH', 'music_recommendations.db')

@contextmanager
def get_db_connection():
    """Context manager for database connections"""
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()

def init_db():
    """Initialize database tables"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                email TEXT UNIQUE NOT NULL,
                join_date TEXT NOT NULL,
                favorite_genres TEXT
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS songs (
                song_id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                artist TEXT NOT NULL,
                album TEXT NOT NULL,
                genre TEXT NOT NULL,
                year INTEGER NOT NULL,
                duration_seconds INTEGER NOT NULL,
                popularity_score INTEGER NOT NULL
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ratings (
                rating_id INTEGER PRIMARY KEY,
                user_id INTEGER NOT NULL,
                song_id INTEGER NOT NULL,
                rating REAL NOT NULL,
                timestamp TEXT NOT NULL,
                FOREIGN KEY (user_id) REFERENCES users(user_id),
                FOREIGN KEY (song_id) REFERENCES songs(song_id),
                UNIQUE(user_id, song_id)
            )
        ''')
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_ratings_user_id 
            ON ratings(user_id)
        ''')
        
        cursor.execute('''
            CREATE INDEX IF NOT EXISTS idx_ratings_song_id 
            ON ratings(song_id)
        ''')
        
        conn.commit()

def get_all_ratings():
    """Get all ratings as a list of dicts"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT user_id, song_id, rating FROM ratings')
        return [dict(row) for row in cursor.fetchall()]

def get_user_ratings(user_id):
    """Get all ratings for a specific user"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            'SELECT song_id, rating FROM ratings WHERE user_id = ?',
            (user_id,)
        )
        return {row['song_id']: row['rating'] for row in cursor.fetchall()}

def get_song_ratings(song_id):
    """Get all ratings for a specific song"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute(
            'SELECT user_id, rating FROM ratings WHERE song_id = ?',
            (song_id,)
        )
        return {row['user_id']: row['rating'] for row in cursor.fetchall()}

def get_all_users():
    """Get all users"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM users')
        return [dict(row) for row in cursor.fetchall()]

def get_all_songs():
    """Get all songs"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM songs')
        return [dict(row) for row in cursor.fetchall()]

def get_song_by_id(song_id):
    """Get a single song by ID"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM songs WHERE song_id = ?', (song_id,))
        row = cursor.fetchone()
        return dict(row) if row else None

def add_rating(user_id, song_id, rating):
    """Add or update a rating"""
    with get_db_connection() as conn:
        cursor = conn.cursor()
        from datetime import datetime
        timestamp = datetime.now().isoformat()
        
        cursor.execute('''
            INSERT OR REPLACE INTO ratings (user_id, song_id, rating, timestamp)
            VALUES (?, ?, ?, ?)
        ''', (user_id, song_id, rating, timestamp))
        
        conn.commit()
        return cursor.lastrowid
