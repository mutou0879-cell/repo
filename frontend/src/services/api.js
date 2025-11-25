const API_BASE_URL = '/api';

const handleResponse = async (response) => {
  if (!response.ok) {
    const error = await response.json().catch(() => ({ message: 'Network error' }));
    throw new Error(error.message || 'Something went wrong');
  }
  return response.json();
};

export const api = {
  // User endpoints
  getUsers: async () => {
    const response = await fetch(`${API_BASE_URL}/users`);
    return handleResponse(response);
  },

  createUser: async (userData) => {
    const response = await fetch(`${API_BASE_URL}/users`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(userData),
    });
    return handleResponse(response);
  },

  // Music endpoints
  getTracks: async (params = {}) => {
    const queryString = new URLSearchParams(params).toString();
    const url = queryString ? `${API_BASE_URL}/tracks?${queryString}` : `${API_BASE_URL}/tracks`;
    const response = await fetch(url);
    return handleResponse(response);
  },

  getTrack: async (trackId) => {
    const response = await fetch(`${API_BASE_URL}/tracks/${trackId}`);
    return handleResponse(response);
  },

  // Rating endpoints
  getRatings: async (userId) => {
    const response = await fetch(`${API_BASE_URL}/ratings?userId=${userId}`);
    return handleResponse(response);
  },

  rateTrack: async (ratingData) => {
    const response = await fetch(`${API_BASE_URL}/ratings`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(ratingData),
    });
    return handleResponse(response);
  },

  updateRating: async (ratingId, ratingData) => {
    const response = await fetch(`${API_BASE_URL}/ratings/${ratingId}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(ratingData),
    });
    return handleResponse(response);
  },

  // Recommendations endpoint
  getRecommendations: async (userId) => {
    const response = await fetch(`${API_BASE_URL}/recommendations?userId=${userId}`);
    return handleResponse(response);
  },
};
