from typing import Dict, List, Tuple
from collections import defaultdict
from .similarity import (
    compute_user_similarity_matrix,
    compute_item_similarity_matrix,
    get_most_similar
)
from .config import RecommenderConfig

def get_user_based_recommendations(
    target_user_id: int,
    user_ratings: Dict[int, Dict[int, float]],
    num_recommendations: int = 10,
    config: RecommenderConfig = None
) -> List[Tuple[int, float]]:
    """
    Generate recommendations using user-based collaborative filtering.
    
    Algorithm:
    1. Find users similar to the target user
    2. For each song the target user hasn't rated:
       - Compute weighted average of ratings from similar users
       - Weight by similarity score
    3. Return top N songs with highest predicted ratings
    
    Args:
        target_user_id: ID of user to generate recommendations for
        user_ratings: Dictionary mapping user_id to their ratings
        num_recommendations: Number of recommendations to return
        config: Configuration object with hyperparameters
        
    Returns:
        List of (song_id, predicted_rating) tuples, sorted by rating descending
    """
    if config is None:
        config = RecommenderConfig()
    
    if target_user_id not in user_ratings:
        return []
    
    target_ratings = user_ratings[target_user_id]
    
    similarity_matrix = compute_user_similarity_matrix(
        user_ratings,
        min_overlap=config.min_common_items,
        metric=config.similarity_metric
    )
    
    similar_users = get_most_similar(
        target_user_id,
        similarity_matrix,
        n=len(user_ratings),
        min_similarity=config.min_similarity_threshold
    )
    
    if not similar_users:
        return []
    
    all_songs = set()
    for ratings in user_ratings.values():
        all_songs.update(ratings.keys())
    
    unrated_songs = all_songs - set(target_ratings.keys())
    
    song_scores = {}
    
    for song_id in unrated_songs:
        weighted_sum = 0.0
        similarity_sum = 0.0
        
        for similar_user_id, similarity in similar_users:
            if song_id in user_ratings[similar_user_id]:
                rating = user_ratings[similar_user_id][song_id]
                weighted_sum += similarity * rating
                similarity_sum += abs(similarity)
        
        if similarity_sum > 0:
            predicted_rating = weighted_sum / similarity_sum
            song_scores[song_id] = predicted_rating
    
    recommendations = sorted(
        song_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return recommendations[:num_recommendations]

def get_item_based_recommendations(
    target_user_id: int,
    user_ratings: Dict[int, Dict[int, float]],
    num_recommendations: int = 10,
    config: RecommenderConfig = None
) -> List[Tuple[int, float]]:
    """
    Generate recommendations using item-based collaborative filtering.
    
    Algorithm:
    1. Build item-item similarity matrix
    2. For songs the target user has rated:
       - Find similar songs they haven't rated
       - Compute predicted rating based on similarity to rated songs
    3. Return top N songs with highest predicted ratings
    
    Args:
        target_user_id: ID of user to generate recommendations for
        user_ratings: Dictionary mapping user_id to their ratings
        num_recommendations: Number of recommendations to return
        config: Configuration object with hyperparameters
        
    Returns:
        List of (song_id, predicted_rating) tuples, sorted by rating descending
    """
    if config is None:
        config = RecommenderConfig()
    
    if target_user_id not in user_ratings:
        return []
    
    target_ratings = user_ratings[target_user_id]
    
    item_ratings = defaultdict(dict)
    for user_id, ratings in user_ratings.items():
        for song_id, rating in ratings.items():
            item_ratings[song_id][user_id] = rating
    
    similarity_matrix = compute_item_similarity_matrix(
        item_ratings,
        min_overlap=config.min_common_users,
        metric=config.similarity_metric
    )
    
    all_songs = set(item_ratings.keys())
    unrated_songs = all_songs - set(target_ratings.keys())
    
    song_scores = {}
    
    for candidate_song in unrated_songs:
        weighted_sum = 0.0
        similarity_sum = 0.0
        
        for rated_song, user_rating in target_ratings.items():
            similarity_key = (candidate_song, rated_song)
            
            if similarity_key in similarity_matrix:
                similarity = similarity_matrix[similarity_key]
                
                if similarity >= config.min_similarity_threshold:
                    weighted_sum += similarity * user_rating
                    similarity_sum += abs(similarity)
        
        if similarity_sum > 0:
            predicted_rating = weighted_sum / similarity_sum
            song_scores[candidate_song] = predicted_rating
    
    recommendations = sorted(
        song_scores.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return recommendations[:num_recommendations]

def get_recommendations(
    target_user_id: int,
    user_ratings: Dict[int, Dict[int, float]],
    algorithm: str = 'user',
    num_recommendations: int = 10,
    config: RecommenderConfig = None
) -> List[Tuple[int, float]]:
    """
    Generate recommendations using specified algorithm.
    
    Args:
        target_user_id: ID of user to generate recommendations for
        user_ratings: Dictionary mapping user_id to their ratings
        algorithm: 'user' for user-based CF, 'item' for item-based CF
        num_recommendations: Number of recommendations to return
        config: Configuration object with hyperparameters
        
    Returns:
        List of (song_id, predicted_rating) tuples, sorted by rating descending
    """
    if algorithm == 'user':
        return get_user_based_recommendations(
            target_user_id,
            user_ratings,
            num_recommendations,
            config
        )
    elif algorithm == 'item':
        return get_item_based_recommendations(
            target_user_id,
            user_ratings,
            num_recommendations,
            config
        )
    else:
        raise ValueError(f"Unknown algorithm: {algorithm}. Use 'user' or 'item'")
