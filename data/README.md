# Demo Music Dataset

This directory contains a curated subset of music data for seeding the recommendation system demo.

## Dataset Files

### songs.csv
Contains 50 carefully selected classic and popular songs across multiple genres.

**Columns:**
- `song_id`: Unique identifier for each song
- `title`: Song title
- `artist`: Artist or band name
- `album`: Album name
- `genre`: Music genre
- `year`: Release year
- `duration_seconds`: Song length in seconds
- `popularity_score`: Popularity rating (0-100)

**Genres included:** Rock, Pop, Jazz, Soul, Funk, Hip Hop, Grunge, Folk Rock, Country Rap, Synth-pop, Big Band

### users.csv
Contains 5 demo users with different music preferences.

**Columns:**
- `user_id`: Unique identifier for each user
- `username`: Username for login
- `email`: User email address
- `join_date`: Account creation date
- `favorite_genres`: Pipe-separated list of favorite genres

**Demo Users:**
- alice_music (prefers Rock & Pop)
- bob_beats (prefers Jazz & Soul)
- charlie_tunes (prefers Hip Hop & Funk)
- diana_songs (prefers Pop & Soul)
- evan_melody (prefers Rock & Grunge)

### ratings.csv
Contains 25 sample ratings from demo users.

**Columns:**
- `rating_id`: Unique identifier for each rating
- `user_id`: ID of the user who rated
- `song_id`: ID of the song rated
- `rating`: Rating value (1-5 stars)
- `timestamp`: When the rating was given

## Data Loading

To load this data into your database, use the provided loading scripts:

### Python
```bash
python scripts/load_data.py
```

### Node.js
```bash
node scripts/load_data.js
```

### Manual Import
If your database supports CSV import, you can import directly:

**PostgreSQL:**
```sql
COPY songs FROM '/path/to/data/songs.csv' DELIMITER ',' CSV HEADER;
COPY users FROM '/path/to/data/users.csv' DELIMITER ',' CSV HEADER;
COPY ratings FROM '/path/to/data/ratings.csv' DELIMITER ',' CSV HEADER;
```

**MySQL:**
```sql
LOAD DATA INFILE '/path/to/data/songs.csv' 
INTO TABLE songs 
FIELDS TERMINATED BY ',' 
ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 ROWS;
```

## Data Characteristics

- **Total Songs:** 50
- **Total Users:** 5
- **Total Ratings:** 25
- **Rating Distribution:** Mostly 4-5 stars (simulating positive engagement)
- **Time Period:** Songs from 1939 to 2019 (80 years of music history)
- **Genre Diversity:** 11 different genres represented

This dataset is designed to provide meaningful recommendations while being small enough for quick demos and testing.
