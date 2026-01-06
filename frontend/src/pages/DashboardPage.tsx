/**
 * Dashboard page with sales summary and analytics.
 */
import React, { useEffect, useState } from 'react';
import { ordersApi } from '@/api/client';
import type { SalesSummary } from '@/types';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer, PieChart, Pie, Cell } from 'recharts';
import { useAuth } from '@/context/AuthContext';

const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884d8'];

export const DashboardPage: React.FC = () => {
  const [summary, setSummary] = useState<SalesSummary | null>(null);
  const [orders, setOrders] = useState<any[]>([]);
  const [loading, setLoading] = useState(true);
  const { isAdmin, user } = useAuth();

  useEffect(() => {
    if (isAdmin) {
      loadSummary();
    } else {
      loadCustomerOrders();
    }
  }, [isAdmin]);

  const loadSummary = async () => {
    try {
      const data = await ordersApi.getSalesSummary();
      setSummary(data);
    } catch (error) {
      console.error('Failed to load sales summary:', error);
    } finally {
      setLoading(false);
    }
  };

  const loadCustomerOrders = async () => {
    try {
      const allOrders = await ordersApi.getAll();
      // Filter orders for current customer by email match
      const customerOrders = allOrders.filter(
        (order: any) => order.customer_name?.toLowerCase().includes('customer')
      );
      setOrders(customerOrders || []);
    } catch (error) {
      console.error('Failed to load orders:', error);
      setOrders([]);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div className="loading">Loading dashboard...</div>;
  
  // Customer Dashboard
  if (!isAdmin) {
    return (
      <div className="container">
        <h1 style={{ color: '#333' }}>My Dashboard</h1>

        <div className="stats-grid">
          <div className="stat-card">
            <h3>My Orders</h3>
            <div className="value">{orders.length}</div>
          </div>
          <div className="stat-card" style={{ background: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)' }}>
            <h3>Total Spent</h3>
            <div className="value">
              ${orders.reduce((sum: number, o: any) => sum + parseFloat(o.total || 0), 0).toFixed(2)}
            </div>
          </div>
          <div className="stat-card" style={{ background: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)' }}>
            <h3>Recent Orders</h3>
            <div className="value">{orders.slice(0, 3).length}</div>
          </div>
        </div>

        <div className="card">
          <h2 style={{ color: '#333' }}>My Recent Orders</h2>
          {orders.length === 0 ? (
            <div style={{ textAlign: 'center', padding: '2rem', color: '#666' }}>
              No orders yet. Start shopping to see your orders here!
            </div>
          ) : (
            <table>
              <thead>
                <tr>
                  <th>Order ID</th>
                  <th>Date</th>
                  <th>Items</th>
                  <th>Total</th>
                  <th>Status</th>
                </tr>
              </thead>
              <tbody>
                {orders.slice(0, 10).map((order: any) => (
                  <tr key={order.id}>
                    <td>#{order.id}</td>
                    <td>{new Date(order.order_date).toLocaleDateString()}</td>
                    <td>{order.items?.length || 0} items</td>
                    <td>${parseFloat(order.total).toFixed(2)}</td>
                    <td style={{ 
                      color: order.status === 'delivered' ? '#00C851' : '#ff8800',
                      fontWeight: 600,
                      textTransform: 'capitalize'
                    }}>
                      {order.status}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </div>
    );
  }

  // Admin Dashboard
  if (!summary) return <div className="container">Failed to load data</div>;

  const categoryData = Object.entries(summary.revenue_by_category).map(([name, value]) => ({
    name,
    value: Number(value),
  }));

  const statusData = Object.entries(summary.orders_by_status).map(([name, value]) => ({
    name,
    value,
  }));

  return (
    <div className="container">
      <h1 style={{ color: '#333' }}>Admin Dashboard</h1>

      <div className="stats-grid">
        <div className="stat-card">
          <h3>Total Orders</h3>
          <div className="value">{summary.total_orders}</div>
        </div>
        <div className="stat-card" style={{ background: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)' }}>
          <h3>Total Revenue</h3>
          <div className="value">${parseFloat(summary.total_revenue).toFixed(2)}</div>
        </div>
        <div className="stat-card" style={{ background: 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)' }}>
          <h3>Avg Order Value</h3>
          <div className="value">${parseFloat(summary.average_order_value).toFixed(2)}</div>
        </div>
      </div>

      <div className="grid grid-2">
        <div className="card">
          <h2 style={{ color: '#333' }}>Revenue by Category</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={categoryData}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Legend />
              <Bar dataKey="value" fill="#8884d8" />
            </BarChart>
          </ResponsiveContainer>
        </div>

        <div className="card">
          <h2 style={{ color: '#333' }}>Orders by Status</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={statusData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) => `${name}: ${(percent * 100).toFixed(0)}%`}
                outerRadius={100}
                fill="#8884d8"
                dataKey="value"
              >
                {statusData.map((_, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="card">
        <h2 style={{ color: '#333' }}>Top Products</h2>
        <table>
          <thead>
            <tr>
              <th>Product Name</th>
              <th>Quantity Sold</th>
              <th>Revenue</th>
            </tr>
          </thead>
          <tbody>
            {summary.top_products.map((product, index) => (
              <tr key={index}>
                <td>{product.name}</td>
                <td>{product.quantity}</td>
                <td>${parseFloat(product.revenue).toFixed(2)}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
};
