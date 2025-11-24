# Sample Output Examples

This document shows example outputs from the music recommendation system demo.

## Sample Data Loading Output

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

## Sample API Response: Get Recommendations

**Request:**
```http
GET /api/recommendations/1?limit=5
```

**Response:**
```json
{
  "success": true,
  "user_id": 1,
  "username": "alice_music",
  "recommendations": [
    {
      "song_id": 41,
      "title": "Born to Run",
      "artist": "Bruce Springsteen",
      "album": "Born to Run",
      "genre": "Rock",
      "year": 1975,
      "duration_seconds": 270,
      "popularity_score": 91,
      "confidence": 0.92,
      "reason": "Users who loved Queen and Led Zeppelin also rated this highly",
      "predicted_rating": 4.7
    },
    {
      "song_id": 45,
      "title": "Livin' on a Prayer",
      "artist": "Bon Jovi",
      "album": "Slippery When Wet",
      "genre": "Rock",
      "year": 1986,
      "duration_seconds": 249,
      "popularity_score": 93,
      "confidence": 0.89,
      "reason": "Matches your Rock preference and popular among similar users",
      "predicted_rating": 4.5
    },
    {
      "song_id": 43,
      "title": "Go Your Own Way",
      "artist": "Fleetwood Mac",
      "album": "Rumours",
      "genre": "Rock",
      "year": 1977,
      "duration_seconds": 218,
      "popularity_score": 90,
      "confidence": 0.87,
      "reason": "Highly rated by users with similar taste profiles",
      "predicted_rating": 4.4
    },
    {
      "song_id": 42,
      "title": "Thunder Road",
      "artist": "Bruce Springsteen",
      "album": "Born to Run",
      "genre": "Rock",
      "year": 1975,
      "duration_seconds": 289,
      "popularity_score": 88,
      "confidence": 0.85,
      "reason": "From the same era as your favorite songs",
      "predicted_rating": 4.3
    },
    {
      "song_id": 23,
      "title": "Don't Stop Believin'",
      "artist": "Journey",
      "album": "Escape",
      "genre": "Rock",
      "year": 1981,
      "duration_seconds": 250,
      "popularity_score": 94,
      "confidence": 0.83,
      "reason": "Classic Rock anthem popular with your taste profile",
      "predicted_rating": 4.2
    }
  ],
  "algorithm": "collaborative_filtering",
  "generated_at": "2024-06-15T14:35:22Z",
  "total_recommendations": 5
}
```

## Sample API Response: User Ratings

**Request:**
```http
GET /api/users/1/ratings
```

**Response:**
```json
{
  "success": true,
  "user_id": 1,
  "username": "alice_music",
  "ratings": [
    {
      "rating_id": 1,
      "song_id": 1,
      "song_title": "Bohemian Rhapsody",
      "artist": "Queen",
      "album": "A Night at the Opera",
      "genre": "Rock",
      "rating": 5,
      "timestamp": "2023-06-01T10:30:00Z"
    },
    {
      "rating_id": 2,
      "song_id": 6,
      "song_title": "Stairway to Heaven",
      "artist": "Led Zeppelin",
      "album": "Led Zeppelin IV",
      "genre": "Rock",
      "rating": 5,
      "timestamp": "2023-06-01T10:35:00Z"
    },
    {
      "rating_id": 3,
      "song_id": 14,
      "song_title": "Hey Jude",
      "artist": "The Beatles",
      "album": "Hey Jude",
      "genre": "Rock",
      "rating": 4,
      "timestamp": "2023-06-01T10:40:00Z"
    },
    {
      "rating_id": 4,
      "song_id": 50,
      "song_title": "Another Brick in the Wall",
      "artist": "Pink Floyd",
      "album": "The Wall",
      "genre": "Rock",
      "rating": 5,
      "timestamp": "2023-06-02T14:20:00Z"
    },
    {
      "rating_id": 5,
      "song_id": 23,
      "song_title": "Don't Stop Believin'",
      "artist": "Journey",
      "album": "Escape",
      "genre": "Rock",
      "rating": 4,
      "timestamp": "2023-06-02T14:25:00Z"
    }
  ],
  "total_ratings": 5,
  "average_rating": 4.6,
  "genres_rated": ["Rock"],
  "most_rated_genre": "Rock"
}
```

## Sample User Profile Display

