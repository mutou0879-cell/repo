import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from recommender.collaborative_filtering import (
    get_user_based_recommendations,
    get_item_based_recommendations,
    get_recommendations
)
from recommender.config import RecommenderConfig

class TestUserBasedRecommendations(unittest.TestCase):
    
    def setUp(self):
        """Set up test data with realistic rating patterns"""
        self.user_ratings = {
            1: {101: 5.0, 102: 4.0, 103: 3.0},
            2: {101: 5.0, 102: 4.0, 103: 3.0, 104: 5.0},
            3: {101: 5.0, 102: 4.0, 105: 4.0},
            4: {106: 5.0, 107: 5.0, 108: 4.0},
            5: {101: 1.0, 102: 1.0, 103: 2.0, 109: 5.0}
        }
        self.config = RecommenderConfig()
        self.config.min_common_items = 2
    
    def test_basic_recommendations(self):
        """Test that user-based CF returns recommendations"""
        recommendations = get_user_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=5,
            config=self.config
        )
        
        self.assertIsInstance(recommendations, list)
        self.assertGreater(len(recommendations), 0)
        
        for song_id, score in recommendations:
            self.assertIsInstance(song_id, int)
            self.assertIsInstance(score, float)
            self.assertNotIn(song_id, self.user_ratings[1])
    
    def test_recommendations_sorted(self):
        """Test that recommendations are sorted by predicted rating"""
        recommendations = get_user_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=5,
            config=self.config
        )
        
        scores = [score for _, score in recommendations]
        self.assertEqual(scores, sorted(scores, reverse=True))
    
    def test_similar_users_get_similar_recommendations(self):
        """Test that similar users get similar songs recommended"""
        recs_user1 = get_user_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=10,
            config=self.config
        )
        
        recs_user2 = get_user_based_recommendations(
            target_user_id=2,
            user_ratings=self.user_ratings,
            num_recommendations=10,
            config=self.config
        )
        
        songs_user1 = {song_id for song_id, _ in recs_user1}
        songs_user2 = {song_id for song_id, _ in recs_user2}
        
        overlap = len(songs_user1 & songs_user2)
        self.assertGreater(overlap, 0)
    
    def test_no_recommendations_for_nonexistent_user(self):
        """Test that non-existent user gets no recommendations"""
        recommendations = get_user_based_recommendations(
            target_user_id=999,
            user_ratings=self.user_ratings,
            num_recommendations=5,
            config=self.config
        )
        
        self.assertEqual(len(recommendations), 0)
    
    def test_num_recommendations_limit(self):
        """Test that num_recommendations parameter limits results"""
        recommendations = get_user_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=2,
            config=self.config
        )
        
        self.assertLessEqual(len(recommendations), 2)
    
    def test_min_common_items_filtering(self):
        """Test that min_common_items filters similar users"""
        config = RecommenderConfig()
        config.min_common_items = 10
        
        recommendations = get_user_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=5,
            config=config
        )
        
        self.assertEqual(len(recommendations), 0)

class TestItemBasedRecommendations(unittest.TestCase):
    
    def setUp(self):
        """Set up test data with item-based patterns"""
        self.user_ratings = {
            1: {101: 5.0, 102: 4.0, 103: 3.0},
            2: {101: 5.0, 102: 4.0, 104: 5.0},
            3: {101: 4.0, 102: 5.0, 103: 4.0},
            4: {103: 5.0, 104: 4.0, 105: 5.0},
            5: {104: 5.0, 105: 5.0, 106: 4.0}
        }
        self.config = RecommenderConfig()
        self.config.min_common_users = 1
    
    def test_basic_recommendations(self):
        """Test that item-based CF returns recommendations"""
        recommendations = get_item_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=5,
            config=self.config
        )
        
        self.assertIsInstance(recommendations, list)
        self.assertGreater(len(recommendations), 0)
        
        for song_id, score in recommendations:
            self.assertIsInstance(song_id, int)
            self.assertIsInstance(score, float)
            self.assertNotIn(song_id, self.user_ratings[1])
    
    def test_recommendations_sorted(self):
        """Test that recommendations are sorted by predicted rating"""
        recommendations = get_item_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=5,
            config=self.config
        )
        
        scores = [score for _, score in recommendations]
        self.assertEqual(scores, sorted(scores, reverse=True))
    
    def test_similar_items_to_highly_rated(self):
        """Test that recommendations are similar to highly-rated items"""
        recommendations = get_item_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=10,
            config=self.config
        )
        
        self.assertGreater(len(recommendations), 0)
        
        for song_id, predicted_rating in recommendations:
            self.assertGreater(predicted_rating, 0)
    
    def test_no_recommendations_for_nonexistent_user(self):
        """Test that non-existent user gets no recommendations"""
        recommendations = get_item_based_recommendations(
            target_user_id=999,
            user_ratings=self.user_ratings,
            num_recommendations=5,
            config=self.config
        )
        
        self.assertEqual(len(recommendations), 0)
    
    def test_num_recommendations_limit(self):
        """Test that num_recommendations parameter limits results"""
        recommendations = get_item_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=2,
            config=self.config
        )
        
        self.assertLessEqual(len(recommendations), 2)

