# Scripts Directory

This directory contains utility scripts for loading and managing the music recommendation system data.

## Available Scripts

### load_data.py (Python)

Loads the demo music dataset into your database.

**Usage:**
```bash
python scripts/load_data.py
```

**Features:**
- Auto-detects database type from environment variables
- Creates tables if they don't exist
- Loads songs, users, and ratings from CSV files
- Provides summary statistics after loading
- Handles errors gracefully

**Environment Variables:**
- `DB_TYPE`: Database type (sqlite, postgresql, mysql) - default: sqlite
- `DB_PATH`: Path to SQLite database file - default: music_recommendations.db
- `DB_HOST`: Database host - default: localhost
- `DB_PORT`: Database port
- `DB_NAME`: Database name
- `DB_USER`: Database username
- `DB_PASSWORD`: Database password

**Example with PostgreSQL:**
```bash
export DB_TYPE=postgresql
export DB_HOST=localhost
export DB_PORT=5432
export DB_NAME=music_rec
export DB_USER=postgres
export DB_PASSWORD=mypassword
python scripts/load_data.py
```

### load_data.js (Node.js)

Node.js version of the data loader script.

**Usage:**
```bash
node scripts/load_data.js
```

**Features:**
- Same functionality as Python version
- Async/await for better performance
- Promise-based database operations
- CSV parsing built-in

**Environment Variables:**
Same as Python version above.

**Example:**
```bash
DB_TYPE=sqlite node scripts/load_data.js
```

## Script Output

Both scripts provide detailed output:

```
==================================================
Music Recommendation System - Data Loader
==================================================

Connecting to database (type: sqlite)...
✓ Connected successfully
Creating tables...
✓ Tables created successfully

Loading songs...
✓ Loaded 50 songs

Loading users...
✓ Loaded 5 users

Loading ratings...
✓ Loaded 25 ratings

==================================================
DATABASE SUMMARY
==================================================
Total songs: 50
Total users: 5
Total ratings: 25

Top genres:
  - Rock: 22 songs
  - Pop: 7 songs
  - Jazz: 10 songs
  - Soul: 4 songs
  - Funk: 2 songs
==================================================

✓ Data loading completed successfully!
```

## Troubleshooting

### Python: Database driver not found

If you see errors about missing database drivers:

```bash
# For PostgreSQL
pip install psycopg2-binary

# For MySQL
pip install mysql-connector-python
```

### Node.js: Module not found

If you see "Cannot find module" errors:

```bash
# Install all dependencies
npm install

# Or install specific packages
npm install sqlite3
npm install pg        # For PostgreSQL
npm install mysql2    # For MySQL
```

### Permission denied

Make scripts executable:

```bash
chmod +x scripts/load_data.py
chmod +x scripts/load_data.js
```

### Database connection failed

Check your database is running and credentials are correct:

```bash
# For PostgreSQL
psql -h localhost -U postgres -d music_rec

# For MySQL
mysql -h localhost -u root -p music_rec
```

## Creating Custom Scripts

You can create additional scripts in this directory for:
- Backing up data
- Exporting recommendations
- Generating reports
- Cleaning up test data
- Migrating between databases

**Template:**
```python
#!/usr/bin/env python3
import os
import sys

# Add project to path
script_dir = os.path.dirname(os.path.abspath(__file__))
project_dir = os.path.dirname(script_dir)
sys.path.insert(0, project_dir)

# Your script logic here
def main():
    print("Custom script running...")
    # Add your code

if __name__ == '__main__':
    main()
```

## Best Practices

1. **Always backup data** before running scripts on production databases
2. **Test scripts** with SQLite first before using with PostgreSQL/MySQL
3. **Use environment variables** for configuration, not hardcoded values
4. **Add error handling** for all database operations
5. **Provide clear output** so users know what's happening
6. **Document usage** with comments and docstrings