```
╔════════════════════════════════════════════════╗
║          USER PROFILE: alice_music             ║
╠════════════════════════════════════════════════╣
║ Email: alice@example.com                       ║
║ Member Since: January 15, 2023                 ║
║ Favorite Genres: Rock, Pop                     ║
╠════════════════════════════════════════════════╣
║              LISTENING STATS                   ║
║ Total Ratings: 5 songs                         ║
║ Average Rating: 4.6 ⭐                         ║
║ Most Rated Genre: Rock (5 songs)              ║
║ Latest Activity: June 2, 2023                  ║
╚════════════════════════════════════════════════╝

Recent Ratings:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎵 Bohemian Rhapsody - Queen
   ⭐⭐⭐⭐⭐ (5/5) | Rock | Rated: Jun 1, 2023

🎵 Stairway to Heaven - Led Zeppelin
   ⭐⭐⭐⭐⭐ (5/5) | Rock | Rated: Jun 1, 2023

🎵 Another Brick in the Wall - Pink Floyd
   ⭐⭐⭐⭐⭐ (5/5) | Rock | Rated: Jun 2, 2023

🎵 Hey Jude - The Beatles
   ⭐⭐⭐⭐ (4/5) | Rock | Rated: Jun 1, 2023

🎵 Don't Stop Believin' - Journey
   ⭐⭐⭐⭐ (4/5) | Rock | Rated: Jun 2, 2023
```

## Sample Recommendation Display

```
╔════════════════════════════════════════════════╗
║         RECOMMENDATIONS FOR alice_music        ║
║         Based on your listening history        ║
╚════════════════════════════════════════════════╝

1. 🎸 Born to Run
   Artist: Bruce Springsteen | Album: Born to Run
   Genre: Rock | Year: 1975 | Duration: 4:30
   Confidence: 92% ████████████████████░
   
   💡 Why: Users who loved Queen and Led Zeppelin 
           also rated this highly
   
   [▶ Play] [⭐ Rate] [+ Add to Playlist]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

2. 🎸 Livin' on a Prayer
   Artist: Bon Jovi | Album: Slippery When Wet
   Genre: Rock | Year: 1986 | Duration: 4:09
   Confidence: 89% ██████████████████░░
   
   💡 Why: Matches your Rock preference and popular 
           among similar users
   
   [▶ Play] [⭐ Rate] [+ Add to Playlist]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

3. 🎵 Go Your Own Way
   Artist: Fleetwood Mac | Album: Rumours
   Genre: Rock | Year: 1977 | Duration: 3:38
   Confidence: 87% █████████████████░░░
   
   💡 Why: Highly rated by users with similar 
           taste profiles
   
   [▶ Play] [⭐ Rate] [+ Add to Playlist]

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

[← Previous] [Refresh] [Next →]
```

## Sample Genre Statistics

```
GENRE DISTRIBUTION IN DATABASE
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Rock            ████████████████████████████████████████████ 22 songs (44%)
Jazz            ████████████████████ 10 songs (20%)
Pop             ██████████████ 7 songs (14%)
Soul            ████████ 4 songs (8%)
Grunge          ████ 2 songs (4%)
Funk            ████ 2 songs (4%)
Folk Rock       ████ 2 songs (4%)
Hip Hop         ██ 1 song (2%)
Big Band        ██ 1 song (2%)
Synth-pop       ██ 1 song (2%)
Country Rap     ██ 1 song (2%)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

MOST POPULAR SONGS (by rating count & score)
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

1. Blinding Lights - The Weeknd (98/100)
2. Billie Jean - Michael Jackson (98/100)
3. Stairway to Heaven - Led Zeppelin (97/100)
4. Hey Jude - The Beatles (97/100)
5. Uptown Funk - Mark Ronson ft. Bruno Mars (97/100)
```

## Terminal Command Examples

### Loading Data
```bash
$ python scripts/load_data.py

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

### Starting the Server
```bash
$ flask run
 * Environment: development
 * Debug mode: on
 * Running on http://127.0.0.1:5000
 * Restarting with stat
 * Debugger is active!
 * Debugger PIN: 123-456-789

[2024-06-15 14:30:15] INFO: Database connected
[2024-06-15 14:30:15] INFO: Server started successfully
[2024-06-15 14:30:20] INFO: GET /api/songs - 200 OK
[2024-06-15 14:30:25] INFO: POST /api/auth/login - 200 OK
[2024-06-15 14:30:30] INFO: GET /api/recommendations/1 - 200 OK
```
