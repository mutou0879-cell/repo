"""
Collaborative Filtering Recommender System

This package implements user-user and item-item collaborative filtering
for generating personalized music recommendations.
"""

from .collaborative_filtering import (
    get_recommendations,
    get_user_based_recommendations,
    get_item_based_recommendations
)
from .similarity import (
    cosine_similarity,
    pearson_correlation,
    compute_user_similarity_matrix,
    compute_item_similarity_matrix
)
from .config import RecommenderConfig

__all__ = [
    'get_recommendations',
    'get_user_based_recommendations',
    'get_item_based_recommendations',
    'cosine_similarity',
    'pearson_correlation',
    'compute_user_similarity_matrix',
    'compute_item_similarity_matrix',
    'RecommenderConfig'
]
