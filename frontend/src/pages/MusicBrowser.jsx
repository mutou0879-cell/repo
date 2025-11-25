import { useState, useEffect } from 'react';
import { useApp } from '../context/AppContext';
import TrackCard from '../components/TrackCard';
import SearchFilters from '../components/SearchFilters';
import './MusicBrowser.css';

const MusicBrowser = () => {
  const { tracks, allTracks, loadTracks, loading, error, filterTracks } = useApp();
  const [searchTerm, setSearchTerm] = useState('');
  const [selectedGenre, setSelectedGenre] = useState('all');

  useEffect(() => {
    loadTracks();
  }, []);

  useEffect(() => {
    filterTracks(searchTerm, selectedGenre);
  }, [searchTerm, selectedGenre, allTracks]);

  const genres = ['all', ...new Set(allTracks.map(track => track.genre).filter(Boolean))];

  const handleSearch = (term) => {
    setSearchTerm(term);
  };

  const handleGenreChange = (genre) => {
    setSelectedGenre(genre);
  };

  return (
    <div className="music-browser">
      <div className="browser-header">
        <h1>Music Library</h1>
        <p>Browse and rate your favorite tracks</p>
      </div>

      <SearchFilters
        searchTerm={searchTerm}
        onSearchChange={handleSearch}
        selectedGenre={selectedGenre}
        onGenreChange={handleGenreChange}
        genres={genres}
      />

      {error && <div className="error">{error}</div>}

      {loading ? (
        <div className="loading">
          <div className="spinner"></div>
          Loading tracks...
        </div>
      ) : tracks.length === 0 ? (
        <div className="empty-state">
          <h2>No tracks found</h2>
          {searchTerm || selectedGenre !== 'all' ? (
            <p>Try adjusting your search or filters</p>
          ) : (
            <p>The music library is empty</p>
          )}
        </div>
      ) : (
        <>
          <div className="results-count">
            Showing {tracks.length} of {allTracks.length} tracks
          </div>
          <div className="tracks-grid">
            {tracks.map(track => (
              <TrackCard key={track.id} track={track} />
            ))}
          </div>
        </>
      )}
    </div>
  );
};

export default MusicBrowser;
