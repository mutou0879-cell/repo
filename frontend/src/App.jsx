import { useState } from 'react';
import { AppProvider, useApp } from './context/AppContext';
import Header from './components/Header';
import UserSelection from './pages/UserSelection';
import MusicBrowser from './pages/MusicBrowser';
import Recommendations from './pages/Recommendations';
import './styles/App.css';

const AppContent = () => {
  const { currentUser, setCurrentUser } = useApp();
  const [currentPage, setCurrentPage] = useState('browse');

  const handleUserSelected = (user) => {
    setCurrentUser(user);
    setCurrentPage('browse');
  };

  const handleLogout = () => {
    setCurrentUser(null);
    setCurrentPage('browse');
  };

  const handleNavigate = (page) => {
    setCurrentPage(page);
  };

  if (!currentUser) {
    return <UserSelection onUserSelected={handleUserSelected} />;
  }

  return (
    <div className="app">
      <Header
        currentPage={currentPage}
        onNavigate={handleNavigate}
        onLogout={handleLogout}
      />
      <main className="container">
        {currentPage === 'browse' && <MusicBrowser />}
        {currentPage === 'recommendations' && <Recommendations />}
      </main>
    </div>
  );
};

function App() {
  return (
    <AppProvider>
      <AppContent />
    </AppProvider>
  );
}

export default App;
