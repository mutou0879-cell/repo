#!/usr/bin/env node
/**
 * Data loader script for music recommendation system demo.
 * Loads songs, users, and ratings from CSV files into the database.
 */

const fs = require('fs');
const path = require('path');
const readline = require('readline');

// Database configuration from environment variables
const DB_TYPE = process.env.DB_TYPE || 'sqlite';

/**
 * Get database connection based on DB_TYPE environment variable
 */
async function getDatabaseConnection() {
    if (DB_TYPE === 'sqlite') {
        const sqlite3 = require('sqlite3').verbose();
        const dbPath = process.env.DB_PATH || 'music_recommendations.db';
        return new Promise((resolve, reject) => {
            const db = new sqlite3.Database(dbPath, (err) => {
                if (err) reject(err);
                else resolve(db);
            });
        });
    } else if (DB_TYPE === 'postgresql') {
        const { Pool } = require('pg');
        const pool = new Pool({
            host: process.env.DB_HOST || 'localhost',
            port: process.env.DB_PORT || 5432,
            database: process.env.DB_NAME || 'music_rec',
            user: process.env.DB_USER || 'postgres',
            password: process.env.DB_PASSWORD || ''
        });
        return pool;
    } else if (DB_TYPE === 'mysql') {
        const mysql = require('mysql2/promise');
        const connection = await mysql.createConnection({
            host: process.env.DB_HOST || 'localhost',
            port: process.env.DB_PORT || 3306,
            database: process.env.DB_NAME || 'music_rec',
            user: process.env.DB_USER || 'root',
            password: process.env.DB_PASSWORD || ''
        });
        return connection;
    } else {
        throw new Error(`Unsupported DB_TYPE: ${DB_TYPE}`);
    }
}

/**
 * Parse CSV file and return array of objects
 */
async function parseCSV(filePath) {
    const results = [];
    const fileStream = fs.createReadStream(filePath);
    const rl = readline.createInterface({
        input: fileStream,
        crlfDelay: Infinity
    });

    let headers = null;
    for await (const line of rl) {
        if (!headers) {
            headers = line.split(',');
        } else {
            const values = line.split(',');
            const obj = {};
            headers.forEach((header, index) => {
                obj[header] = values[index];
            });
            results.push(obj);
        }
    }
    return results;
}

/**
 * Create database tables if they don't exist
 */
async function createTables(db) {
    console.log('Creating tables...');
    
    const queries = [
        `CREATE TABLE IF NOT EXISTS songs (
            song_id INTEGER PRIMARY KEY,
            title TEXT NOT NULL,
            artist TEXT NOT NULL,
            album TEXT,
            genre TEXT,
            year INTEGER,
            duration_seconds INTEGER,
            popularity_score INTEGER
        )`,
        `CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            username TEXT UNIQUE NOT NULL,
            email TEXT UNIQUE NOT NULL,
            join_date TEXT,
            favorite_genres TEXT
        )`,
        `CREATE TABLE IF NOT EXISTS ratings (
            rating_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            song_id INTEGER NOT NULL,
            rating INTEGER NOT NULL,
            timestamp TEXT,
            FOREIGN KEY (user_id) REFERENCES users (user_id),
            FOREIGN KEY (song_id) REFERENCES songs (song_id)
        )`
    ];

    if (DB_TYPE === 'sqlite') {
        for (const query of queries) {
            await new Promise((resolve, reject) => {
                db.run(query, (err) => {
                    if (err) reject(err);
                    else resolve();
                });
            });
        }
    } else {
        for (const query of queries) {
            await db.query(query);
        }
    }
    
    console.log('✓ Tables created successfully');
}

/**
 * Load songs from CSV
 */
async function loadSongs(db, dataDir) {
    console.log('\nLoading songs...');
    const songsFile = path.join(dataDir, 'songs.csv');
    const songs = await parseCSV(songsFile);
    
    const query = `INSERT OR REPLACE INTO songs 
        (song_id, title, artist, album, genre, year, duration_seconds, popularity_score)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)`;
    
    let count = 0;
    for (const song of songs) {
        if (DB_TYPE === 'sqlite') {
            await new Promise((resolve, reject) => {
                db.run(query, [
                    parseInt(song.song_id),
                    song.title,
                    song.artist,
                    song.album,
                    song.genre,
                    parseInt(song.year),
                    parseInt(song.duration_seconds),
                    parseInt(song.popularity_score)
                ], (err) => {
                    if (err) reject(err);
                    else resolve();
                });
            });
        } else {
            await db.query(query, [
                parseInt(song.song_id),
                song.title,
                song.artist,
                song.album,
                song.genre,
                parseInt(song.year),
                parseInt(song.duration_seconds),
                parseInt(song.popularity_score)
            ]);
        }
        count++;
    }
    
    console.log(`✓ Loaded ${count} songs`);
}

/**
 * Load users from CSV
 */
