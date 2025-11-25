import { useState } from 'react';
import { useApp } from '../context/AppContext';
import RatingStars from './RatingStars';
import './TrackCard.css';

const TrackCard = ({ track, isRecommendation = false }) => {
  const { ratings, rateTrack, currentUser } = useApp();
  const [isRating, setIsRating] = useState(false);
  
  const currentRating = ratings[track.id]?.rating || 0;

  const handleRate = async (rating) => {
    if (!currentUser || isRating) return;
    
    setIsRating(true);
    try {
      await rateTrack(track.id, rating);
    } catch (err) {
      console.error('Failed to rate track:', err);
    } finally {
      setIsRating(false);
    }
  };

  return (
    <div className={`track-card ${isRecommendation ? 'recommended' : ''}`}>
      {isRecommendation && (
        <div className="recommendation-badge">Recommended</div>
      )}
      
      <div className="track-info">
        <h3 className="track-title">{track.title || 'Unknown Title'}</h3>
        <p className="track-artist">{track.artist || 'Unknown Artist'}</p>
        {track.album && <p className="track-album">{track.album}</p>}
        {track.genre && (
          <span className="track-genre">{track.genre}</span>
        )}
      </div>

      <div className="track-rating">
        <RatingStars
          rating={currentRating}
          onRate={handleRate}
          disabled={isRating || !currentUser}
        />
        {isRating && <span className="rating-status">Saving...</span>}
        {currentRating > 0 && !isRating && (
          <span className="rating-status">Your rating: {currentRating}/5</span>
        )}
      </div>
    </div>
  );
};

export default TrackCard;
