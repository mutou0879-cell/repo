const express = require('express');
const router = express.Router();
const db = require('../database/db');
const {
  validateRating,
  validateUpdateRating,
  validateUserId,
  validateRatingId,
  validatePagination
} = require('../middleware/validation');

router.post('/', validateRating, (req, res, next) => {
  try {
    const { user_id, track_id, rating } = req.body;

    const user = db.prepare('SELECT id FROM users WHERE id = ?').get(user_id);
    if (!user) {
      return res.status(404).json({
        error: 'Not found',
        message: 'User not found'
      });
    }

    const track = db.prepare('SELECT id FROM tracks WHERE id = ?').get(track_id);
    if (!track) {
      return res.status(404).json({
        error: 'Not found',
        message: 'Track not found'
      });
    }

    const existingRating = db.prepare(
      'SELECT id FROM ratings WHERE user_id = ? AND track_id = ?'
    ).get(user_id, track_id);

    if (existingRating) {
      return res.status(409).json({
        error: 'Conflict',
        message: 'Rating already exists for this user and track. Use PUT to update.'
      });
    }

    const now = new Date().toISOString();
    const result = db.prepare(`
      INSERT INTO ratings (user_id, track_id, rating, created_at, updated_at)
      VALUES (?, ?, ?, ?, ?)
    `).run(user_id, track_id, rating, now, now);

    const newRating = db.prepare('SELECT * FROM ratings WHERE id = ?').get(result.lastInsertRowid);

    res.status(201).json({
      message: 'Rating created successfully',
      data: newRating
    });
  } catch (error) {
    next(error);
  }
});

router.put('/:id', validateRatingId, validateUpdateRating, (req, res, next) => {
  try {
    const { ratingId } = req;
    const { rating } = req.body;

    const existingRating = db.prepare('SELECT * FROM ratings WHERE id = ?').get(ratingId);

    if (!existingRating) {
      return res.status(404).json({
        error: 'Not found',
        message: 'Rating not found'
      });
    }

    const now = new Date().toISOString();
    db.prepare(`
      UPDATE ratings
      SET rating = ?, updated_at = ?
      WHERE id = ?
    `).run(rating, now, ratingId);

    const updatedRating = db.prepare('SELECT * FROM ratings WHERE id = ?').get(ratingId);

    res.json({
      message: 'Rating updated successfully',
      data: updatedRating
    });
  } catch (error) {
    next(error);
  }
});

router.get('/user/:userId', validateUserId, validatePagination, (req, res, next) => {
  try {
    const { userId } = req;
    const { page, limit, offset } = req.pagination;

    const user = db.prepare('SELECT id FROM users WHERE id = ?').get(userId);
    if (!user) {
      return res.status(404).json({
        error: 'Not found',
        message: 'User not found'
      });
    }

    const totalResult = db.prepare(
      'SELECT COUNT(*) as total FROM ratings WHERE user_id = ?'
    ).get(userId);
    const total = totalResult.total;

    const ratings = db.prepare(`
      SELECT
        r.id,
        r.user_id,
        r.track_id,
        r.rating,
        r.created_at,
        r.updated_at,
        t.title,
        t.artist,
        t.album,
        t.genre,
        t.duration,
        t.year
      FROM ratings r
      JOIN tracks t ON r.track_id = t.id
      WHERE r.user_id = ?
      ORDER BY r.updated_at DESC
      LIMIT ? OFFSET ?
    `).all(userId, limit, offset);

    res.json({
      data: ratings,
      pagination: {
        page,
        limit,
        total,
        totalPages: Math.ceil(total / limit),
        hasNext: offset + limit < total,
        hasPrev: page > 1
      }
    });
  } catch (error) {
    next(error);
  }
});

router.delete('/:id', validateRatingId, (req, res, next) => {
  try {
    const { ratingId } = req;

    const existingRating = db.prepare('SELECT * FROM ratings WHERE id = ?').get(ratingId);

    if (!existingRating) {
      return res.status(404).json({
        error: 'Not found',
        message: 'Rating not found'
      });
    }

    db.prepare('DELETE FROM ratings WHERE id = ?').run(ratingId);

    res.json({
      message: 'Rating deleted successfully'
    });
  } catch (error) {
    next(error);
  }
});

module.exports = router;
