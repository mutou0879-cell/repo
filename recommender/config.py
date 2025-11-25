import os

class RecommenderConfig:
    """
    Configuration for the collaborative filtering recommender system.
    
    Attributes:
        min_common_items: Minimum number of items in common for user similarity
        min_common_users: Minimum number of users in common for item similarity
        similarity_metric: Metric to use for similarity ('cosine' or 'pearson')
        default_num_recommendations: Default number of recommendations to return
        min_similarity_threshold: Minimum similarity score to consider
    """
    
    def __init__(self):
        self.min_common_items = int(os.getenv('MIN_COMMON_ITEMS', '2'))
        self.min_common_users = int(os.getenv('MIN_COMMON_USERS', '2'))
        self.similarity_metric = os.getenv('SIMILARITY_METRIC', 'cosine')
        self.default_num_recommendations = int(os.getenv('DEFAULT_NUM_RECOMMENDATIONS', '10'))
        self.min_similarity_threshold = float(os.getenv('MIN_SIMILARITY_THRESHOLD', '0.0'))
    
    def __repr__(self):
        return (
            f"RecommenderConfig("
            f"min_common_items={self.min_common_items}, "
            f"min_common_users={self.min_common_users}, "
            f"similarity_metric='{self.similarity_metric}', "
            f"default_num_recommendations={self.default_num_recommendations}, "
            f"min_similarity_threshold={self.min_similarity_threshold})"
        )
