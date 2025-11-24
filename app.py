from flask import Flask, jsonify, request
from flask_cors import CORS
from collections import defaultdict
import database
from recommender import get_recommendations, RecommenderConfig

app = Flask(__name__)
CORS(app)

config = RecommenderConfig()

@app.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'music-recommendation-api',
        'version': '1.0.0'
    })

@app.route('/api/users', methods=['GET'])
def get_users():
    """Get all users"""
    try:
        users = database.get_all_users()
        return jsonify({
            'success': True,
            'count': len(users),
            'users': users
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/songs', methods=['GET'])
def get_songs():
    """Get all songs with optional genre filtering"""
    try:
        songs = database.get_all_songs()
        genre = request.args.get('genre')
        
        if genre:
            songs = [s for s in songs if s['genre'].lower() == genre.lower()]
        
        return jsonify({
            'success': True,
            'count': len(songs),
            'songs': songs
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/ratings', methods=['GET', 'POST'])
def handle_ratings():
    """Get all ratings or add a new rating"""
    if request.method == 'GET':
        try:
            ratings = database.get_all_ratings()
            return jsonify({
                'success': True,
                'count': len(ratings),
                'ratings': ratings
            })
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500
    
    elif request.method == 'POST':
        try:
            data = request.get_json()
            
            user_id = data.get('user_id')
            song_id = data.get('song_id')
            rating = data.get('rating')
            
            if not all([user_id, song_id, rating]):
                return jsonify({
                    'success': False,
                    'error': 'Missing required fields: user_id, song_id, rating'
                }), 400
            
            if not (1 <= rating <= 5):
                return jsonify({
                    'success': False,
                    'error': 'Rating must be between 1 and 5'
                }), 400
            
            rating_id = database.add_rating(user_id, song_id, rating)
            
            return jsonify({
                'success': True,
                'rating_id': rating_id,
                'message': 'Rating added successfully'
            }), 201
            
        except Exception as e:
            return jsonify({
                'success': False,
                'error': str(e)
            }), 500

@app.route('/api/recommendations', methods=['GET'])
def get_user_recommendations():
    """
    Get personalized recommendations for a user.
    
    Query Parameters:
        userId (required): ID of the user to generate recommendations for
        num (optional): Number of recommendations to return (default: 10)
        algorithm (optional): 'user' or 'item' for CF algorithm (default: 'user')
        minCommonItems (optional): Min items in common for user similarity (default: 2)
        minCommonUsers (optional): Min users in common for item similarity (default: 2)
        similarityMetric (optional): 'cosine' or 'pearson' (default: 'cosine')
        minSimilarity (optional): Minimum similarity threshold (default: 0.0)
    """
    try:
        user_id = request.args.get('userId', type=int)
        
        if user_id is None:
            return jsonify({
                'success': False,
                'error': 'Missing required parameter: userId'
            }), 400
        
        num = request.args.get('num', default=config.default_num_recommendations, type=int)
        algorithm = request.args.get('algorithm', default='user', type=str)
        
        custom_config = RecommenderConfig()
        custom_config.min_common_items = request.args.get(
            'minCommonItems',
            default=config.min_common_items,
            type=int
        )
        custom_config.min_common_users = request.args.get(
            'minCommonUsers',
            default=config.min_common_users,
            type=int
        )
        custom_config.similarity_metric = request.args.get(
            'similarityMetric',
            default=config.similarity_metric,
            type=str
        )
        custom_config.min_similarity_threshold = request.args.get(
            'minSimilarity',
            default=config.min_similarity_threshold,
            type=float
        )
        
        if algorithm not in ['user', 'item']:
            return jsonify({
                'success': False,
                'error': "algorithm must be 'user' or 'item'"
            }), 400
        
        if custom_config.similarity_metric not in ['cosine', 'pearson']:
            return jsonify({
                'success': False,
                'error': "similarityMetric must be 'cosine' or 'pearson'"
            }), 400
        
        all_ratings = database.get_all_ratings()
        
        user_ratings = defaultdict(dict)
        for rating in all_ratings:
            user_ratings[rating['user_id']][rating['song_id']] = rating['rating']
        
        if user_id not in user_ratings:
            return jsonify({
                'success': False,
                'error': f'User {user_id} not found or has no ratings'
            }), 404
        
        recommendations = get_recommendations(
            user_id,
            user_ratings,
            algorithm=algorithm,
            num_recommendations=num,
            config=custom_config
        )
        
        enriched_recommendations = []
        for song_id, predicted_rating in recommendations:
            song = database.get_song_by_id(song_id)
            if song:
                enriched_recommendations.append({
                    'song_id': song_id,
                    'predicted_rating': round(predicted_rating, 2),
                    'title': song['title'],
                    'artist': song['artist'],
                    'album': song['album'],
                    'genre': song['genre'],
                    'year': song['year'],
                    'popularity_score': song['popularity_score']
                })
        
        return jsonify({
            'success': True,
            'user_id': user_id,
            'algorithm': algorithm,
            'config': {
                'min_common_items': custom_config.min_common_items,
                'min_common_users': custom_config.min_common_users,
                'similarity_metric': custom_config.similarity_metric,
                'min_similarity_threshold': custom_config.min_similarity_threshold
            },
            'count': len(enriched_recommendations),
            'recommendations': enriched_recommendations
        })
        
    except ValueError as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 400
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@app.route('/api/user/<int:user_id>/ratings', methods=['GET'])
def get_user_ratings_endpoint(user_id):
    """Get all ratings for a specific user"""
    try:
        ratings = database.get_user_ratings(user_id)
        
        enriched_ratings = []
        for song_id, rating in ratings.items():
            song = database.get_song_by_id(song_id)
            if song:
                enriched_ratings.append({
                    'song_id': song_id,
                    'rating': rating,
                    'title': song['title'],
                    'artist': song['artist'],
                    'genre': song['genre']
                })
        
        return jsonify({
            'success': True,
            'user_id': user_id,
            'count': len(enriched_ratings),
            'ratings': enriched_ratings
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

if __name__ == '__main__':
    database.init_db()
    import os
    debug_mode = os.getenv('FLASK_DEBUG', '0') == '1'
    app.run(host='0.0.0.0', port=5000, debug=debug_mode)
