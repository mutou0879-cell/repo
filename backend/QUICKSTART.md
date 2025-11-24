# Quick Start Guide

Get the Music API up and running in 2 minutes!

## Prerequisites

- Node.js (v14 or higher)
- npm

## Installation & Startup

```bash
cd backend
npm install
npm run dev
```

That's it! The server will:
- ✅ Start on http://localhost:3000
- ✅ Create a SQLite database
- ✅ Automatically seed with 20 tracks, 3 users, and 5 ratings

## Test the API

```bash
# Get API info
curl http://localhost:3000/

# List tracks
curl http://localhost:3000/api/tracks

# Get track details
curl http://localhost:3000/api/tracks/1

# Submit a rating
curl -X POST http://localhost:3000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "track_id": 5, "rating": 5}'

# Get user ratings
curl http://localhost:3000/api/ratings/user/1

# Get recommendations
curl http://localhost:3000/api/recommendations/1
```

## Available Scripts

```bash
npm run dev    # Start the server
npm run seed   # Reseed the database
```

## What's Included

- **20 Classic Tracks**: Queen, The Beatles, Led Zeppelin, Michael Jackson, and more
- **3 Sample Users**: Pre-configured test users
- **5 Initial Ratings**: Example rating data

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/tracks` | List tracks (paginated) |
| GET | `/api/tracks/:id` | Get track details |
| POST | `/api/ratings` | Create rating |
| PUT | `/api/ratings/:id` | Update rating |
| DELETE | `/api/ratings/:id` | Delete rating |
| GET | `/api/ratings/user/:userId` | User's ratings |
| GET | `/api/recommendations/:userId` | Get recommendations |

## Next Steps

- Read the full [README.md](README.md) for detailed documentation
- Check [openapi.yaml](openapi.yaml) for complete API specification
- Explore filtering: `?genre=Rock`, `?artist=Beatles`, `?search=love`
- Try pagination: `?page=2&limit=5`

## Need Help?

See [README.md](README.md) for:
- Complete API documentation
- Request/response examples
- Error handling
- Data models
- Validation rules
