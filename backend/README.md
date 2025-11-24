# Music API Backend

A RESTful API server for managing music catalog, user ratings, and recommendations built with Express.js and SQLite.

## Features

- 🎵 **Music Catalog**: Browse and search through a paginated music collection
- ⭐ **User Ratings**: Submit, update, and view ratings for tracks
- 📊 **Rating History**: Track user's rating history with detailed information
- 🎯 **Recommendations**: Get personalized music recommendations (placeholder algorithm)
- 🗄️ **SQLite Database**: Lightweight, file-based database with automatic seeding
- ✅ **Validation**: Request/response validation with detailed error messages
- 🛡️ **Error Handling**: Comprehensive error handling middleware

## Installation

```bash
cd backend
npm install
```

## Usage

### Start the server

```bash
npm run dev
```

The server will start on port 3000 (configurable via PORT environment variable) and automatically seed the database with sample data if it's empty.

### Manual database seeding

To reset and reseed the database:

```bash
npm run seed
```

## API Endpoints

### Root Endpoint

**GET /** - API information and endpoint documentation

```bash
curl http://localhost:3000/
```

### Health Check

**GET /health** - Server health status

```bash
curl http://localhost:3000/health
```

### Music Catalog

#### Get Tracks (Paginated)

**GET /api/tracks**

Query parameters:
- `page` (optional, default: 1) - Page number
- `limit` (optional, default: 10, max: 100) - Items per page
- `artist` (optional) - Filter by artist name (partial match)
- `genre` (optional) - Filter by genre (partial match)
- `year` (optional) - Filter by release year (exact match)
- `search` (optional) - Search in title, artist, or album

Example:
```bash
# Get first page with 10 tracks
curl http://localhost:3000/api/tracks

# Get page 2 with 5 tracks per page
curl "http://localhost:3000/api/tracks?page=2&limit=5"

# Filter by genre
curl "http://localhost:3000/api/tracks?genre=Rock"

# Search tracks
curl "http://localhost:3000/api/tracks?search=Beatles"
```

Response:
```json
{
  "data": [
    {
      "id": 1,
      "title": "Bohemian Rhapsody",
      "artist": "Queen",
      "album": "A Night at the Opera",
      "genre": "Rock",
      "duration": 354,
      "year": 1975,
      "popularity": 95,
      "created_at": "2024-01-01T00:00:00.000Z"
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 10,
    "total": 20,
    "totalPages": 2,
    "hasNext": true,
    "hasPrev": false
  }
}
```

#### Get Track by ID

**GET /api/tracks/:id**

Example:
```bash
curl http://localhost:3000/api/tracks/1
```

Response:
```json
{
  "id": 1,
  "title": "Bohemian Rhapsody",
  "artist": "Queen",
  "album": "A Night at the Opera",
  "genre": "Rock",
  "duration": 354,
  "year": 1975,
  "popularity": 95,
  "created_at": "2024-01-01T00:00:00.000Z",
  "ratings": {
    "average": 4.5,
    "count": 2
  }
}
```

### Ratings

#### Create Rating

**POST /api/ratings**

Request body:
```json
{
  "user_id": 1,
  "track_id": 5,
  "rating": 5
}
```

Example:
```bash
curl -X POST http://localhost:3000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "track_id": 5, "rating": 5}'
```

Response:
```json
{
  "message": "Rating created successfully",
  "data": {
    "id": 6,
    "user_id": 1,
    "track_id": 5,
    "rating": 5,
    "created_at": "2024-01-20T10:30:00.000Z",
    "updated_at": "2024-01-20T10:30:00.000Z"
  }
}
```

#### Update Rating

**PUT /api/ratings/:id**

Request body:
```json
{
  "rating": 4
}
```

Example:
```bash
curl -X PUT http://localhost:3000/api/ratings/1 \
  -H "Content-Type: application/json" \
  -d '{"rating": 4}'
```

Response:
```json
{
  "message": "Rating updated successfully",
  "data": {
    "id": 1,
    "user_id": 1,
    "track_id": 1,
    "rating": 4,
    "created_at": "2024-01-15T10:30:00.000Z",
    "updated_at": "2024-01-20T11:00:00.000Z"
  }
}
```

#### Delete Rating

**DELETE /api/ratings/:id**

Example:
```bash
curl -X DELETE http://localhost:3000/api/ratings/1
```

Response:
```json
{
  "message": "Rating deleted successfully"
}
```

#### Get User Ratings

**GET /api/ratings/user/:userId**

Query parameters:
- `page` (optional, default: 1) - Page number
- `limit` (optional, default: 10, max: 100) - Items per page

Example:
```bash
# Get all ratings for user 1
curl http://localhost:3000/api/ratings/user/1

# Get paginated ratings
curl "http://localhost:3000/api/ratings/user/1?page=1&limit=5"
```

Response:
```json
{
  "data": [
    {
      "id": 1,
      "user_id": 1,
      "track_id": 1,
      "rating": 5,
      "created_at": "2024-01-15T10:30:00.000Z",
      "updated_at": "2024-01-15T10:30:00.000Z",
      "title": "Bohemian Rhapsody",
      "artist": "Queen",
      "album": "A Night at the Opera",
      "genre": "Rock",
      "duration": 354,
      "year": 1975
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 10,
    "total": 2,
    "totalPages": 1,
    "hasNext": false,
    "hasPrev": false
  }
}
```

### Recommendations

#### Get Recommendations for User

**GET /api/recommendations/:userId**

Query parameters:
- `limit` (optional, default: 10) - Number of recommendations

Example:
```bash
curl http://localhost:3000/api/recommendations/1
```

Response:
```json
{
  "message": "Recommendations generated based on user ratings and popular tracks",
  "note": "This is a placeholder recommendation algorithm. A production system would use collaborative filtering or machine learning.",
  "data": [
    {
      "id": 4,
      "title": "Stairway to Heaven",
      "artist": "Led Zeppelin",
      "album": "Led Zeppelin IV",
      "genre": "Rock",
      "duration": 482,
      "year": 1971,
      "popularity": 93,
      "created_at": "2024-01-01T00:00:00.000Z"
    }
  ],
  "metadata": {
    "user_id": 1,
    "total_user_ratings": 2,
    "recommendation_count": 10
  }
}
```

## Data Models

### Users

```sql
CREATE TABLE users (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  username TEXT NOT NULL UNIQUE,
  email TEXT NOT NULL UNIQUE,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

### Tracks

```sql
CREATE TABLE tracks (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  title TEXT NOT NULL,
  artist TEXT NOT NULL,
  album TEXT,
  genre TEXT,
  duration INTEGER,
  year INTEGER,
  popularity INTEGER DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

### Ratings

```sql
CREATE TABLE ratings (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  user_id INTEGER NOT NULL,
  track_id INTEGER NOT NULL,
  rating INTEGER NOT NULL CHECK(rating >= 1 AND rating <= 5),
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
  FOREIGN KEY (track_id) REFERENCES tracks(id) ON DELETE CASCADE,
  UNIQUE(user_id, track_id)
);
```

## Validation Rules

### Rating Submission
- `user_id`: Must be a positive integer
- `track_id`: Must be a positive integer
- `rating`: Must be an integer between 1 and 5

### Pagination
- `page`: Must be a positive integer (default: 1)
- `limit`: Must be between 1 and 100 (default: 10)

### IDs
- All ID parameters must be positive integers

## Error Responses

The API returns consistent error responses:

```json
{
  "error": "Error type",
  "message": "Detailed error message",
  "details": ["Validation error 1", "Validation error 2"]
}
```

Common HTTP status codes:
- `200 OK` - Successful request
- `201 Created` - Resource created successfully
- `400 Bad Request` - Validation error
- `404 Not Found` - Resource not found
- `409 Conflict` - Duplicate resource
- `500 Internal Server Error` - Server error

## Database

The API uses SQLite with the following features:
- Automatic schema initialization
- Foreign key constraints
- Indexes on frequently queried columns
- WAL mode for better concurrency
- Automatic seeding on first run

Database file location: `backend/music.db`

## Seed Data

The application includes 20 classic tracks from various genres:
- Rock (Queen, Led Zeppelin, The Beatles, etc.)
- Pop (John Lennon, Michael Jackson, etc.)
- Soul (Marvin Gaye, Aretha Franklin)
- Alternative (Radiohead, Nirvana)
- And more...

Seed data is automatically loaded when the server starts with an empty database.

## Technology Stack

- **Node.js** - JavaScript runtime
- **Express.js** - Web framework
- **better-sqlite3** - SQLite database driver
- **cors** - Cross-origin resource sharing

## Project Structure

```
backend/
├── src/
│   ├── app.js                 # Express app configuration
│   ├── server.js              # Server entry point
│   ├── database/
│   │   ├── db.js              # Database connection and schema
│   │   └── seed.js            # Seeding logic
│   ├── routes/
│   │   ├── tracks.js          # Track endpoints
│   │   ├── ratings.js         # Rating endpoints
│   │   └── recommendations.js # Recommendation endpoints
│   └── middleware/
│       ├── validation.js      # Request validation
│       └── errorHandler.js    # Error handling
├── data/
│   └── seed-data.json         # Sample music dataset
├── package.json
└── README.md
```

## Development

The server automatically reloads the database schema and seeds data if the database is empty. For development purposes, you can:

1. Delete the database file: `rm backend/music.db`
2. Restart the server: `npm run dev`

Or use the seed script directly:
```bash
npm run seed
```

## Future Enhancements

- User authentication and authorization
- Advanced recommendation algorithms (collaborative filtering, content-based)
- Playlist management
- Track playback history
- Social features (following users, sharing playlists)
- Full-text search
- Rate limiting
- Caching layer
- API versioning
- OpenAPI/Swagger documentation
