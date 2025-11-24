import { useEffect } from 'react';
import { useApp } from '../context/AppContext';
import TrackCard from '../components/TrackCard';
import './Recommendations.css';

const Recommendations = () => {
  const { currentUser, recommendations, loadRecommendations, loading, error } = useApp();

  useEffect(() => {
    if (currentUser) {
      loadRecommendations(currentUser.id);
    }
  }, [currentUser]);

  return (
    <div className="recommendations">
      <div className="recommendations-header">
        <h1>Recommended for You</h1>
        <p>Based on your ratings and preferences</p>
      </div>

      {error && <div className="error">{error}</div>}

      {loading ? (
        <div className="loading">
          <div className="spinner"></div>
          Finding recommendations...
        </div>
      ) : recommendations.length === 0 ? (
        <div className="empty-state">
          <h2>No recommendations yet</h2>
          <p>Start rating some tracks to get personalized recommendations!</p>
        </div>
      ) : (
        <>
          <div className="recommendations-info">
            <p>We found {recommendations.length} tracks you might like</p>
          </div>
          <div className="recommendations-grid">
            {recommendations.map(track => (
              <TrackCard key={track.id} track={track} isRecommendation />
            ))}
          </div>
        </>
      )}
    </div>
  );
};

export default Recommendations;
