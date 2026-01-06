/**
 * Customers list page (Admin only).
 */
import React, { useEffect, useState } from 'react';
import { customersApi } from '@/api/client';
import type { Customer } from '@/types';

export const CustomersPage: React.FC = () => {
  const [customers, setCustomers] = useState<Customer[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');

  useEffect(() => {
    loadCustomers();
  }, []);

  const loadCustomers = async () => {
    try {
      const data = await customersApi.getAll();
      setCustomers(data);
    } catch (error) {
      console.error('Failed to load customers:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async () => {
    if (searchQuery.trim()) {
      try {
        const data = await customersApi.search(searchQuery);
        setCustomers(data);
      } catch (error) {
        console.error('Search failed:', error);
      }
    } else {
      loadCustomers();
    }
  };

  if (loading) return <div className="loading">Loading customers...</div>;

  return (
    <div className="container">
      <h1 style={{ color: '#333' }}>Customer Management</h1>

      <div className="card">
        <div style={{ display: 'flex', gap: '1rem', marginBottom: '1rem' }}>
          <input
            type="text"
            placeholder="Search customers by name or email..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
            style={{ flex: 1 }}
          />
          <button onClick={handleSearch} className="btn btn-primary">
            Search
          </button>
          <button onClick={loadCustomers} className="btn btn-secondary">
            Show All
          </button>
        </div>

        <div style={{ overflowX: 'auto' }}>
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Name</th>
                <th>Email</th>
                <th>Phone</th>
                <th>City</th>
                <th>Country</th>
                <th>Member Since</th>
              </tr>
            </thead>
            <tbody>
              {customers.map((customer) => (
                <tr key={customer.id}>
                  <td>{customer.id}</td>
                  <td>{customer.name}</td>
                  <td>{customer.email}</td>
                  <td>{customer.phone || 'N/A'}</td>
                  <td>{customer.city || 'N/A'}</td>
                  <td>{customer.country || 'N/A'}</td>
                  <td>{new Date(customer.created_at).toLocaleDateString()}</td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      <div className="stats-grid" style={{ marginTop: '2rem' }}>
        <div className="stat-card">
          <h3>Total Customers</h3>
          <div className="value">{customers.length}</div>
        </div>
      </div>
    </div>
  );
};
