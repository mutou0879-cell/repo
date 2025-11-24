# How to Run and Test the Collaborative Filtering System

This guide shows how to verify the complete CF implementation.

## Prerequisites

```bash
# Ensure you're in the project directory
cd /home/engine/project

# Activate virtual environment (create if needed)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install flask flask-cors numpy pandas
```

## Step 1: Load Demo Data

```bash
python scripts/load_data.py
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
✓ Data loading completed successfully!
```

## Step 2: Run Unit Tests

```bash
python -m unittest discover tests/ -v
```

**Expected Output:**
```
test_identical_ratings ... ok
test_no_common_items ... ok
test_opposite_ratings ... ok
...
----------------------------------------------------------------------
Ran 35 tests in 0.006s

OK
```

**All 35 tests should PASS ✅**

## Step 3: Run Integration Test

```bash
python test_api.py
```

**Expected Output:**
Shows recommendations for all 5 demo users using both user-based and item-based CF.

Example:
```
============================================================
User: alice_music (ID: 1)
Favorite Genres: Rock|Pop
------------------------------------------------------------
Number of songs rated: 5

User-Based CF Recommendations:
------------------------------------------------------------
1. Smells Like Teen Spirit - Nirvana
   Genre: Grunge, Predicted Rating: 5.00
2. Born to Run - Bruce Springsteen
   Genre: Rock, Predicted Rating: 5.00
...
```

## Step 4: Start the Flask API

```bash
python app.py
```

**Expected Output:**
```
* Serving Flask app 'app'
* Running on http://127.0.0.1:5000
```

## Step 5: Test API Endpoints

Open a new terminal and run:

### Test Health Check

```bash
curl http://localhost:5000/api/health
```

**Expected:**
```json
{"status": "healthy", "service": "music-recommendation-api", "version": "1.0.0"}
```

### Test Recommendations for User 1 (Alice)

```bash
curl "http://localhost:5000/api/recommendations?userId=1&num=5" | python -m json.tool
```

**Expected:**
```json
{
  "success": true,
  "user_id": 1,
  "algorithm": "user",
  "count": 5,
  "recommendations": [
    {
      "song_id": 3,
      "predicted_rating": 5.0,
      "title": "Smells Like Teen Spirit",
      "artist": "Nirvana",
      "genre": "Grunge",
      "year": 1991
    },
    ...
  ]
}
```

### Test Item-Based Algorithm

```bash
curl "http://localhost:5000/api/recommendations?userId=1&algorithm=item&num=3" | python -m json.tool
```

### Test with Custom Parameters

```bash
curl "http://localhost:5000/api/recommendations?userId=2&similarityMetric=pearson&minSimilarity=0.3&num=5" | python -m json.tool
```

### Test Adding a Rating

```bash
curl -X POST http://localhost:5000/api/ratings \
  -H "Content-Type: application/json" \
  -d '{"user_id": 1, "song_id": 41, "rating": 5}' | python -m json.tool
```

**Expected:**
```json
{
  "success": true,
  "rating_id": 26,
  "message": "Rating added successfully"
}
```

### Test User Ratings

```bash
curl "http://localhost:5000/api/user/1/ratings" | python -m json.tool
```

### Test Songs by Genre

```bash
curl "http://localhost:5000/api/songs?genre=Rock" | python -m json.tool
```

## Verification Checklist

- [ ] Data loads successfully (5 users, 50 songs, 25 ratings)
- [ ] All 35 unit tests pass
- [ ] Integration test shows recommendations for all users
- [ ] Flask server starts without errors
- [ ] `/api/health` endpoint responds
- [ ] User-based CF returns recommendations
- [ ] Item-based CF returns recommendations
- [ ] Can add new ratings via POST
- [ ] Recommendations update after new rating
- [ ] Custom parameters work (similarity metric, thresholds)
- [ ] Error handling works (invalid user ID, etc.)

## Common Issues and Solutions

### Issue: No recommendations returned

**Solution:** Use more lenient parameters:
```bash
curl "http://localhost:5000/api/recommendations?userId=1&minCommonItems=1&minCommonUsers=1"
```

### Issue: Database not found

**Solution:** Reload the data:
```bash
rm -f music_recommendations.db
python scripts/load_data.py
```

### Issue: Port already in use

**Solution:** Stop existing process:
```bash
pkill -f "python app.py"
# Or use a different port by editing app.py
```

### Issue: Module not found

**Solution:** Ensure virtual environment is activated and dependencies installed:
```bash
source venv/bin/activate
pip install flask flask-cors numpy pandas
```

## Performance Benchmarks

With demo data (5 users, 50 songs, 25 ratings):

- **Similarity computation:** < 1ms
- **User-based recommendations:** < 5ms
- **Item-based recommendations:** < 5ms
- **API response time:** < 50ms

## Expected Test Results Summary

| Test Category | Tests | Status |
|--------------|-------|--------|
| Cosine Similarity | 5 | ✅ PASS |
| Pearson Correlation | 5 | ✅ PASS |
| Similarity Matrix | 3 | ✅ PASS |
| Most Similar | 2 | ✅ PASS |
| User-Based CF | 6 | ✅ PASS |
| Item-Based CF | 5 | ✅ PASS |
| Recommender API | 3 | ✅ PASS |
| Config | 2 | ✅ PASS |
| Real Data | 3 | ✅ PASS |
| **Total** | **35** | **✅ ALL PASS** |

## Next Steps After Verification

1. Review `docs/API.md` for complete API documentation
2. Read `docs/ALGORITHM.md` for algorithm details
3. See `docs/QUICKSTART_CF.md` for usage examples
4. Check `CF_IMPLEMENTATION_SUMMARY.md` for feature overview

## Questions?

- Check troubleshooting in `docs/ALGORITHM.md`
- Review test examples in `tests/` directory
- See API examples in `docs/API.md`

---

**All tests should pass. If any fail, please report the issue with the test output.**
