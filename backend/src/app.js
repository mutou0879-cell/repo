const express = require('express');
const cors = require('cors');
const tracksRouter = require('./routes/tracks');
const ratingsRouter = require('./routes/ratings');
const recommendationsRouter = require('./routes/recommendations');
const { errorHandler, notFoundHandler } = require('./middleware/errorHandler');

const app = express();

app.use(cors());
app.use(express.json());
app.use(express.urlencoded({ extended: true }));

app.get('/', (req, res) => {
  res.json({
    message: 'Music API Server',
    version: '1.0.0',
    endpoints: {
      tracks: 'GET /api/tracks - List tracks with pagination and filters',
      trackById: 'GET /api/tracks/:id - Get track details with ratings',
      createRating: 'POST /api/ratings - Submit a new rating',
      updateRating: 'PUT /api/ratings/:id - Update an existing rating',
      deleteRating: 'DELETE /api/ratings/:id - Delete a rating',
      userRatings: 'GET /api/ratings/user/:userId - Get user rating history',
      recommendations: 'GET /api/recommendations/:userId - Get recommendations for user'
    }
  });
});

app.get('/health', (req, res) => {
  res.json({ status: 'ok', timestamp: new Date().toISOString() });
});

app.use('/api/tracks', tracksRouter);
app.use('/api/ratings', ratingsRouter);
app.use('/api/recommendations', recommendationsRouter);

app.use(notFoundHandler);
app.use(errorHandler);

module.exports = app;
