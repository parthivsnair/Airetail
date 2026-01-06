/**
 * Login page with role selection.
 */
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { authApi } from '@/api/client';
import { useAuth } from '@/context/AuthContext';

export const LoginPage: React.FC = () => {
  const [role, setRole] = useState<'admin' | 'customer'>('customer');
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');
  const { login } = useAuth();
  const navigate = useNavigate();

  const handleLogin = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await authApi.login({ role });
      login({
        id: response.id,
        name: response.name,
        role: response.role as 'admin' | 'customer',
        email: response.email,
      });
      navigate('/');
    } catch (err) {
      setError('Login failed. Please try again.');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="container" style={{ maxWidth: '500px', marginTop: '5rem' }}>
      <div className="card">
        <h1 style={{ textAlign: 'center', color: '#333' }}>AI Retail Platform</h1>
        <p style={{ textAlign: 'center', color: '#666', marginBottom: '2rem' }}>
          Select your role to continue
        </p>
        <form onSubmit={handleLogin}>
          <div className="form-group">
            <label>Role</label>
            <select value={role} onChange={(e) => setRole(e.target.value as 'admin' | 'customer')}>
              <option value="customer">Customer</option>
              <option value="admin">Admin</option>
            </select>
          </div>

          {error && <div className="error">{error}</div>}

          <button
            type="submit"
            className="btn btn-primary"
            disabled={loading}
            style={{ width: '100%', marginTop: '1rem' }}
          >
            {loading ? 'Logging in...' : 'Login'}
          </button>
        </form>

        <div style={{ marginTop: '2rem', padding: '1rem', backgroundColor: '#f5f5f5', borderRadius: '4px' }}>
          <p style={{ fontSize: '0.9rem', color: '#666', margin: 0 }}>
            <strong>Demo Mode:</strong> This is a simplified login for demonstration purposes.
            In production, this would require proper authentication with credentials.
          </p>
        </div>
      </div>
    </div>
  );
};
