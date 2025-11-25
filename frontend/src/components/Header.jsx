import { useApp } from '../context/AppContext';
import './Header.css';

const Header = ({ currentPage, onNavigate, onLogout }) => {
  const { currentUser } = useApp();

  return (
    <header className="header">
      <div className="header-content">
        <h1>🎵 Music Demo</h1>
        
        <nav className="nav">
          <button
            className={`nav-link ${currentPage === 'browse' ? 'active' : ''}`}
            onClick={() => onNavigate('browse')}
          >
            Browse Music
          </button>
          <button
            className={`nav-link ${currentPage === 'recommendations' ? 'active' : ''}`}
            onClick={() => onNavigate('recommendations')}
          >
            Recommendations
          </button>
        </nav>

        {currentUser && (
          <div className="user-info">
            <div className="user-badge">
              <span className="user-avatar-small">
                {currentUser.name.charAt(0).toUpperCase()}
              </span>
              {currentUser.name}
            </div>
            <button className="btn btn-secondary btn-small" onClick={onLogout}>
              Switch User
            </button>
          </div>
        )}
      </div>
    </header>
  );
};

export default Header;
