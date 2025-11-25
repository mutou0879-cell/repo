# Music Recommendation System - Demo Guide

A personalized music recommendation system that suggests songs based on user preferences and listening history.

## 📋 Table of Contents

- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Quick Start](#quick-start)
- [Demo Scenario](#demo-scenario)
- [Data Structure](#data-structure)
- [Troubleshooting](#troubleshooting)
- [API Reference](#api-reference)

## 🎵 Overview

This music recommendation system provides personalized song suggestions by analyzing user ratings, listening patterns, and genre preferences. The system uses collaborative filtering and content-based filtering techniques to generate relevant recommendations.

**Key Features:**
- User authentication and profiles
- Song rating system (1-5 stars)
- Personalized recommendations based on user history
- Genre-based filtering
- Curated music dataset with 50 classic and popular songs

## 📦 Prerequisites

### Required Software

- **Python 3.8+** OR **Node.js 14+** (depending on your tech stack)
- **Database**: SQLite (default), PostgreSQL, or MySQL
- **Package Manager**: pip (Python) or npm (Node.js)

### Python Stack Requirements
```bash
pip install -r requirements.txt
```

**requirements.txt:**
```
flask==2.3.0
flask-cors==4.0.0
sqlite3
# Optional: psycopg2-binary for PostgreSQL
# Optional: mysql-connector-python for MySQL
```

### Node.js Stack Requirements
```bash
npm install
```

**package.json dependencies:**
```json
{
  "express": "^4.18.0",
  "cors": "^2.8.5",
  "sqlite3": "^5.1.0"
}
```

## 🚀 Quick Start

### Step 1: Clone and Setup

```bash
# Navigate to project directory
cd music-recommendation-system

# Install dependencies (Python example)
pip install -r requirements.txt

# OR for Node.js
npm install
```

### Step 2: Load Demo Data

The project includes a curated dataset of 50 songs, 5 demo users, and 25 sample ratings.

**Using Python:**
```bash
python scripts/load_data.py
```

**Using Node.js:**
```bash
node scripts/load_data.js
```

**Expected Output:**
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

### Step 3: Start the Backend

**Python/Flask:**
```bash
# Development mode
export FLASK_APP=app.py
export FLASK_ENV=development
flask run

# Or directly
python app.py
```

**Node.js/Express:**
```bash
# Development mode
npm run dev

# Or production mode
npm start
```

The backend should start on `http://localhost:5000` (Flask) or `http://localhost:3000` (Express).

### Step 4: Start the Frontend

```bash
cd frontend

# Install dependencies (first time only)
npm install

# Start development server
npm start
```

The frontend should open automatically at `http://localhost:3000` or `http://localhost:8080`.

### Step 5: Verify Setup

Open your browser and navigate to the frontend URL. You should see the login page.

## 🎬 Demo Scenario

This guide walks through a complete demo presentation showcasing all key features.

### Part 1: User Login (2 minutes)

1. **Open the application** in your browser
2. **Login as Alice** (demo user who likes Rock & Pop)
   - Username: `alice_music`
   - Password: `demo123` (if auth is enabled)
   
   ![Login Screen Example](docs/screenshots/login.png)

3. **Welcome Screen** appears with Alice's profile:
   - Display name: alice_music
   - Favorite genres: Rock, Pop
   - Total ratings: 5 songs rated

### Part 2: Browse and Rate Songs (5 minutes)

1. **Navigate to "Browse Songs"** page
   - View the catalog of 50 available songs
   - Songs are displayed with:
     - Title and Artist
     - Album and Genre
     - Year and Duration
     - Popularity score
     - Current user rating (if any)

2. **Rate some unrated songs:**
   
   **Example 1: Rate "Sweet Child O' Mine" by Guns N' Roses**
   - Click on the song card
   - Give it 5 stars ⭐⭐⭐⭐⭐
   - Click "Submit Rating"
   - Success message appears
   
   **Example 2: Rate "Dancing Queen" by ABBA**
   - Click on the song card
   - Give it 4 stars ⭐⭐⭐⭐
   - Click "Submit Rating"
   
   **Example 3: Rate "Take Five" by Dave Brubeck**
   - Click on the song card
   - Give it 3 stars ⭐⭐⭐
   - Click "Submit Rating"

3. **Filter by Genre:**
   - Select "Rock" from the genre filter
   - Notice how the song list updates to show only Rock songs
   - Alice has already rated several Rock songs highly

### Part 3: View Recommendations (4 minutes)

1. **Navigate to "Recommendations"** page
   - The system analyzes Alice's ratings
   - Recommendations are generated based on:
     - Similar users who rated the same songs highly
     - Songs in Alice's preferred genres (Rock, Pop)
     - Popularity and rating patterns

2. **Review the recommendations:**
   
   **Example recommendations for Alice:**
   
   ```
   ⭐ Recommended For You
   
   1. "Born to Run" - Bruce Springsteen (Rock, 1975)
      Confidence: 92%
      Why: Users who loved Queen and Led Zeppelin also rated this highly
   
   2. "Livin' on a Prayer" - Bon Jovi (Rock, 1986)
      Confidence: 89%
      Why: Matches your Rock preference and popular among similar users
   
   3. "Go Your Own Way" - Fleetwood Mac (Rock, 1977)
      Confidence: 87%
      Why: Highly rated by users with similar taste profiles
   
   4. "Thunder Road" - Bruce Springsteen (Rock, 1975)
      Confidence: 85%
      Why: From the same era as your favorite songs
   
   5. "Don't Stop Believin'" - Journey (Rock, 1981)
      Confidence: 83%
      Why: Classic Rock anthem popular with your taste profile
   ```

3. **Interact with recommendations:**
   - Click on a recommended song to see details
   - Rate a recommended song directly
   - Click "Refresh Recommendations" to see updated suggestions

### Part 4: Compare User Profiles (3 minutes)

1. **Logout and login as Bob** (Jazz & Soul enthusiast)
   - Username: `bob_beats`
   - Password: `demo123`

2. **Navigate to Recommendations**
   - Notice completely different recommendations:
   
   ```
   ⭐ Recommended For You
   
   1. "Autumn Leaves" - Nat King Cole (Jazz, 1955)
      Confidence: 94%
      Why: Perfect match for your Jazz preference
   
   2. "Cantaloupe Island" - Herbie Hancock (Jazz, 1964)
      Confidence: 91%
      Why: Highly rated by Jazz enthusiasts like you
   
   3. "Respect" - Aretha Franklin (Soul, 1967)
      Confidence: 90%
      Why: Matches your Soul preference
   
   4. "Blue Train" - John Coltrane (Jazz, 1957)
      Confidence: 88%
      Why: Classic Jazz album essential
   
   5. "Summertime" - Ella Fitzgerald & Louis Armstrong (Jazz, 1957)
      Confidence: 86%
      Why: Users who loved Kind of Blue rated this highly
   ```

3. **Key Observation:**
   - Different users get completely personalized recommendations
   - Genre preferences strongly influence suggestions
   - Rating history creates unique taste profiles

### Part 5: Rate and See Real-Time Updates (2 minutes)

1. **While logged in as Bob, rate a recommended song:**
   - Rate "Autumn Leaves" with 5 stars
   - Click "Submit Rating"

2. **Navigate back to Recommendations:**
   - Notice the recommendations update
   - "Autumn Leaves" is no longer in the list (already rated)
   - New Jazz songs appear in recommendations
   - Confidence scores may adjust based on the new rating

### Part 6: Analytics and Insights (Optional - 2 minutes)

1. **Navigate to "My Profile"** page
   - View rating history
   - See genre distribution chart
   - View listening statistics:
     - Total songs rated
     - Average rating given
     - Most-rated genre
     - Rating activity over time

2. **View Global Statistics:**
   - Most popular songs overall
   - Trending genres
   - Top-rated artists
   - Community favorites

## 📊 Data Structure

### Demo Users

The system includes 5 pre-configured demo users with different music preferences:

| Username | Password | Favorite Genres | Description |
|----------|----------|-----------------|-------------|
| alice_music | demo123 | Rock, Pop | Classic rock enthusiast |
| bob_beats | demo123 | Jazz, Soul | Jazz aficionado |
| charlie_tunes | demo123 | Hip Hop, Funk | Modern beats lover |
| diana_songs | demo123 | Pop, Soul | Pop music fan |
| evan_melody | demo123 | Rock, Grunge | 90s rock enthusiast |

### Sample Songs

50 carefully curated songs spanning multiple genres and eras:

- **Genres:** Rock (22), Jazz (10), Pop (7), Soul (4), Funk (2), Grunge (2), Hip Hop (1), Folk Rock (2), Big Band (1), Synth-pop (1), Country Rap (1)
- **Era:** 1939 - 2019 (80 years of music history)
- **Artists:** 41 different artists from Queen to The Weeknd

### Rating Distribution

25 pre-loaded ratings showing realistic user behavior:
- Ratings range from 3-5 stars (positive engagement)
- Each user has rated 5 songs
- Ratings distributed across different genres

For detailed data structure, see [data/README.md](data/README.md).

## 🛠 Troubleshooting

### Issue: Database connection fails

**Error:**
```
Error connecting to database: unable to open database file
```

**Solution:**
```bash
# Ensure you're in the project root directory
cd /path/to/music-recommendation-system

# Check if data directory exists
ls -la data/

# Try loading data again
python scripts/load_data.py
```

### Issue: Port already in use

**Error:**
```
Address already in use: Port 5000
```

**Solution:**
```bash
# Find process using the port
lsof -i :5000

# Kill the process
kill -9 <PID>

# Or use a different port
export FLASK_RUN_PORT=5001
flask run
```

### Issue: Frontend can't connect to backend

**Error:**
```
Network Error: Failed to fetch
```

**Solution:**
1. Verify backend is running: `curl http://localhost:5000/api/health`
2. Check CORS configuration in backend
3. Update frontend API URL in config/environment.js:
   ```javascript
   const API_URL = 'http://localhost:5000/api';
   ```

### Issue: Recommendations are empty

**Possible Causes:**
- Not enough ratings in the system
- User hasn't rated any songs
- Recommendation algorithm needs more data

**Solution:**
```bash
# Ensure demo data is loaded
python scripts/load_data.py

# Add more ratings as test users
# Login and rate at least 3-5 songs
```

### Issue: Python dependencies installation fails

**Error:**
```
ERROR: Could not find a version that satisfies the requirement...
```

**Solution:**
```bash
# Upgrade pip
python -m pip install --upgrade pip

# Install dependencies one by one
pip install flask
pip install flask-cors

# Or use a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Issue: Node.js module not found

**Error:**
```
Error: Cannot find module 'express'
```

**Solution:**
```bash
# Remove node_modules and reinstall
rm -rf node_modules package-lock.json
npm install

# Or install specific module
npm install express --save
```

### Common Environment Variables

```bash
# Database Configuration
export DB_TYPE=sqlite              # sqlite, postgresql, or mysql
export DB_PATH=music_rec.db        # For SQLite
export DB_HOST=localhost           # For PostgreSQL/MySQL
export DB_PORT=5432                # Database port
export DB_NAME=music_rec           # Database name
export DB_USER=postgres            # Database user
export DB_PASSWORD=yourpassword    # Database password

# Application Configuration
export FLASK_APP=app.py            # Flask application
export FLASK_ENV=development       # development or production
export FLASK_RUN_PORT=5000         # Backend port

# Frontend Configuration
export REACT_APP_API_URL=http://localhost:5000/api
export PORT=3000                   # Frontend port
```

## 📚 API Reference

### Authentication

**POST /api/auth/login**
```json
Request:
{
  "username": "alice_music",
  "password": "demo123"
}

Response:
{
  "success": true,
  "user": {
    "user_id": 1,
    "username": "alice_music",
    "email": "alice@example.com",
    "favorite_genres": ["Rock", "Pop"]
  },
  "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

### Songs

**GET /api/songs**
```json
Query Parameters:
  ?genre=Rock&limit=20&offset=0

Response:
{
  "success": true,
  "songs": [
    {
      "song_id": 1,
      "title": "Bohemian Rhapsody",
      "artist": "Queen",
      "album": "A Night at the Opera",
      "genre": "Rock",
      "year": 1975,
      "duration_seconds": 354,
      "popularity_score": 95
    }
  ],
  "total": 50,
  "page": 1
}
```

**GET /api/songs/:id**
```json
Response:
{
  "success": true,
  "song": {
    "song_id": 1,
    "title": "Bohemian Rhapsody",
    "artist": "Queen",
    "album": "A Night at the Opera",
    "genre": "Rock",
    "year": 1975,
    "duration_seconds": 354,
    "popularity_score": 95,
    "average_rating": 4.8,
    "total_ratings": 125
  }
}
```

### Ratings

**POST /api/ratings**
```json
Request:
{
  "user_id": 1,
  "song_id": 11,
  "rating": 5
}

Response:
{
  "success": true,
  "rating": {
    "rating_id": 26,
    "user_id": 1,
    "song_id": 11,
    "rating": 5,
    "timestamp": "2024-06-15 14:30:00"
  }
}
```

**GET /api/users/:id/ratings**
```json
Response:
{
  "success": true,
  "ratings": [
    {
      "rating_id": 1,
      "song_id": 1,
      "song_title": "Bohemian Rhapsody",
      "artist": "Queen",
      "rating": 5,
      "timestamp": "2023-06-01 10:30:00"
    }
  ],
  "total": 5
}
```

### Recommendations

**GET /api/recommendations/:user_id**
```json
Query Parameters:
  ?limit=10&min_confidence=0.7

Response:
{
  "success": true,
  "recommendations": [
    {
      "song_id": 41,
      "title": "Born to Run",
      "artist": "Bruce Springsteen",
      "genre": "Rock",
      "confidence": 0.92,
      "reason": "Users who loved Queen and Led Zeppelin also rated this highly"
    }
  ],
  "algorithm": "collaborative_filtering",
  "generated_at": "2024-06-15 14:35:00"
}
```

## 🎯 Demo Tips

### For Best Demo Results:

1. **Preparation:**
   - Load demo data before the presentation
   - Test all user logins beforehand
   - Have browser tabs ready for different users
   - Clear browser cache if needed

2. **During Demo:**
   - Start with Alice (Rock/Pop) for broad appeal
   - Show contrast with Bob (Jazz/Soul) for personalization
   - Rate songs live to show real-time updates
   - Keep ratings consistent with user preferences

3. **Key Points to Emphasize:**
   - Personalization based on taste
   - Real-time recommendation updates
   - Genre-based filtering
   - Collaborative filtering in action
   - Clean, intuitive UI

4. **Time Management:**
   - Complete walkthrough: 15-20 minutes
   - Quick demo: 5-7 minutes (login, rate, view recommendations)
   - Deep dive: 30+ minutes (include analytics and comparisons)

## 📝 Additional Resources

- **Data Documentation:** [data/README.md](data/README.md)
- **API Documentation:** See API Reference section above
- **Architecture Diagram:** docs/architecture.md (if available)
- **Development Guide:** CONTRIBUTING.md (if available)

## 🤝 Contributing

This is a demo project. For production use, consider:
- Adding user authentication and authorization
- Implementing more sophisticated recommendation algorithms
- Adding user preferences and settings
- Creating playlist functionality
- Adding social features (sharing, following)
- Implementing search and advanced filtering

## 📄 License

This demo project is provided for educational and demonstration purposes.

---

**Ready to start?** Run `python scripts/load_data.py` to load the demo data and begin your presentation! 🎵
