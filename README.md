# Music API Project

A full-featured music catalog and recommendation system with RESTful API backend.

## Project Structure

```
├── backend/          # Express.js API server with SQLite database
│   ├── src/          # Source code
│   ├── data/         # Seed data
│   └── README.md     # Backend documentation
```

## Quick Start

### Backend Setup

```bash
cd backend
npm install
npm run dev
```

The API server will start on http://localhost:3000 with automatically seeded data.

## Features

- 🎵 **Music Catalog Management** - Browse 20+ classic tracks with pagination and filtering
- ⭐ **User Ratings System** - Submit, update, and delete track ratings
- 📊 **Rating History** - View complete user rating history
- 🎯 **Recommendations** - Get personalized music recommendations
- 🗄️ **SQLite Database** - Lightweight, persistent data storage
- ✅ **Input Validation** - Comprehensive request validation
- 🛡️ **Error Handling** - Robust error handling with meaningful messages

## Documentation

For detailed API documentation, see [backend/README.md](backend/README.md)

## Technology Stack

- **Backend**: Node.js, Express.js
- **Database**: SQLite with better-sqlite3
- **Validation**: Custom middleware
- **CORS**: Enabled for cross-origin requests

## API Endpoints

- `GET /api/tracks` - List tracks with pagination and filters
- `GET /api/tracks/:id` - Get track details with ratings
- `POST /api/ratings` - Submit a new rating
- `PUT /api/ratings/:id` - Update an existing rating
- `DELETE /api/ratings/:id` - Delete a rating
- `GET /api/ratings/user/:userId` - Get user rating history
- `GET /api/recommendations/:userId` - Get personalized recommendations

## Development

The project uses automatic database seeding on first run. To manually reseed:

```bash
cd backend
npm run seed
```

## License

MIT
