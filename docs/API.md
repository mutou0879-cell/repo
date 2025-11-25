# Music Recommendation System API Documentation

## Base URL

```
http://localhost:5000/api
```

## Endpoints

### Health Check

**GET /api/health**

Check if the API is running.

**Response:**
```json
{
  "status": "healthy",
  "service": "music-recommendation-api",
  "version": "1.0.0"
}
```

---

### Get All Users

**GET /api/users**

Retrieve all registered users.

**Response:**
```json
{
  "success": true,
  "count": 5,
  "users": [
    {
      "user_id": 1,
      "username": "alice_music",
      "email": "alice@example.com",
      "join_date": "2023-01-15",
      "favorite_genres": "Rock|Pop"
    }
  ]
}
```

---

### Get All Songs

**GET /api/songs**

Retrieve all songs, optionally filtered by genre.

**Query Parameters:**
- `genre` (optional): Filter songs by genre (e.g., "Rock", "Jazz", "Pop")

**Example:**
```bash
curl "http://localhost:5000/api/songs?genre=Rock"
```

**Response:**
```json
{
  "success": true,
  "count": 22,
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
  ]
}
```

---

### Get/Add Ratings

#### Get All Ratings

**GET /api/ratings**

Retrieve all ratings in the system.

**Response:**
```json
{
  "success": true,
  "count": 25,
  "ratings": [
    {
      "user_id": 1,
      "song_id": 1,
      "rating": 5.0
    }
  ]
}
```

#### Add a Rating

**POST /api/ratings**

Add or update a user's rating for a song.

**Request Body:**
```json
{
  "user_id": 1,
  "song_id": 11,
  "rating": 5
}
```

**Validation:**
- `user_id`: Required, integer
- `song_id`: Required, integer
- `rating`: Required, number between 1 and 5

**Response (Success):**
```json
{
  "success": true,
  "rating_id": 26,
  "message": "Rating added successfully"
}
```

**Response (Error):**
```json
{
  "success": false,
  "error": "Rating must be between 1 and 5"
}
```

**Example:**
```bash
curl -X POST http://localhost:5000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "song_id": 11, "rating": 5}'
```

---

### Get User Ratings

**GET /api/user/{user_id}/ratings**

Get all ratings by a specific user with enriched song information.

**Path Parameters:**
- `user_id`: User ID

**Example:**
```bash
curl "http://localhost:5000/api/user/1/ratings"
```

**Response:**
```json
{
  "success": true,
  "user_id": 1,
  "count": 5,
  "ratings": [
    {
      "song_id": 1,
      "rating": 5.0,
      "title": "Bohemian Rhapsody",
      "artist": "Queen",
      "genre": "Rock"
    }
  ]
}
```

---

### Get Recommendations (Main Endpoint)

**GET /api/recommendations**

Generate personalized music recommendations using collaborative filtering.

**Query Parameters:**

| Parameter | Type | Required | Default | Description |
|-----------|------|----------|---------|-------------|
| `userId` | integer | **Yes** | - | User ID to generate recommendations for |
| `num` | integer | No | 10 | Number of recommendations to return |
| `algorithm` | string | No | 'user' | CF algorithm: 'user' or 'item' |
| `minCommonItems` | integer | No | 2 | Min songs in common for user similarity |
| `minCommonUsers` | integer | No | 2 | Min users in common for item similarity |
| `similarityMetric` | string | No | 'cosine' | Similarity metric: 'cosine' or 'pearson' |
| `minSimilarity` | float | No | 0.0 | Minimum similarity threshold |

**Examples:**

**Basic user-based recommendations:**
```bash
curl "http://localhost:5000/api/recommendations?userId=1&num=10"
```

**Item-based with custom parameters:**
```bash
curl "http://localhost:5000/api/recommendations?userId=1&algorithm=item&num=5&minCommonUsers=1"
```

**Pearson correlation with threshold:**
```bash
curl "http://localhost:5000/api/recommendations?userId=2&similarityMetric=pearson&minSimilarity=0.5"
```

**Response:**
```json
{
  "success": true,
  "user_id": 1,
  "algorithm": "user",
  "config": {
    "min_common_items": 2,
    "min_common_users": 2,
    "similarity_metric": "cosine",
    "min_similarity_threshold": 0.0
  },
  "count": 10,
  "recommendations": [
    {
      "song_id": 41,
      "predicted_rating": 4.85,
      "title": "Born to Run",
      "artist": "Bruce Springsteen",
      "album": "Born to Run",
      "genre": "Rock",
      "year": 1975,
      "popularity_score": 91
    },
    {
      "song_id": 23,
      "predicted_rating": 4.72,
      "title": "Don't Stop Believin'",
      "artist": "Journey",
      "album": "Escape",
      "genre": "Rock",
      "year": 1981,
      "popularity_score": 94
    }
  ]
}
```

**Error Responses:**

**Missing userId:**
```json
{
  "success": false,
  "error": "Missing required parameter: userId"
}
```

**User not found:**
```json
{
  "success": false,
  "error": "User 999 not found or has no ratings"
}
```