async function loadUsers(db, dataDir) {
    console.log('\nLoading users...');
    const usersFile = path.join(dataDir, 'users.csv');
    const users = await parseCSV(usersFile);
    
    const query = `INSERT OR REPLACE INTO users 
        (user_id, username, email, join_date, favorite_genres)
        VALUES (?, ?, ?, ?, ?)`;
    
    let count = 0;
    for (const user of users) {
        if (DB_TYPE === 'sqlite') {
            await new Promise((resolve, reject) => {
                db.run(query, [
                    parseInt(user.user_id),
                    user.username,
                    user.email,
                    user.join_date,
                    user.favorite_genres
                ], (err) => {
                    if (err) reject(err);
                    else resolve();
                });
            });
        } else {
            await db.query(query, [
                parseInt(user.user_id),
                user.username,
                user.email,
                user.join_date,
                user.favorite_genres
            ]);
        }
        count++;
    }
    
    console.log(`✓ Loaded ${count} users`);
}

/**
 * Load ratings from CSV
 */
async function loadRatings(db, dataDir) {
    console.log('\nLoading ratings...');
    const ratingsFile = path.join(dataDir, 'ratings.csv');
    const ratings = await parseCSV(ratingsFile);
    
    const query = `INSERT OR REPLACE INTO ratings 
        (rating_id, user_id, song_id, rating, timestamp)
        VALUES (?, ?, ?, ?, ?)`;
    
    let count = 0;
    for (const rating of ratings) {
        if (DB_TYPE === 'sqlite') {
            await new Promise((resolve, reject) => {
                db.run(query, [
                    parseInt(rating.rating_id),
                    parseInt(rating.user_id),
                    parseInt(rating.song_id),
                    parseInt(rating.rating),
                    rating.timestamp
                ], (err) => {
                    if (err) reject(err);
                    else resolve();
                });
            });
        } else {
            await db.query(query, [
                parseInt(rating.rating_id),
                parseInt(rating.user_id),
                parseInt(rating.song_id),
                parseInt(rating.rating),
                rating.timestamp
            ]);
        }
        count++;
    }
    
    console.log(`✓ Loaded ${count} ratings`);
}

/**
 * Print database summary
 */
async function printSummary(db) {
    console.log('\n' + '='.repeat(50));
    console.log('DATABASE SUMMARY');
    console.log('='.repeat(50));
    
    const getSongCount = () => {
        if (DB_TYPE === 'sqlite') {
            return new Promise((resolve, reject) => {
                db.get('SELECT COUNT(*) as count FROM songs', (err, row) => {
                    if (err) reject(err);
                    else resolve(row.count);
                });
            });
        } else {
            return db.query('SELECT COUNT(*) as count FROM songs')
                .then(result => result.rows[0].count);
        }
    };
    
    const getUserCount = () => {
        if (DB_TYPE === 'sqlite') {
            return new Promise((resolve, reject) => {
                db.get('SELECT COUNT(*) as count FROM users', (err, row) => {
                    if (err) reject(err);
                    else resolve(row.count);
                });
            });
        } else {
            return db.query('SELECT COUNT(*) as count FROM users')
                .then(result => result.rows[0].count);
        }
    };
    
    const getRatingCount = () => {
        if (DB_TYPE === 'sqlite') {
            return new Promise((resolve, reject) => {
                db.get('SELECT COUNT(*) as count FROM ratings', (err, row) => {
                    if (err) reject(err);
                    else resolve(row.count);
                });
            });
        } else {
            return db.query('SELECT COUNT(*) as count FROM ratings')
                .then(result => result.rows[0].count);
        }
    };
    
    console.log(`Total songs: ${await getSongCount()}`);
    console.log(`Total users: ${await getUserCount()}`);
    console.log(`Total ratings: ${await getRatingCount()}`);
    console.log('='.repeat(50));
}

/**
 * Main function
 */
async function main() {
    console.log('='.repeat(50));
    console.log('Music Recommendation System - Data Loader');
    console.log('='.repeat(50));
    
    // Get data directory
    const scriptDir = __dirname;
    const projectDir = path.dirname(scriptDir);
    const dataDir = path.join(projectDir, 'data');
    
    if (!fs.existsSync(dataDir)) {
        console.error(`Error: Data directory not found: ${dataDir}`);
        process.exit(1);
    }
    
    // Connect to database
    console.log(`\nConnecting to database (type: ${DB_TYPE})...`);
    let db;
    try {
        db = await getDatabaseConnection();
        console.log('✓ Connected successfully');
    } catch (err) {
        console.error(`Error connecting to database: ${err.message}`);
        process.exit(1);
    }
    
    try {
        // Create tables
        await createTables(db);
        
        // Load data
        await loadSongs(db, dataDir);
        await loadUsers(db, dataDir);
        await loadRatings(db, dataDir);
        
        // Print summary
        await printSummary(db);
        
        console.log('\n✓ Data loading completed successfully!');
        
    } catch (err) {
        console.error(`\n✗ Error during data loading: ${err.message}`);
        process.exit(1);
    } finally {
        if (DB_TYPE === 'sqlite') {
            db.close();
        } else {
            await db.end();
        }
    }
}

// Run main function
main().catch(err => {
    console.error(`Fatal error: ${err.message}`);
    process.exit(1);
});
