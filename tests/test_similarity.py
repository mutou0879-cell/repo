import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from recommender.similarity import (
    cosine_similarity,
    pearson_correlation,
    compute_user_similarity_matrix,
    compute_item_similarity_matrix,
    get_most_similar
)

class TestCosineSimilarity(unittest.TestCase):
    
    def test_identical_ratings(self):
        """Test cosine similarity with identical ratings"""
        ratings1 = {1: 5.0, 2: 4.0, 3: 3.0}
        ratings2 = {1: 5.0, 2: 4.0, 3: 3.0}
        sim = cosine_similarity(ratings1, ratings2)
        self.assertAlmostEqual(sim, 1.0, places=5)
    
    def test_opposite_ratings(self):
        """Test cosine similarity with opposite ratings"""
        ratings1 = {1: 5.0, 2: 5.0, 3: 5.0}
        ratings2 = {1: 1.0, 2: 1.0, 3: 1.0}
        sim = cosine_similarity(ratings1, ratings2)
        self.assertAlmostEqual(sim, 1.0, places=5)
    
    def test_no_common_items(self):
        """Test cosine similarity with no common items"""
        ratings1 = {1: 5.0, 2: 4.0}
        ratings2 = {3: 3.0, 4: 2.0}
        sim = cosine_similarity(ratings1, ratings2)
        self.assertEqual(sim, 0.0)
    
    def test_partial_overlap(self):
        """Test cosine similarity with partial overlap"""
        ratings1 = {1: 5.0, 2: 4.0, 3: 3.0}
        ratings2 = {2: 4.0, 3: 3.0, 4: 2.0}
        sim = cosine_similarity(ratings1, ratings2)
        self.assertGreater(sim, 0.9)
    
    def test_orthogonal_vectors(self):
        """Test cosine similarity with perpendicular preferences"""
        ratings1 = {1: 5.0, 2: 0.0}
        ratings2 = {1: 0.0, 2: 5.0}
        sim = cosine_similarity(ratings1, ratings2)
        self.assertEqual(sim, 0.0)

class TestPearsonCorrelation(unittest.TestCase):
    
    def test_identical_ratings(self):
        """Test Pearson correlation with identical ratings"""
        ratings1 = {1: 5.0, 2: 4.0, 3: 3.0}
        ratings2 = {1: 5.0, 2: 4.0, 3: 3.0}
        corr = pearson_correlation(ratings1, ratings2)
        self.assertAlmostEqual(corr, 1.0, places=5)
    
    def test_perfect_negative_correlation(self):
        """Test Pearson correlation with perfect negative correlation"""
        ratings1 = {1: 5.0, 2: 3.0, 3: 1.0}
        ratings2 = {1: 1.0, 2: 3.0, 3: 5.0}
        corr = pearson_correlation(ratings1, ratings2)
        self.assertAlmostEqual(corr, -1.0, places=5)
    
    def test_no_common_items(self):
        """Test Pearson correlation with no common items"""
        ratings1 = {1: 5.0, 2: 4.0}
        ratings2 = {3: 3.0, 4: 2.0}
        corr = pearson_correlation(ratings1, ratings2)
        self.assertEqual(corr, 0.0)
    
    def test_linear_relationship(self):
        """Test Pearson correlation with linear relationship"""
        ratings1 = {1: 1.0, 2: 2.0, 3: 3.0}
        ratings2 = {1: 2.0, 2: 4.0, 3: 6.0}
        corr = pearson_correlation(ratings1, ratings2)
        self.assertAlmostEqual(corr, 1.0, places=5)
    
    def test_no_variance(self):
        """Test Pearson correlation when one vector has no variance"""
        ratings1 = {1: 3.0, 2: 3.0, 3: 3.0}
        ratings2 = {1: 1.0, 2: 2.0, 3: 3.0}
        corr = pearson_correlation(ratings1, ratings2)
        self.assertEqual(corr, 0.0)

class TestSimilarityMatrix(unittest.TestCase):
    
    def setUp(self):
        """Set up test data"""
        self.user_ratings = {
            1: {101: 5.0, 102: 4.0, 103: 3.0},
            2: {101: 5.0, 102: 4.0, 103: 3.0},
            3: {101: 1.0, 102: 2.0, 103: 3.0},
            4: {104: 5.0, 105: 4.0}
        }
    
    def test_user_similarity_matrix_cosine(self):
        """Test user similarity matrix with cosine metric"""
        sim_matrix = compute_user_similarity_matrix(
            self.user_ratings,
            min_overlap=2,
            metric='cosine'
        )
        
        self.assertIn((1, 2), sim_matrix)
        self.assertIn((1, 3), sim_matrix)
        self.assertNotIn((1, 4), sim_matrix)
        
        self.assertAlmostEqual(sim_matrix[(1, 2)], 1.0, places=5)
        
        self.assertLess(sim_matrix[(1, 3)], 1.0)
    
    def test_user_similarity_matrix_pearson(self):
        """Test user similarity matrix with Pearson metric"""
        sim_matrix = compute_user_similarity_matrix(
            self.user_ratings,
            min_overlap=2,
            metric='pearson'
        )
        
        self.assertIn((1, 2), sim_matrix)
        self.assertIn((1, 3), sim_matrix)
    
    def test_min_overlap_filtering(self):
        """Test that min_overlap filters out pairs correctly"""
        sim_matrix = compute_user_similarity_matrix(
            self.user_ratings,
            min_overlap=4,
            metric='cosine'
        )
        
        self.assertEqual(len(sim_matrix), 0)
    
    def test_item_similarity_matrix(self):
        """Test item similarity matrix computation"""
        item_ratings = {
            101: {1: 5.0, 2: 5.0, 3: 1.0},
            102: {1: 4.0, 2: 4.0, 3: 2.0},
            103: {1: 3.0, 2: 3.0, 3: 3.0},
            104: {4: 5.0},
            105: {4: 4.0}
        }
        
        sim_matrix = compute_item_similarity_matrix(
            item_ratings,
            min_overlap=2,
            metric='cosine'
        )
        
        self.assertIn((101, 102), sim_matrix)
        self.assertIn((101, 103), sim_matrix)
        self.assertNotIn((101, 104), sim_matrix)

class TestGetMostSimilar(unittest.TestCase):
    
    def test_get_most_similar(self):
        """Test getting most similar items"""
        sim_matrix = {
            (1, 2): 0.9,
            (2, 1): 0.9,
            (1, 3): 0.7,
            (3, 1): 0.7,
            (1, 4): 0.5,
            (4, 1): 0.5,
            (1, 5): 0.3,
            (5, 1): 0.3
        }
        
        similar = get_most_similar(1, sim_matrix, n=3)
        
        self.assertEqual(len(similar), 3)
        self.assertEqual(similar[0][0], 2)
        self.assertEqual(similar[1][0], 3)
        self.assertEqual(similar[2][0], 4)
        
        self.assertEqual(similar[0][1], 0.9)
        self.assertEqual(similar[1][1], 0.7)
        self.assertEqual(similar[2][1], 0.5)
    
    def test_min_similarity_threshold(self):
        """Test minimum similarity threshold"""
        sim_matrix = {
            (1, 2): 0.9,
            (2, 1): 0.9,
            (1, 3): 0.7,
            (3, 1): 0.7,
            (1, 4): 0.3,
            (4, 1): 0.3
        }
        
        similar = get_most_similar(1, sim_matrix, n=10, min_similarity=0.5)
        
        self.assertEqual(len(similar), 2)
        self.assertEqual(similar[0][0], 2)
        self.assertEqual(similar[1][0], 3)

if __name__ == '__main__':
    unittest.main()
