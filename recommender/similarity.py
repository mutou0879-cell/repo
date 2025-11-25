import numpy as np
from typing import Dict, List, Tuple
import math

def cosine_similarity(ratings1: Dict[int, float], ratings2: Dict[int, float]) -> float:
    """
    Compute cosine similarity between two rating vectors.
    
    Args:
        ratings1: Dictionary mapping item_id to rating for first user/item
        ratings2: Dictionary mapping item_id to rating for second user/item
        
    Returns:
        Cosine similarity score between 0 and 1, or 0 if no common items
    """
    common_items = set(ratings1.keys()) & set(ratings2.keys())
    
    if not common_items:
        return 0.0
    
    vec1 = np.array([ratings1[item] for item in common_items])
    vec2 = np.array([ratings2[item] for item in common_items])
    
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    
    if norm1 == 0 or norm2 == 0:
        return 0.0
    
    return float(np.dot(vec1, vec2) / (norm1 * norm2))

def pearson_correlation(ratings1: Dict[int, float], ratings2: Dict[int, float]) -> float:
    """
    Compute Pearson correlation coefficient between two rating vectors.
    
    Args:
        ratings1: Dictionary mapping item_id to rating for first user/item
        ratings2: Dictionary mapping item_id to rating for second user/item
        
    Returns:
        Pearson correlation between -1 and 1, or 0 if no common items
    """
    common_items = set(ratings1.keys()) & set(ratings2.keys())
    
    if not common_items:
        return 0.0
    
    vec1 = np.array([ratings1[item] for item in common_items])
    vec2 = np.array([ratings2[item] for item in common_items])
    
    if len(vec1) < 2:
        return 0.0
    
    mean1 = np.mean(vec1)
    mean2 = np.mean(vec2)
    
    vec1_centered = vec1 - mean1
    vec2_centered = vec2 - mean2
    
    numerator = np.dot(vec1_centered, vec2_centered)
    denominator = np.sqrt(np.sum(vec1_centered ** 2)) * np.sqrt(np.sum(vec2_centered ** 2))
    
    if denominator == 0:
        return 0.0
    
    return float(numerator / denominator)

def compute_user_similarity_matrix(
    user_ratings: Dict[int, Dict[int, float]],
    min_overlap: int = 2,
    metric: str = 'cosine'
) -> Dict[Tuple[int, int], float]:
    """
    Compute pairwise similarity between all users.
    
    Args:
        user_ratings: Dictionary mapping user_id to their ratings dict
        min_overlap: Minimum number of items rated by both users
        metric: Similarity metric ('cosine' or 'pearson')
        
    Returns:
        Dictionary mapping (user_id1, user_id2) tuples to similarity scores
    """
    similarity_func = cosine_similarity if metric == 'cosine' else pearson_correlation
    similarity_matrix = {}
    
    user_ids = list(user_ratings.keys())
    
    for i, user1 in enumerate(user_ids):
        for user2 in user_ids[i+1:]:
            ratings1 = user_ratings[user1]
            ratings2 = user_ratings[user2]
            
            common_items = set(ratings1.keys()) & set(ratings2.keys())
            
            if len(common_items) >= min_overlap:
                sim = similarity_func(ratings1, ratings2)
                similarity_matrix[(user1, user2)] = sim
                similarity_matrix[(user2, user1)] = sim
    
    return similarity_matrix

def compute_item_similarity_matrix(
    item_ratings: Dict[int, Dict[int, float]],
    min_overlap: int = 2,
    metric: str = 'cosine'
) -> Dict[Tuple[int, int], float]:
    """
    Compute pairwise similarity between all items.
    
    Args:
        item_ratings: Dictionary mapping item_id to ratings by users
        min_overlap: Minimum number of users who rated both items
        metric: Similarity metric ('cosine' or 'pearson')
        
    Returns:
        Dictionary mapping (item_id1, item_id2) tuples to similarity scores
    """
    similarity_func = cosine_similarity if metric == 'cosine' else pearson_correlation
    similarity_matrix = {}
    
    item_ids = list(item_ratings.keys())
    
    for i, item1 in enumerate(item_ids):
        for item2 in item_ids[i+1:]:
            ratings1 = item_ratings[item1]
            ratings2 = item_ratings[item2]
            
            common_users = set(ratings1.keys()) & set(ratings2.keys())
            
            if len(common_users) >= min_overlap:
                sim = similarity_func(ratings1, ratings2)
                similarity_matrix[(item1, item2)] = sim
                similarity_matrix[(item2, item1)] = sim
    
    return similarity_matrix

def get_most_similar(
    target_id: int,
    similarity_matrix: Dict[Tuple[int, int], float],
    n: int = 10,
    min_similarity: float = 0.0
) -> List[Tuple[int, float]]:
    """
    Get the most similar users/items to a target.
    
    Args:
        target_id: ID of the target user/item
        similarity_matrix: Precomputed similarity matrix
        n: Number of similar items to return
        min_similarity: Minimum similarity threshold
        
    Returns:
        List of (id, similarity_score) tuples, sorted by similarity descending
    """
    similar_dict = {}
    
    for (id1, id2), sim in similarity_matrix.items():
        if id1 == target_id and sim >= min_similarity:
            if id2 not in similar_dict or similar_dict[id2] < sim:
                similar_dict[id2] = sim
        elif id2 == target_id and sim >= min_similarity:
            if id1 not in similar_dict or similar_dict[id1] < sim:
                similar_dict[id1] = sim
    
    similar = sorted(similar_dict.items(), key=lambda x: x[1], reverse=True)
    
    return similar[:n]
