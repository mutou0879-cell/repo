#!/usr/bin/env python
"""Test script to verify the recommendation API works with demo data"""

from collections import defaultdict
import database
from recommender import get_recommendations, RecommenderConfig

def test_user_recommendations():
    """Test recommendations for all demo users"""
    print("=" * 60)
    print("Testing Collaborative Filtering Recommendations")
    print("=" * 60)
    
    database.init_db()
    
    all_ratings = database.get_all_ratings()
    user_ratings = defaultdict(dict)
    for rating in all_ratings:
        user_ratings[rating['user_id']][rating['song_id']] = rating['rating']
    
    config = RecommenderConfig()
    config.min_common_items = 1
    config.min_common_users = 1
    
    users = database.get_all_users()
    
    for user in users:
        user_id = user['user_id']
        username = user['username']
        
        print(f"\n{'=' * 60}")
        print(f"User: {username} (ID: {user_id})")
        print(f"Favorite Genres: {user['favorite_genres']}")
        print("-" * 60)
        
        user_rated = user_ratings[user_id]
        print(f"Number of songs rated: {len(user_rated)}")
        
        print("\nUser-Based CF Recommendations:")
        print("-" * 60)
        user_recs = get_recommendations(
            user_id,
            user_ratings,
            algorithm='user',
            num_recommendations=5,
            config=config
        )
        
        if user_recs:
            for i, (song_id, score) in enumerate(user_recs, 1):
                song = database.get_song_by_id(song_id)
                print(f"{i}. {song['title']} - {song['artist']}")
                print(f"   Genre: {song['genre']}, Predicted Rating: {score:.2f}")
        else:
            print("   No recommendations available")
        
        print("\nItem-Based CF Recommendations:")
        print("-" * 60)
        item_recs = get_recommendations(
            user_id,
            user_ratings,
            algorithm='item',
            num_recommendations=5,
            config=config
        )
        
        if item_recs:
            for i, (song_id, score) in enumerate(item_recs, 1):
                song = database.get_song_by_id(song_id)
                print(f"{i}. {song['title']} - {song['artist']}")
                print(f"   Genre: {song['genre']}, Predicted Rating: {score:.2f}")
        else:
            print("   No recommendations available")
    
    print(f"\n{'=' * 60}")
    print("✓ All tests completed successfully!")
    print("=" * 60)

if __name__ == '__main__':
    test_user_recommendations()
