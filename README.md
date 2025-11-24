# Music Demo App

A React-based music rating and recommendation application built with Vite.

## Features

- **User Management**: Select or create demo users
- **Music Browser**: Browse, search, and filter music tracks
- **Rating System**: Rate tracks with a 5-star rating system
- **Recommendations**: Get personalized track recommendations based on ratings

## Tech Stack

- **Frontend Framework**: React 19
- **Build Tool**: Vite
- **State Management**: React Context API
- **Styling**: CSS with CSS Variables

## Getting Started

### Prerequisites

- Node.js (v18 or higher recommended)
- npm or yarn

### Installation

1. Clone the repository
2. Install dependencies:

```bash
npm install
```

### Development

Run the development server:

```bash
npm run dev
```

The app will be available at `http://localhost:3000`

### Build

Build for production:

```bash
npm run build
```

Preview production build:

```bash
npm run preview
```

## Project Structure

```
src/
├── components/       # Reusable UI components
│   ├── Header.jsx
│   ├── TrackCard.jsx
│   ├── RatingStars.jsx
│   └── SearchFilters.jsx
├── pages/           # Page components
│   ├── UserSelection.jsx
│   ├── MusicBrowser.jsx
│   └── Recommendations.jsx
├── context/         # State management
│   └── AppContext.jsx
├── services/        # API service layer
│   └── api.js
├── styles/          # Global styles
│   └── App.css
├── App.jsx          # Main app component
└── main.jsx         # Entry point
```

## API Integration

The app expects a backend API with the following endpoints:

- `GET /api/users` - Get all users
- `POST /api/users` - Create a new user
- `GET /api/tracks` - Get all tracks (with optional query params)
- `GET /api/tracks/:id` - Get a specific track
- `GET /api/ratings?userId=:id` - Get user ratings
- `POST /api/ratings` - Create a rating
- `PUT /api/ratings/:id` - Update a rating
- `GET /api/recommendations?userId=:id` - Get recommendations

The Vite dev server is configured to proxy `/api` requests to `http://localhost:5000`.

## Features in Detail

### User Selection
- View existing demo users
- Create new demo users
- User selection persists in localStorage

### Music Browser
- Browse all available tracks
- Search by title, artist, or album
- Filter by genre
- Rate tracks with instant feedback

### Recommendations
- View personalized recommendations
- Based on user ratings and preferences
- Highlighted with special badge

## Responsive Design

The app is fully responsive and works well on:
- Desktop (1400px+)
- Tablet (768px - 1400px)
- Mobile (< 768px)

## License

ISC