**Invalid algorithm:**
```json
{
  "success": false,
  "error": "algorithm must be 'user' or 'item'"
}
```

---

## Algorithm Details

### User-Based Collaborative Filtering

Finds users similar to the target user and recommends songs that similar users have rated highly.

**When to use:**
- You have many users with overlapping tastes
- You want "people like you also enjoyed..." style recommendations

**Advantages:**
- Intuitive and explainable
- Works well with diverse user base
- Can discover unexpected items

**Disadvantages:**
- Slower with many users
- Cold start problem for new users
- Requires user overlap

### Item-Based Collaborative Filtering

Finds songs similar to those the user has rated highly and recommends those similar songs.

**When to use:**
- Your item catalog is more stable than user base
- You want "if you liked this, you'll like that..." recommendations

**Advantages:**
- Faster with large user bases
- More stable (items don't change)
- Better for sparse data

**Disadvantages:**
- Less diversity in recommendations
- Requires item overlap
- Can create filter bubbles

### Similarity Metrics

#### Cosine Similarity
- Range: [0, 1] for positive ratings
- Measures angle between rating vectors
- Good for general use cases
- Fast to compute

#### Pearson Correlation
- Range: [-1, 1]
- Accounts for different rating scales
- Better when users rate differently
- Slower to compute

---

## Configuration

### Environment Variables

Set these in a `.env` file or environment:

```bash
# Database
DB_PATH=music_recommendations.db

# Collaborative Filtering
MIN_COMMON_ITEMS=2
MIN_COMMON_USERS=2
SIMILARITY_METRIC=cosine
DEFAULT_NUM_RECOMMENDATIONS=10
MIN_SIMILARITY_THRESHOLD=0.0

# Flask
FLASK_DEBUG=0
```

### Tuning Recommendations

**For more recommendations:**
- Decrease `minCommonItems` / `minCommonUsers` (try 1)
- Decrease `minSimilarity` (try 0.0)
- Increase `num`

**For higher quality recommendations:**
- Increase `minCommonItems` / `minCommonUsers` (try 3-5)
- Increase `minSimilarity` (try 0.3-0.7)
- Try both algorithms and compare

**For sparse data:**
- Use item-based algorithm
- Set `minCommonUsers=1`
- Use `cosine` similarity

---

## Example Workflows

### 1. New User Exploration

```bash
# 1. Get list of songs
curl "http://localhost:5000/api/songs"

# 2. Rate some songs
curl -X POST http://localhost:5000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 6, "song_id": 1, "rating": 5}'

curl -X POST http://localhost:5000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 6, "song_id": 6, "rating": 5}'

curl -X POST http://localhost:5000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 6, "song_id": 14, "rating": 4}'

# 3. Get recommendations (use lenient settings for few ratings)
curl "http://localhost:5000/api/recommendations?userId=6&num=10&minCommonItems=1"
```

### 2. Compare Algorithms

```bash
# Get user-based recommendations
curl "http://localhost:5000/api/recommendations?userId=1&algorithm=user&num=5" \
  | python -m json.tool

# Get item-based recommendations
curl "http://localhost:5000/api/recommendations?userId=1&algorithm=item&num=5" \
  | python -m json.tool
```

### 3. Experiment with Similarity

```bash
# Cosine similarity
curl "http://localhost:5000/api/recommendations?userId=1&similarityMetric=cosine" \
  | python -m json.tool

# Pearson correlation
curl "http://localhost:5000/api/recommendations?userId=1&similarityMetric=pearson" \
  | python -m json.tool
```

---

## Testing

### Load Demo Data

```bash
python scripts/load_data.py
```

### Run Tests

```bash
# Unit tests for similarity computation
python -m unittest tests.test_similarity -v

# Unit tests for recommendations
python -m unittest tests.test_recommendations -v

# Integration test
python test_api.py
```

### Start Server

```bash
python app.py
```

The server will start on `http://localhost:5000`.

---

## Error Handling

All endpoints return consistent error responses:

```json
{
  "success": false,
  "error": "Description of the error"
}
```

Common HTTP status codes:
- `200`: Success
- `201`: Created (for POST requests)
- `400`: Bad request (invalid parameters)
- `404`: Not found (user/song doesn't exist)
- `500`: Server error

---

## Performance Tips

1. **Cache Recommendations:** Compute recommendations offline and cache them
2. **Precompute Similarities:** Calculate similarity matrices periodically
3. **Use Item-Based for Scale:** Better performance with many users
4. **Index Database:** Ensure user_id and song_id are indexed
5. **Limit Results:** Don't request too many recommendations at once

---

## Further Reading

- [Algorithm Documentation](ALGORITHM.md) - Detailed algorithm explanation
- [Project Structure](../PROJECT_STRUCTURE.md) - Codebase organization
- [README](../README.md) - Main documentation

---

## Support

For issues or questions:
1. Check the [Troubleshooting](ALGORITHM.md#troubleshooting) section
2. Review the [demo guide](../README.md#demo-scenario)
3. Check test examples in `tests/` directory
