# Quick Start Guide

Get the music recommendation system demo running in 5 minutes!

## Prerequisites Check

Before starting, verify you have:

```bash
# Check Python version (3.8+ required)
python --version

# OR check Node.js version (14+ required)
node --version

# Verify pip/npm is installed
pip --version
# OR
npm --version
```

## Installation Steps

### Option 1: Python/Flask Setup

```bash
# 1. Navigate to project directory
cd music-recommendation-system

# 2. Create virtual environment (recommended)
python -m venv venv

# 3. Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# 4. Install dependencies
pip install -r requirements.txt

# 5. Load demo data
python scripts/load_data.py

# 6. Start the server
export FLASK_APP=app.py
export FLASK_ENV=development
flask run
```

### Option 2: Node.js/Express Setup

```bash
# 1. Navigate to project directory
cd music-recommendation-system

# 2. Install dependencies
npm install

# 3. Load demo data
npm run load-data

# 4. Start the server
npm start
# OR for development with auto-reload:
npm run dev
```

## Verify Installation

### Test the Backend

```bash
# In a new terminal, test the API
curl http://localhost:5000/api/health

# Expected response:
# {"status": "ok", "database": "connected"}
```

### Test Data Loading

```bash
# Query songs
curl http://localhost:5000/api/songs?limit=5

# Expected: JSON array with 5 songs
```

## Start Demo

1. **Open browser** to `http://localhost:5000` (or your configured port)

2. **Login with demo user:**
   - Username: `alice_music`
   - Password: `demo123`

3. **Browse songs** and rate a few

4. **View recommendations** to see personalized suggestions

## Common Issues & Quick Fixes

### Issue: "Command not found: python"
**Fix:** Try `python3` instead of `python`
```bash
python3 --version
python3 -m venv venv
```

### Issue: "Port 5000 already in use"
**Fix:** Change the port
```bash
export FLASK_RUN_PORT=5001
flask run
```

### Issue: "No module named flask"
**Fix:** Ensure virtual environment is activated
```bash
source venv/bin/activate  # Run again
pip install flask flask-cors
```

### Issue: "Database file not found"
**Fix:** Run the data loader script
```bash
python scripts/load_data.py
```

### Issue: "sqlite3 module not found (Node.js)"
**Fix:** Rebuild native modules
```bash
npm rebuild sqlite3
```

## Next Steps

- Read the [full README](README.md) for detailed demo scenarios
- Check [sample output examples](docs/sample_output.md)
- Review the [data documentation](data/README.md)

## Demo User Accounts

| Username | Favorite Genres |
|----------|----------------|
| alice_music | Rock, Pop |
| bob_beats | Jazz, Soul |
| charlie_tunes | Hip Hop, Funk |
| diana_songs | Pop, Soul |
| evan_melody | Rock, Grunge |

All demo accounts use password: `demo123` (if authentication is enabled)

## Need Help?

See the [Troubleshooting section](README.md#troubleshooting) in the main README.
