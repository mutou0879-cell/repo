const express = require('express');
const router = express.Router();
const db = require('../database/db');
const { validateUserId } = require('../middleware/validation');

router.get('/:userId', validateUserId, (req, res, next) => {
  try {
    const { userId } = req;
    const limit = parseInt(req.query.limit) || 10;

    const user = db.prepare('SELECT id FROM users WHERE id = ?').get(userId);
    if (!user) {
      return res.status(404).json({
        error: 'Not found',
        message: 'User not found'
      });
    }

    const userRatings = db.prepare(`
      SELECT track_id, rating
      FROM ratings
      WHERE user_id = ?
    `).all(userId);

    const ratedTrackIds = userRatings.map(r => r.track_id);
    const highRatedTracks = userRatings.filter(r => r.rating >= 4);

    let recommendations = [];

    if (highRatedTracks.length > 0) {
      const genres = db.prepare(`
        SELECT DISTINCT genre
        FROM tracks
        WHERE id IN (${highRatedTracks.map(r => r.track_id).join(',')})
        AND genre IS NOT NULL
      `).all();

      const genreList = genres.map(g => g.genre);

      if (genreList.length > 0) {
        let excludeClause = '';
        if (ratedTrackIds.length > 0) {
          excludeClause = `AND id NOT IN (${ratedTrackIds.join(',')})`;
        }

        recommendations = db.prepare(`
          SELECT *
          FROM tracks
          WHERE genre IN (${genreList.map(() => '?').join(',')})
          ${excludeClause}
          ORDER BY popularity DESC
          LIMIT ?
        `).all(...genreList, limit);
      }
    }

    if (recommendations.length < limit) {
      let excludeClause = '';
      if (ratedTrackIds.length > 0) {
        excludeClause = `WHERE id NOT IN (${ratedTrackIds.join(',')})`;
      }

      const popularTracks = db.prepare(`
        SELECT *
        FROM tracks
        ${excludeClause}
        ORDER BY popularity DESC
        LIMIT ?
      `).all(limit - recommendations.length);

      recommendations = [...recommendations, ...popularTracks];
    }

    res.json({
      message: 'Recommendations generated based on user ratings and popular tracks',
      note: 'This is a placeholder recommendation algorithm. A production system would use collaborative filtering or machine learning.',
      data: recommendations.slice(0, limit),
      metadata: {
        user_id: userId,
        total_user_ratings: userRatings.length,
        recommendation_count: Math.min(recommendations.length, limit)
      }
    });
  } catch (error) {
    next(error);
  }
});

module.exports = router;
