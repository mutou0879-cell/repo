import { createContext, useContext, useState, useEffect } from 'react';
import { api } from '../services/api';

const AppContext = createContext();

export const useApp = () => {
  const context = useContext(AppContext);
  if (!context) {
    throw new Error('useApp must be used within AppProvider');
  }
  return context;
};

export const AppProvider = ({ children }) => {
  const [currentUser, setCurrentUser] = useState(null);
  const [tracks, setTracks] = useState([]);
  const [filteredTracks, setFilteredTracks] = useState([]);
  const [ratings, setRatings] = useState({});
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    const savedUser = localStorage.getItem('currentUser');
    if (savedUser) {
      setCurrentUser(JSON.parse(savedUser));
    }
  }, []);

  useEffect(() => {
    if (currentUser) {
      localStorage.setItem('currentUser', JSON.stringify(currentUser));
      loadUserRatings(currentUser.id);
    } else {
      localStorage.removeItem('currentUser');
    }
  }, [currentUser]);

  const loadTracks = async (filters = {}) => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.getTracks(filters);
      setTracks(data);
      setFilteredTracks(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const loadUserRatings = async (userId) => {
    try {
      const data = await api.getRatings(userId);
      const ratingsMap = {};
      data.forEach(rating => {
        ratingsMap[rating.trackId] = rating;
      });
      setRatings(ratingsMap);
    } catch (err) {
      console.error('Failed to load ratings:', err);
    }
  };

  const loadRecommendations = async (userId) => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.getRecommendations(userId);
      setRecommendations(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const rateTrack = async (trackId, rating) => {
    try {
      const existingRating = ratings[trackId];
      let ratingData;
      
      if (existingRating) {
        ratingData = await api.updateRating(existingRating.id, {
          rating,
          userId: currentUser.id,
          trackId,
        });
      } else {
        ratingData = await api.rateTrack({
          userId: currentUser.id,
          trackId,
          rating,
        });
      }

      setRatings(prev => ({
        ...prev,
        [trackId]: ratingData,
      }));

      return ratingData;
    } catch (err) {
      setError(err.message);
      throw err;
    }
  };

  const filterTracks = (searchTerm, genre) => {
    let filtered = [...tracks];

    if (searchTerm) {
      const term = searchTerm.toLowerCase();
      filtered = filtered.filter(
        track =>
          track.title?.toLowerCase().includes(term) ||
          track.artist?.toLowerCase().includes(term) ||
          track.album?.toLowerCase().includes(term)
      );
    }

    if (genre && genre !== 'all') {
      filtered = filtered.filter(track => track.genre === genre);
    }

    setFilteredTracks(filtered);
  };

  const value = {
    currentUser,
    setCurrentUser,
    tracks: filteredTracks,
    allTracks: tracks,
    ratings,
    recommendations,
    loading,
    error,
    loadTracks,
    loadRecommendations,
    rateTrack,
    filterTracks,
  };

  return <AppContext.Provider value={value}>{children}</AppContext.Provider>;
};
