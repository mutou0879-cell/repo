const express = require('express');
const router = express.Router();
const db = require('../database/db');
const { validatePagination } = require('../middleware/validation');

router.get('/', validatePagination, (req, res, next) => {
  try {
    const { page, limit, offset } = req.pagination;
    const { artist, genre, year, search } = req.query;

    let query = 'SELECT * FROM tracks WHERE 1=1';
    const params = [];

    if (artist) {
      query += ' AND artist LIKE ?';
      params.push(`%${artist}%`);
    }

    if (genre) {
      query += ' AND genre LIKE ?';
      params.push(`%${genre}%`);
    }

    if (year) {
      query += ' AND year = ?';
      params.push(parseInt(year));
    }

    if (search) {
      query += ' AND (title LIKE ? OR artist LIKE ? OR album LIKE ?)';
      params.push(`%${search}%`, `%${search}%`, `%${search}%`);
    }

    const countQuery = query.replace('SELECT *', 'SELECT COUNT(*) as total');
    const totalResult = db.prepare(countQuery).get(...params);
    const total = totalResult.total;

    query += ' ORDER BY popularity DESC, title ASC LIMIT ? OFFSET ?';
    params.push(limit, offset);

    const tracks = db.prepare(query).all(...params);

    res.json({
      data: tracks,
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

router.get('/:id', (req, res, next) => {
  try {
    const trackId = parseInt(req.params.id);

    if (isNaN(trackId) || trackId < 1) {
      return res.status(400).json({
        error: 'Validation failed',
        details: ['track id must be a positive integer']
      });
    }

    const track = db.prepare('SELECT * FROM tracks WHERE id = ?').get(trackId);

    if (!track) {
      return res.status(404).json({
        error: 'Not found',
        message: 'Track not found'
      });
    }

    const avgRating = db.prepare(`
      SELECT AVG(rating) as average, COUNT(*) as count
      FROM ratings
      WHERE track_id = ?
    `).get(trackId);

    res.json({
      ...track,
      ratings: {
        average: avgRating.average ? parseFloat(avgRating.average.toFixed(2)) : null,
        count: avgRating.count
      }
    });
  } catch (error) {
    next(error);
  }
});

module.exports = router;
