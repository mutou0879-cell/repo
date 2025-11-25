const app = require('./app');
const { seedDatabase } = require('./database/seed');
const db = require('./database/db');

const PORT = process.env.PORT || 3000;

function checkIfDatabaseEmpty() {
  const result = db.prepare('SELECT COUNT(*) as count FROM tracks').get();
  return result.count === 0;
}

function startServer() {
  try {
    if (checkIfDatabaseEmpty()) {
      console.log('Database is empty. Seeding with initial data...');
      seedDatabase();
      console.log('Database seeded successfully!\n');
    } else {
      console.log('Database already contains data. Skipping seed.\n');
    }

    app.listen(PORT, () => {
      console.log(`🎵 Music API Server is running on port ${PORT}`);
      console.log(`📍 API documentation: http://localhost:${PORT}/`);
      console.log(`💚 Health check: http://localhost:${PORT}/health`);
      console.log('\nAvailable endpoints:');
      console.log(`  GET    http://localhost:${PORT}/api/tracks`);
      console.log(`  GET    http://localhost:${PORT}/api/tracks/:id`);
      console.log(`  POST   http://localhost:${PORT}/api/ratings`);
      console.log(`  PUT    http://localhost:${PORT}/api/ratings/:id`);
      console.log(`  DELETE http://localhost:${PORT}/api/ratings/:id`);
      console.log(`  GET    http://localhost:${PORT}/api/ratings/user/:userId`);
      console.log(`  GET    http://localhost:${PORT}/api/recommendations/:userId`);
    });
  } catch (error) {
    console.error('Failed to start server:', error);
    process.exit(1);
  }
}

startServer();
