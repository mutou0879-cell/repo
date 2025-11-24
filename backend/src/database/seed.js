const db = require('./db');
const fs = require('fs');
const path = require('path');

function clearDatabase() {
  console.log('Clearing existing data...');
  db.exec(`
    DELETE FROM ratings;
    DELETE FROM tracks;
    DELETE FROM users;
    DELETE FROM sqlite_sequence;
  `);
}

function seedDatabase() {
  const seedDataPath = path.join(__dirname, '..', '..', 'data', 'seed-data.json');
  const seedData = JSON.parse(fs.readFileSync(seedDataPath, 'utf-8'));

  console.log('Seeding database...');

  const insertUser = db.prepare(`
    INSERT INTO users (id, username, email, created_at)
    VALUES (@id, @username, @email, @created_at)
  `);

  const insertTrack = db.prepare(`
    INSERT INTO tracks (id, title, artist, album, genre, duration, year, popularity)
    VALUES (@id, @title, @artist, @album, @genre, @duration, @year, @popularity)
  `);

  const insertRating = db.prepare(`
    INSERT INTO ratings (id, user_id, track_id, rating, created_at, updated_at)
    VALUES (@id, @user_id, @track_id, @rating, @created_at, @updated_at)
  `);

  const seedAll = db.transaction(() => {
    console.log(`Inserting ${seedData.users.length} users...`);
    for (const user of seedData.users) {
      insertUser.run(user);
    }

    console.log(`Inserting ${seedData.tracks.length} tracks...`);
    for (const track of seedData.tracks) {
      insertTrack.run(track);
    }

    console.log(`Inserting ${seedData.ratings.length} ratings...`);
    for (const rating of seedData.ratings) {
      insertRating.run(rating);
    }
  });

  seedAll();
  console.log('Database seeded successfully!');
}

function main() {
  try {
    clearDatabase();
    seedDatabase();
    console.log('\nSeed complete! Database is ready.');
  } catch (error) {
    console.error('Error seeding database:', error);
    process.exit(1);
  }
}

if (require.main === module) {
  main();
}

module.exports = { clearDatabase, seedDatabase };
