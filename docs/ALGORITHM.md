# Collaborative Filtering Algorithm Documentation

## Overview

This music recommendation system implements collaborative filtering (CF) using both **user-based** and **item-based** approaches. Collaborative filtering leverages the wisdom of the crowd by finding patterns in user ratings to generate personalized recommendations.

## Table of Contents

- [Algorithm Types](#algorithm-types)
- [Similarity Metrics](#similarity-metrics)
- [User-Based Collaborative Filtering](#user-based-collaborative-filtering)
- [Item-Based Collaborative Filtering](#item-based-collaborative-filtering)
- [Hyperparameters](#hyperparameters)
- [API Usage](#api-usage)
- [Extending the Algorithm](#extending-the-algorithm)
- [Performance Considerations](#performance-considerations)

## Algorithm Types

### User-Based Collaborative Filtering

User-based CF finds users similar to the target user and recommends songs that similar users have rated highly.

**Use case:** Best when you have many users with overlapping tastes and want to leverage "people like you also enjoyed..." recommendations.

### Item-Based Collaborative Filtering

Item-based CF finds songs similar to those the target user has rated highly and recommends those similar songs.

**Use case:** Best when your item catalog is more stable than your user base, and you want "if you liked this, you'll like that..." recommendations.

## Similarity Metrics

### Cosine Similarity

Measures the cosine of the angle between two rating vectors. Range: [0, 1] for positive ratings.

**Formula:**
```
similarity(A, B) = (A · B) / (||A|| × ||B||)
```

**Characteristics:**
- Does not account for rating scale differences between users
- Focuses on rating patterns rather than absolute values
- Always positive for positive ratings
- Efficient to compute

**When to use:** When you care about rating patterns and want a straightforward similarity measure.

### Pearson Correlation

Measures the linear correlation between two rating vectors, accounting for mean-centering.

**Formula:**
```
correlation(A, B) = Σ((Ai - mean(A)) × (Bi - mean(B))) / (σA × σB)
```

**Characteristics:**
- Range: [-1, 1]
- Accounts for different rating scales between users
- Centers ratings around each user's mean
- Can capture inverse relationships

**When to use:** When users have different rating scales (some rate generously, others strictly).

## User-Based Collaborative Filtering

### Algorithm Steps

1. **Build User Similarity Matrix**
   - For each pair of users with at least `min_common_items` rated songs
   - Compute similarity using the chosen metric (cosine or Pearson)
   - Store similarity scores in a matrix

2. **Find Similar Users**
   - For the target user, retrieve all similar users
   - Filter by `min_similarity_threshold`
   - Sort by similarity score descending

3. **Generate Recommendations**
   - For each song the target user hasn't rated:
     - Compute weighted average of ratings from similar users
     - Weight each rating by the similarity to that user
   - Sort songs by predicted rating descending
   - Return top N songs

### Prediction Formula

```
predicted_rating(user, song) = Σ(similarity(user, similar_user) × rating(similar_user, song)) 
                                / Σ|similarity(user, similar_user)|
```

### Example

**Scenario:** User Alice (ID: 1) loves rock music and has rated:
- "Bohemian Rhapsody" → 5 stars
- "Stairway to Heaven" → 5 stars  
- "Hey Jude" → 4 stars

**Process:**
1. Find users similar to Alice (e.g., User Bob who also loves rock)
2. Check what songs Bob rated that Alice hasn't
3. Predict Alice's rating based on Bob's ratings, weighted by similarity
4. Recommend highest predicted songs

## Item-Based Collaborative Filtering

### Algorithm Steps

1. **Build Item Similarity Matrix**
   - For each pair of songs with at least `min_common_users` ratings
   - Compute similarity based on user rating patterns
   - Store similarity scores in a matrix

2. **Generate Recommendations**
   - For songs the target user has rated highly:
     - Find similar songs they haven't rated
     - Predict rating based on similarity to rated songs
   - Sort songs by predicted rating descending
   - Return top N songs

### Prediction Formula

```
predicted_rating(user, song) = Σ(similarity(song, rated_song) × rating(user, rated_song))
                                / Σ|similarity(song, rated_song)|
```

### Example

**Scenario:** User Alice rated "Bohemian Rhapsody" with 5 stars.

**Process:**
1. Find songs similar to "Bohemian Rhapsody" (e.g., "Don't Stop Believin'")
2. Songs are similar if users who liked one tend to like the other
3. Predict Alice will rate similar songs highly
4. Recommend highest predicted songs

## Hyperparameters

### Configuration Options

All hyperparameters can be set via environment variables or the `RecommenderConfig` class:

| Parameter | Default | Description | Environment Variable |
|-----------|---------|-------------|---------------------|
| `min_common_items` | 2 | Minimum songs in common for user similarity | `MIN_COMMON_ITEMS` |
| `min_common_users` | 2 | Minimum users in common for item similarity | `MIN_COMMON_USERS` |
| `similarity_metric` | 'cosine' | Metric for similarity ('cosine' or 'pearson') | `SIMILARITY_METRIC` |
| `default_num_recommendations` | 10 | Default number of recommendations | `DEFAULT_NUM_RECOMMENDATIONS` |
| `min_similarity_threshold` | 0.0 | Minimum similarity to consider | `MIN_SIMILARITY_THRESHOLD` |

### Tuning Guidelines

**`min_common_items` / `min_common_users`:**
- **Lower values (1-2):** More recommendations, but potentially less accurate
- **Higher values (5+):** Fewer but more accurate recommendations
- **Recommendation:** Start with 2, increase if results seem noisy

**`similarity_metric`:**
- **'cosine':** Simpler, faster, focuses on patterns
- **'pearson':** Accounts for rating scale differences
- **Recommendation:** Use 'cosine' for most cases, 'pearson' if users have different rating behaviors

**`min_similarity_threshold`:**
- **0.0:** Include all similar users/items
- **0.3-0.5:** Moderate filtering
- **0.7+:** Only very similar users/items
- **Recommendation:** Start with 0.0, increase if recommendations seem random

## API Usage

### Get Recommendations Endpoint

```
GET /api/recommendations
```

**Query Parameters:**
- `userId` (required): User ID to generate recommendations for
- `num` (optional): Number of recommendations (default: 10)
- `algorithm` (optional): 'user' or 'item' (default: 'user')
- `minCommonItems` (optional): Override min_common_items
- `minCommonUsers` (optional): Override min_common_users
- `similarityMetric` (optional): 'cosine' or 'pearson'
- `minSimilarity` (optional): Minimum similarity threshold

### Example Requests

**Basic user-based recommendations:**
```bash
curl "http://localhost:5000/api/recommendations?userId=1&num=10"
```

**Item-based with custom parameters:**
```bash
curl "http://localhost:5000/api/recommendations?userId=1&algorithm=item&num=5&minCommonUsers=3"
```

**Pearson correlation with threshold:**
```bash
curl "http://localhost:5000/api/recommendations?userId=2&similarityMetric=pearson&minSimilarity=0.5"
```

### Example Response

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

## Extending the Algorithm

### Adding New Similarity Metrics

To add a new similarity metric:

1. **Implement the metric function** in `recommender/similarity.py`:

```python
def jaccard_similarity(ratings1: Dict[int, float], ratings2: Dict[int, float]) -> float:
    """Jaccard similarity based on commonly rated items"""
    set1 = set(ratings1.keys())
    set2 = set(ratings2.keys())
    
    intersection = len(set1 & set2)
    union = len(set1 | set2)
    
    return intersection / union if union > 0 else 0.0
```

2. **Update similarity matrix functions** to support the new metric:

```python
def compute_user_similarity_matrix(
    user_ratings: Dict[int, Dict[int, float]],
    min_overlap: int = 2,
    metric: str = 'cosine'
) -> Dict[Tuple[int, int], float]:
    
    if metric == 'cosine':
        similarity_func = cosine_similarity
    elif metric == 'pearson':
        similarity_func = pearson_correlation
    elif metric == 'jaccard':
        similarity_func = jaccard_similarity
    else:
        raise ValueError(f"Unknown metric: {metric}")
    
    # ... rest of implementation
```

3. **Update config and API** to accept the new metric option

### Hybrid Recommendations

To combine user-based and item-based recommendations:

```python
def get_hybrid_recommendations(
    target_user_id: int,
    user_ratings: Dict[int, Dict[int, float]],
    num_recommendations: int = 10,
    user_weight: float = 0.5,
    config: RecommenderConfig = None
) -> List[Tuple[int, float]]:
    """Combine user-based and item-based recommendations"""
    
    user_recs = get_user_based_recommendations(
        target_user_id, user_ratings, num_recommendations * 2, config
    )
    
    item_recs = get_item_based_recommendations(
        target_user_id, user_ratings, num_recommendations * 2, config
    )
    
    combined_scores = defaultdict(float)
    
    for song_id, score in user_recs:
        combined_scores[song_id] += score * user_weight
    
    for song_id, score in item_recs:
        combined_scores[song_id] += score * (1 - user_weight)
    
    recommendations = sorted(
        combined_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return recommendations[:num_recommendations]
```

### Content-Based Filtering

To add content-based filtering using song metadata:

```python
def get_content_based_recommendations(
    target_user_id: int,
    user_ratings: Dict[int, Dict[int, float]],
    song_metadata: Dict[int, Dict],
    num_recommendations: int = 10
) -> List[Tuple[int, float]]:
    """Recommend songs similar in genre, artist, year to highly-rated songs"""
    
    target_ratings = user_ratings[target_user_id]
    
    highly_rated = [
        song_id for song_id, rating in target_ratings.items()
        if rating >= 4.0
    ]
    
    preferred_genres = Counter()
    preferred_artists = Counter()
    
    for song_id in highly_rated:
        metadata = song_metadata[song_id]
        preferred_genres[metadata['genre']] += 1
        preferred_artists[metadata['artist']] += 1
    
    # Score candidate songs based on genre/artist match
    # ... implementation details
```

### Matrix Factorization

For scalability with large datasets, consider matrix factorization:

```python
from scipy.sparse.linalg import svds
import numpy as np

def matrix_factorization_recommendations(
    user_ratings: Dict[int, Dict[int, float]],
    num_factors: int = 50
) -> np.ndarray:
    """Use SVD for matrix factorization"""
    
    # Convert to sparse matrix
    # Apply SVD
    # Generate predictions
    
    # ... implementation details
```

## Performance Considerations

### Time Complexity

**User-Based CF:**
- Similarity computation: O(U² × I) where U = users, I = items
- Recommendation generation: O(U × I)
- **Total:** O(U² × I)

**Item-Based CF:**
- Similarity computation: O(I² × U)
- Recommendation generation: O(I² × R) where R = rated items per user
- **Total:** O(I² × U)

### Space Complexity

- Similarity matrix: O(U²) for user-based, O(I²) for item-based
- Can be reduced by storing only similarities above threshold

### Optimization Strategies

1. **Precompute similarity matrices:**
   - Compute offline and cache
   - Update periodically rather than on every request

2. **Approximate nearest neighbors:**
   - Use locality-sensitive hashing (LSH)
   - Reduces similarity search from O(N) to O(log N)

3. **Sparse matrix operations:**
   - Use scipy.sparse for large datasets
   - Only store non-zero ratings

4. **Database indexing:**
   - Index user_id and song_id in ratings table
   - Speeds up rating lookups

5. **Caching:**
   - Cache recommendations for active users
   - Invalidate on new ratings

### Scalability Recommendations

| Dataset Size | Approach | Notes |
|--------------|----------|-------|
| < 10K users | Current implementation | Works well in-memory |
| 10K - 100K users | Add caching, precompute similarities | Consider Redis for caching |
| 100K - 1M users | Item-based CF preferred | Items usually < users |
| > 1M users | Matrix factorization, distributed computing | Use Spark, TensorFlow |

## References

- **"Item-Based Collaborative Filtering Recommendation Algorithms"** - Sarwar et al., 2001
- **"Amazon.com Recommendations: Item-to-Item Collaborative Filtering"** - Linden et al., 2003
- **"Collaborative Filtering for Implicit Feedback Datasets"** - Hu et al., 2008
- **"Matrix Factorization Techniques for Recommender Systems"** - Koren et al., 2009

## Testing

Run the test suite to verify the implementation:

```bash
# Run all tests
python -m pytest tests/

# Run specific test files
python -m pytest tests/test_similarity.py
python -m pytest tests/test_recommendations.py

# Run with coverage
python -m pytest tests/ --cov=recommender --cov-report=html
```

## Troubleshooting

### No recommendations returned

**Causes:**
- User hasn't rated enough songs
- No similar users/items found
- `min_common_items` or `min_common_users` set too high

**Solutions:**
- Lower the minimum overlap requirements
- Add more seed data
- Check that users have rated songs

### Poor recommendation quality

**Causes:**
- Insufficient data
- Wrong similarity metric
- Cold start problem (new users/items)

**Solutions:**
- Collect more ratings
- Try different similarity metrics (cosine vs Pearson)
- Implement hybrid approach combining CF with content-based
- Add popularity bias for new users

### Slow performance

**Causes:**
- Computing similarities on every request
- Large dataset
- Inefficient database queries

**Solutions:**
- Precompute and cache similarity matrices
- Add database indexes
- Use item-based CF (usually faster)
- Implement recommendation caching
