function validateRating(req, res, next) {
  const { user_id, track_id, rating } = req.body;

  const errors = [];

  if (!user_id || typeof user_id !== 'number' || user_id < 1) {
    errors.push('user_id must be a positive integer');
  }

  if (!track_id || typeof track_id !== 'number' || track_id < 1) {
    errors.push('track_id must be a positive integer');
  }

  if (!rating || typeof rating !== 'number' || rating < 1 || rating > 5) {
    errors.push('rating must be an integer between 1 and 5');
  }

  if (errors.length > 0) {
    return res.status(400).json({
      error: 'Validation failed',
      details: errors
    });
  }

  next();
}

function validateUpdateRating(req, res, next) {
  const { rating } = req.body;

  if (!rating || typeof rating !== 'number' || rating < 1 || rating > 5) {
    return res.status(400).json({
      error: 'Validation failed',
      details: ['rating must be an integer between 1 and 5']
    });
  }

  next();
}

function validatePagination(req, res, next) {
  const page = parseInt(req.query.page) || 1;
  const limit = parseInt(req.query.limit) || 10;

  if (page < 1) {
    return res.status(400).json({
      error: 'Validation failed',
      details: ['page must be a positive integer']
    });
  }

  if (limit < 1 || limit > 100) {
    return res.status(400).json({
      error: 'Validation failed',
      details: ['limit must be between 1 and 100']
    });
  }

  req.pagination = {
    page,
    limit,
    offset: (page - 1) * limit
  };

  next();
}

function validateUserId(req, res, next) {
  const userId = parseInt(req.params.userId);

  if (isNaN(userId) || userId < 1) {
    return res.status(400).json({
      error: 'Validation failed',
      details: ['userId must be a positive integer']
    });
  }

  req.userId = userId;
  next();
}

function validateRatingId(req, res, next) {
  const ratingId = parseInt(req.params.id);

  if (isNaN(ratingId) || ratingId < 1) {
    return res.status(400).json({
      error: 'Validation failed',
      details: ['rating id must be a positive integer']
    });
  }

  req.ratingId = ratingId;
  next();
}

module.exports = {
  validateRating,
  validateUpdateRating,
  validatePagination,
  validateUserId,
  validateRatingId
};