class TestRecommendationsAPI(unittest.TestCase):
    
    def setUp(self):
        """Set up test data"""
        self.user_ratings = {
            1: {101: 5.0, 102: 4.0},
            2: {101: 5.0, 102: 4.0, 103: 5.0},
            3: {103: 4.0, 104: 5.0}
        }
        self.config = RecommenderConfig()
    
    def test_user_algorithm(self):
        """Test get_recommendations with user-based algorithm"""
        recommendations = get_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            algorithm='user',
            num_recommendations=5,
            config=self.config
        )
        
        self.assertIsInstance(recommendations, list)
    
    def test_item_algorithm(self):
        """Test get_recommendations with item-based algorithm"""
        recommendations = get_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            algorithm='item',
            num_recommendations=5,
            config=self.config
        )
        
        self.assertIsInstance(recommendations, list)
    
    def test_invalid_algorithm(self):
        """Test that invalid algorithm raises error"""
        with self.assertRaises(ValueError):
            get_recommendations(
                target_user_id=1,
                user_ratings=self.user_ratings,
                algorithm='invalid',
                num_recommendations=5,
                config=self.config
            )

class TestRecommenderConfig(unittest.TestCase):
    
    def test_default_config(self):
        """Test default configuration values"""
        config = RecommenderConfig()
        
        self.assertIsInstance(config.min_common_items, int)
        self.assertIsInstance(config.min_common_users, int)
        self.assertIsInstance(config.similarity_metric, str)
        self.assertIsInstance(config.default_num_recommendations, int)
        self.assertIsInstance(config.min_similarity_threshold, float)
    
    def test_config_repr(self):
        """Test config string representation"""
        config = RecommenderConfig()
        repr_str = repr(config)
        
        self.assertIn('RecommenderConfig', repr_str)
        self.assertIn('min_common_items', repr_str)
        self.assertIn('similarity_metric', repr_str)

class TestRecommendationsWithRealData(unittest.TestCase):
    
    def setUp(self):
        """Set up realistic music rating data similar to demo dataset"""
        self.user_ratings = {
            1: {1: 5.0, 6: 5.0, 14: 4.0, 50: 5.0, 23: 4.0},
            2: {31: 5.0, 32: 5.0, 34: 4.0, 8: 5.0, 12: 4.0},
            3: {24: 5.0, 12: 4.0, 27: 5.0, 25: 4.0, 2: 3.0},
            4: {2: 5.0, 26: 5.0, 22: 4.0, 29: 5.0, 28: 4.0},
            5: {3: 5.0, 11: 5.0, 1: 4.0, 41: 5.0, 47: 4.0}
        }
        self.config = RecommenderConfig()
        self.config.min_common_items = 1
        self.config.min_common_users = 1
    
    def test_user_based_with_real_data(self):
        """Test user-based CF with realistic data"""
        recommendations = get_user_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=10,
            config=self.config
        )
        
        self.assertGreater(len(recommendations), 0)
        
        for song_id, score in recommendations:
            self.assertNotIn(song_id, self.user_ratings[1])
            self.assertGreater(score, 0)
    
    def test_item_based_with_real_data(self):
        """Test item-based CF with realistic data"""
        recommendations = get_item_based_recommendations(
            target_user_id=1,
            user_ratings=self.user_ratings,
            num_recommendations=10,
            config=self.config
        )
        
        self.assertGreater(len(recommendations), 0)
        
        for song_id, score in recommendations:
            self.assertNotIn(song_id, self.user_ratings[1])
            self.assertGreater(score, 0)
    
    def test_both_algorithms_return_results(self):
        """Test that both algorithms return results for all users"""
        for user_id in self.user_ratings.keys():
            user_recs = get_user_based_recommendations(
                target_user_id=user_id,
                user_ratings=self.user_ratings,
                num_recommendations=5,
                config=self.config
            )
            
            item_recs = get_item_based_recommendations(
                target_user_id=user_id,
                user_ratings=self.user_ratings,
                num_recommendations=5,
                config=self.config
            )
            
            self.assertGreater(len(user_recs) + len(item_recs), 0)

if __name__ == '__main__':
    unittest.main()
