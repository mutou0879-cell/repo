import { useState, useEffect } from 'react';
import { useApp } from '../context/AppContext';
import { api } from '../services/api';
import './UserSelection.css';

const UserSelection = ({ onUserSelected }) => {
  const { setCurrentUser } = useApp();
  const [users, setUsers] = useState([]);
  const [newUserName, setNewUserName] = useState('');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  useEffect(() => {
    loadUsers();
  }, []);

  const loadUsers = async () => {
    setLoading(true);
    setError(null);
    try {
      const data = await api.getUsers();
      setUsers(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  const handleSelectUser = (user) => {
    setCurrentUser(user);
    if (onUserSelected) {
      onUserSelected(user);
    }
  };

  const handleCreateUser = async (e) => {
    e.preventDefault();
    if (!newUserName.trim()) return;

    setLoading(true);
    setError(null);
    try {
      const newUser = await api.createUser({ name: newUserName.trim() });
      setUsers([...users, newUser]);
      setNewUserName('');
      handleSelectUser(newUser);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="user-selection">
      <div className="user-selection-content">
        <h1>Welcome to Music Demo</h1>
        <p className="subtitle">Select or create a demo user to get started</p>

        {error && <div className="error">{error}</div>}

        <div className="user-sections">
          <div className="existing-users">
            <h2>Existing Users</h2>
            {loading && users.length === 0 ? (
              <div className="loading">
                <div className="spinner"></div>
                Loading users...
              </div>
            ) : users.length > 0 ? (
              <div className="user-list">
                {users.map(user => (
                  <button
                    key={user.id}
                    className="user-card"
                    onClick={() => handleSelectUser(user)}
                    disabled={loading}
                  >
                    <div className="user-avatar">
                      {user.name.charAt(0).toUpperCase()}
                    </div>
                    <div className="user-name">{user.name}</div>
                  </button>
                ))}
              </div>
            ) : (
              <p className="empty-message">No users yet. Create one below!</p>
            )}
          </div>

          <div className="divider">
            <span>OR</span>
          </div>

          <div className="create-user">
            <h2>Create New User</h2>
            <form onSubmit={handleCreateUser}>
              <input
                type="text"
                className="input"
                placeholder="Enter your name"
                value={newUserName}
                onChange={(e) => setNewUserName(e.target.value)}
                disabled={loading}
                maxLength={50}
              />
              <button
                type="submit"
                className="btn btn-primary"
                disabled={loading || !newUserName.trim()}
              >
                {loading ? 'Creating...' : 'Create & Start'}
              </button>
            </form>
          </div>
        </div>
      </div>
    </div>
  );
};

export default UserSelection;
