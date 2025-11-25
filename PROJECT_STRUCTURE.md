# Project Structure

This document describes the organization of the music recommendation system demo project.

## Directory Tree

```
music-recommendation-system/
│
├── data/                          # Demo dataset files
│   ├── README.md                  # Data documentation
│   ├── songs.csv                  # 50 curated songs
│   ├── users.csv                  # 5 demo user profiles
│   └── ratings.csv                # 25 sample ratings
│
├── scripts/                       # Data loading and utility scripts
│   ├── README.md                  # Scripts documentation
│   ├── load_data.py              # Python data loader
│   └── load_data.js              # Node.js data loader
│
├── docs/                          # Documentation and guides
│   ├── demo_checklist.md         # Presentation checklist
│   └── sample_output.md          # Example API responses and outputs
│
├── README.md                      # Main documentation with full demo guide
├── QUICKSTART.md                  # Quick setup guide (5 minutes)
├── PROJECT_STRUCTURE.md           # This file
│
├── .gitignore                     # Git ignore rules
├── .env.example                   # Environment variables template
│
├── requirements.txt               # Python dependencies
└── package.json                   # Node.js dependencies and scripts
```

## File Descriptions

### Root Directory

#### README.md
**Purpose:** Comprehensive documentation covering:
- Overview and features
- Prerequisites and dependencies
- Complete setup instructions
- Detailed demo scenario (step-by-step)
- Troubleshooting guide
- API reference
- Demo tips and best practices

**Target Audience:** Anyone setting up or presenting the demo

#### QUICKSTART.md
**Purpose:** Fast-track guide to get running in 5 minutes
- Minimal setup steps
- Quick verification commands
- Common issues and fixes
- Demo user account list

**Target Audience:** Experienced developers who want to get started quickly

#### PROJECT_STRUCTURE.md
**Purpose:** This file - explains project organization

**Target Audience:** Developers exploring the codebase

### Data Directory (`data/`)

Contains all demo dataset files and documentation.

#### songs.csv
- 50 carefully curated songs
- Spans 80 years (1939-2019)
- 11 different genres
- Includes: ID, title, artist, album, genre, year, duration, popularity score

#### users.csv
- 5 demo user profiles
- Different genre preferences (Rock/Pop, Jazz/Soul, Hip Hop/Funk, etc.)
- Realistic data for testing personalization

#### ratings.csv
- 25 pre-loaded ratings
- 5 ratings per user
- Ratings from 3-5 stars (positive engagement)
- Includes timestamps

#### README.md (data/)
- Detailed data structure explanation
- Column descriptions
- Loading instructions for different databases
- Data characteristics and statistics

### Scripts Directory (`scripts/`)

Utility scripts for data loading and management.

#### load_data.py
**Purpose:** Python script to load demo data into database
- Works with SQLite, PostgreSQL, MySQL
- Creates tables automatically
- Loads all CSV files
- Provides summary statistics
- Error handling and validation

**Usage:**
```bash
python scripts/load_data.py
```

#### load_data.js
**Purpose:** Node.js equivalent of the Python loader
- Same functionality as Python version
- Async/await for better performance
- Promise-based database operations

**Usage:**
```bash
node scripts/load_data.js
```

#### README.md (scripts/)
- Detailed script documentation
- Environment variable configuration
- Usage examples
- Troubleshooting tips
- Template for custom scripts

### Documentation Directory (`docs/`)

Additional documentation and reference materials.

#### demo_checklist.md
**Purpose:** Complete presentation guide
- Pre-demo preparation checklist
- Minute-by-minute demo script
- Q&A preparation
- Backup plans for common issues
- Time variations (5 min, 15 min, 30 min demos)
- Success metrics

**Target Audience:** Presenters and demo facilitators

#### sample_output.md
**Purpose:** Example outputs and API responses
- Data loading output
- API response examples
- User profile displays
- Recommendation displays
- Genre statistics
- Terminal command examples

**Target Audience:** Developers and testers

### Configuration Files

#### .gitignore
**Purpose:** Specifies files Git should ignore
- Database files (*.db, *.sqlite)
- Virtual environments (venv/, node_modules/)
- IDE files (.vscode/, .idea/)
- Environment files (.env)
- Log files (*.log)

#### .env.example
**Purpose:** Template for environment variables
- Database configuration
- Flask/Express settings
- Secret keys
- CORS settings
- Recommendation engine parameters
- Logging configuration

**Usage:**
```bash
cp .env.example .env
# Edit .env with your settings
```

#### requirements.txt
**Purpose:** Python package dependencies
- Flask and Flask-CORS
- Database drivers (optional)
- Data processing libraries (pandas, numpy)
- Development tools (commented out)

**Usage:**
```bash
pip install -r requirements.txt
```

#### package.json
**Purpose:** Node.js project configuration
- Project metadata
- Dependencies (express, cors, sqlite3)
- Scripts (start, dev, load-data)
- Dev dependencies (nodemon, jest)

**Usage:**
```bash
npm install
npm run load-data
npm start
```

## Workflow

### Initial Setup
1. Clone repository
2. Review `README.md` or `QUICKSTART.md`
3. Install dependencies (`requirements.txt` or `package.json`)
4. Copy `.env.example` to `.env` (optional)
5. Load demo data: `python scripts/load_data.py`

### Development
1. Start backend server
2. Start frontend (if separate)
3. Access application in browser
4. Test with demo users from `data/users.csv`

### Demo Presentation
1. Follow `docs/demo_checklist.md`
2. Use demo scenario from `README.md`
3. Reference `docs/sample_output.md` for expected outputs

### Troubleshooting
1. Check `README.md` troubleshooting section
2. Review `QUICKSTART.md` for common issues
3. Verify data loading with `scripts/README.md`

## Key Features by File

### For Setup:
- `QUICKSTART.md` - Fast setup
- `README.md` - Detailed setup
- `.env.example` - Configuration template
- `requirements.txt` or `package.json` - Dependencies

### For Data:
- `data/songs.csv` - Song catalog
- `data/users.csv` - User profiles
- `data/ratings.csv` - Rating history
- `scripts/load_data.py` - Data loader

### For Demo:
- `docs/demo_checklist.md` - Presentation guide
- `README.md` - Demo scenario
- `docs/sample_output.md` - Expected results

### For Development:
- `scripts/` - Utility scripts
- `.gitignore` - Version control
- `PROJECT_STRUCTURE.md` - Architecture

## Adding New Files

### New Data Files
Place in `data/` directory and update `data/README.md`

### New Scripts
Place in `scripts/` directory and update `scripts/README.md`

### New Documentation
Place in `docs/` directory and link from main `README.md`

### New Configuration
Add to root directory and document in `README.md`

## File Size Summary

- **CSV files:** Small (~10-50 KB total)
- **Documentation:** ~100-150 KB total
- **Scripts:** ~20-30 KB total
- **Total project:** < 300 KB (excluding dependencies and .git)

## Maintenance

### Regular Updates
- Keep song dataset current
- Update user preferences
- Refresh ratings data
- Update documentation with feedback

### Version Control
- Commit data files
- Commit scripts and documentation
- Do NOT commit: databases, .env, node_modules/, venv/

## Best Practices

1. **Always start with README.md** - Comprehensive guide
2. **Use QUICKSTART.md** for speed
3. **Follow demo_checklist.md** for presentations
4. **Reference sample_output.md** for validation
5. **Keep data/ directory clean** - Only CSV files
6. **Document any changes** - Update relevant README files

## Questions?

See the main `README.md` for full documentation and support information.
