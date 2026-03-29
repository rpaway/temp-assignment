import { useState } from 'react';
import axios from 'axios';

export const AuthForm = ({ onLoginSuccess }: { onLoginSuccess: (token: string) => void }) => {
  const [isLogin, setIsLogin] = useState(true);
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    const endpoint = isLogin ? '/api/auth/signin' : '/api/auth/signup';
    try {
      const res = await axios.post(`http://localhost:8080${endpoint}`, { email, password });
      if (isLogin) onLoginSuccess(res.data.access_token);
      else { alert("Created! Now Login."); setIsLogin(true); }
    } catch (err: any) { alert(err.response?.data?.detail || "Error"); }
  };

  return (
    <div className="box">
      <h2>{isLogin ? "Login" : "Sign Up"}</h2>
      <form onSubmit={handleSubmit}>
        <input type="email" placeholder="Email Address" onChange={e => setEmail(e.target.value)} required />
        <input type="password" placeholder="Password" onChange={e => setPassword(e.target.value)} required />
        <button type="submit">{isLogin ? "Enter" : "Register"}</button>
      </form>
      <p onClick={() => setIsLogin(!isLogin)} style={{cursor:'pointer', marginTop:'10px'}}>
        {isLogin ? "Need account? Register" : "Have account? Login"}
      </p>
    </div>
  );
};
