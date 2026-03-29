import { useState, useEffect } from 'react';
import axios from 'axios';
import { AuthForm } from './AuthForm';
import './App.css';

function App() {
  const [token, setToken] = useState<string | null>(localStorage.getItem('token'));
  const [userEmail, setUserEmail] = useState<string | null>(null);

  useEffect(() => {
    if (token) {
      axios.get('http://localhost:8080/api/me', {
        headers: { Authorization: `Bearer ${token}` }
      })
      .then(res => setUserEmail(res.data.email))
      .catch(() => {
        localStorage.removeItem('token');
        setToken(null);
      });
    }
  }, [token]);

  return (
    <div className="container">
      {!token ? (
        <AuthForm onLoginSuccess={(t) => { localStorage.setItem('token', t); setToken(t); }} />
      ) : (
        <div className="box">
          <h2>Profile</h2>
          <p>Welcome, <strong>{userEmail || "..."}</strong></p>
          <button onClick={() => { localStorage.removeItem('token'); setToken(null); }}>Logout</button>
        </div>
      )}
    </div>
  );
}

export default App;
