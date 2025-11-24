# Collaborative Filtering Quickstart Guide

This guide gets you started with the collaborative filtering recommendation system in 5 minutes.

## Installation

```bash
# 1. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 2. Install dependencies
pip install flask flask-cors numpy pandas

# 3. Load demo data
python scripts/load_data.py
```

## Run the Server

```bash
python app.py
```

Server starts on http://localhost:5000

## Test Recommendations

### Get Recommendations for Alice (Rock/Pop Fan)

```bash
curl "http://localhost:5000/api/recommendations?userId=1&num=5"
```

### Try Different Algorithms

**User-based (default):**
```bash
curl "http://localhost:5000/api/recommendations?userId=1&algorithm=user"
```

**Item-based:**
```bash
curl "http://localhost:5000/api/recommendations?userId=1&algorithm=item"
```

### Add a Rating

```bash
curl -X POST http://localhost:5000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "song_id": 41, "rating": 5}'
```

### See Updated Recommendations

```bash
curl "http://localhost:5000/api/recommendations?userId=1&num=5"
```

## Test All Users

```bash
python test_api.py
```

This will show recommendations for all 5 demo users.

## Run Tests

```bash
# All tests
python -m unittest discover tests/ -v

# Specific tests
python -m unittest tests.test_similarity -v
python -m unittest tests.test_recommendations -v
```

## Configuration

Create a `.env` file to customize:

```bash
# Database
DB_PATH=music_recommendations.db

# Collaborative Filtering Parameters
MIN_COMMON_ITEMS=1          # Lower = more recommendations
MIN_COMMON_USERS=1
SIMILARITY_METRIC=cosine    # or 'pearson'
DEFAULT_NUM_RECOMMENDATIONS=10
MIN_SIMILARITY_THRESHOLD=0.0
```

## API Endpoints

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/health` | GET | Health check |
| `/api/users` | GET | List all users |
| `/api/songs` | GET | List all songs (optional ?genre filter) |
| `/api/ratings` | GET/POST | Get all ratings or add new rating |
| `/api/recommendations` | GET | Get recommendations (requires ?userId) |
| `/api/user/{id}/ratings` | GET | Get user's ratings with song details |

## Quick Examples

### 1. Explore Songs

```bash
# All songs
curl "http://localhost:5000/api/songs"

# Only Rock songs
curl "http://localhost:5000/api/songs?genre=Rock"
```

### 2. See What a User Has Rated

```bash
curl "http://localhost:5000/api/user/1/ratings"
```

### 3. Get Recommendations with Custom Settings

```bash
# More lenient (good for sparse data)
curl "http://localhost:5000/api/recommendations?userId=1&minCommonItems=1&num=10"

# Stricter similarity
curl "http://localhost:5000/api/recommendations?userId=1&minSimilarity=0.5"

# Use Pearson correlation
curl "http://localhost:5000/api/recommendations?userId=1&similarityMetric=pearson"
```

## Demo Users

| Username | ID | Favorite Genres | Rated Songs |
|----------|----|-----------------| ------------|
| alice_music | 1 | Rock, Pop | 5 |
| bob_beats | 2 | Jazz, Soul | 5 |
| charlie_tunes | 3 | Hip Hop, Funk | 5 |
| diana_songs | 4 | Pop, Soul | 5 |
| evan_melody | 5 | Rock, Grunge | 5 |

## Understanding Results

**Predicted Rating**: How much the algorithm thinks the user will like the song (1-5 scale)

**Algorithm**:
- **user-based**: "Users similar to you liked this"
- **item-based**: "Similar to songs you liked"

**Higher predicted ratings = stronger recommendations**

## Troubleshooting

### No recommendations returned

Try more lenient settings:
```bash
curl "http://localhost:5000/api/recommendations?userId=1&minCommonItems=1&minCommonUsers=1"
```

### Database not found

Reload data:
```bash
python scripts/load_data.py
```

### Port already in use

Change port:
```bash
# Edit app.py, change port=5000 to port=5001
# Or kill the process:
pkill -f "python app.py"
```

## Next Steps

- Read [ALGORITHM.md](ALGORITHM.md) for detailed algorithm explanations
- See [API.md](API.md) for complete API documentation
- Review [../README.md](../README.md) for full project documentation
- Explore test examples in `tests/` directory

## Quick Reference

```bash
# Setup
python3 -m venv venv && source venv/bin/activate
pip install flask flask-cors numpy pandas
python scripts/load_data.py

# Run
python app.py

# Test
python test_api.py
python -m unittest discover tests/ -v

# Query
curl "http://localhost:5000/api/recommendations?userId=1"
```

---

**Ready to dive deeper?** Check out [ALGORITHM.md](ALGORITHM.md) for implementation details and extension examples!
