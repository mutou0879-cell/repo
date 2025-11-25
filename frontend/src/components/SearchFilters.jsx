import './SearchFilters.css';

const SearchFilters = ({ searchTerm, onSearchChange, selectedGenre, onGenreChange, genres }) => {
  return (
    <div className="search-filters">
      <div className="search-box">
        <input
          type="text"
          className="input search-input"
          placeholder="Search by title, artist, or album..."
          value={searchTerm}
          onChange={(e) => onSearchChange(e.target.value)}
        />
        <span className="search-icon">🔍</span>
      </div>

      <div className="filter-box">
        <label htmlFor="genre-select">Genre:</label>
        <select
          id="genre-select"
          className="select genre-select"
          value={selectedGenre}
          onChange={(e) => onGenreChange(e.target.value)}
        >
          {genres.map(genre => (
            <option key={genre} value={genre}>
              {genre === 'all' ? 'All Genres' : genre}
            </option>
          ))}
        </select>
      </div>
    </div>
  );
};

export default SearchFilters;
