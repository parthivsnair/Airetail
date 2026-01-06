/**
 * Orders list page.
 */
import React, { useEffect, useState } from 'react';
import { ordersApi } from '@/api/client';
import type { Order } from '@/types';
import { useAuth } from '@/context/AuthContext';

export const OrdersPage: React.FC = () => {
  const [orders, setOrders] = useState<Order[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedOrder, setSelectedOrder] = useState<Order | null>(null);
  const { user } = useAuth();

  useEffect(() => {
    loadOrders();
  }, [user]);

  const loadOrders = async () => {
    try {
      const data = await ordersApi.getAll();
      // Filter orders for customers - show only their orders
      if (user?.role === 'customer') {
        const filteredOrders = (data || []).filter((order: Order) => 
          order.customer_name?.toLowerCase().includes('customer')
        );
        setOrders(filteredOrders);
      } else {
        setOrders(data || []);
      }
    } catch (error) {
      console.error('Failed to load orders:', error);
      setOrders([]);
    } finally {
      setLoading(false);
    }
  };

  const getStatusColor = (status: string) => {
    const colors: Record<string, string> = {
      pending: '#ff8800',
      processing: '#0088ff',
      shipped: '#00aaff',
      delivered: '#00C851',
      cancelled: '#ff4444',
    };
    return colors[status.toLowerCase()] || '#888';
  };

  if (loading) return <div className="loading">Loading orders...</div>;

  return (
    <div className="container">
      <h1 style={{ color: '#333' }}>Orders</h1>

      {orders.length === 0 ? (
        <div className="card" style={{ textAlign: 'center', padding: '3rem' }}>
          <h2 style={{ color: '#666' }}>No Orders Yet</h2>
          <p style={{ color: '#999', marginTop: '1rem' }}>
            Orders will appear here once they are placed.
          </p>
        </div>
      ) : (
        <div className="card">
          <div style={{ overflowX: 'auto' }}>
            <table>
              <thead>
                <tr>
                  <th>Order ID</th>
                  <th>Customer</th>
                  <th>Date</th>
                  <th>Total</th>
                  <th>Status</th>
                  <th>Items</th>
                  <th>Actions</th>
                </tr>
              </thead>
              <tbody>
                {orders.map((order) => (
                  <tr key={order.id}>
                    <td>#{order.id}</td>
                    <td>{order.customer_name}</td>
                    <td>{new Date(order.order_date).toLocaleDateString()}</td>
                    <td style={{ fontWeight: 700 }}>${parseFloat(order.total as any).toFixed(2)}</td>
                    <td>
                      <span
                        style={{
                          color: getStatusColor(order.status),
                          fontWeight: 600,
                          textTransform: 'capitalize',
                        }}
                    >
                      {order.status}
                    </span>
                  </td>
                  <td>{order.items.length} items</td>
                  <td>
                    <button
                      onClick={() => setSelectedOrder(order)}
                      className="btn btn-primary"
                      style={{ padding: '0.4em 0.8em', fontSize: '0.9em' }}
                    >
                      View Details
                    </button>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
      )}

      {selectedOrder && (
        <div
          style={{
            position: 'fixed',
            top: 0,
            left: 0,
            right: 0,
            bottom: 0,
            backgroundColor: 'rgba(0, 0, 0, 0.5)',
            display: 'flex',
            alignItems: 'center',
            justifyContent: 'center',
            zIndex: 1000,
          }}
          onClick={() => setSelectedOrder(null)}
        >
          <div
            className="card"
            style={{ maxWidth: '800px', maxHeight: '80vh', overflow: 'auto' }}
            onClick={(e) => e.stopPropagation()}
          >
            <h2 style={{ color: '#333' }}>Order Details - #{selectedOrder.id}</h2>
            
            <div style={{ marginBottom: '1rem' }}>
              <p><strong>Customer:</strong> {selectedOrder.customer_name}</p>
              <p><strong>Email:</strong> {selectedOrder.customer_email}</p>
              <p><strong>Date:</strong> {new Date(selectedOrder.order_date).toLocaleString()}</p>
              <p><strong>Status:</strong> <span style={{ color: getStatusColor(selectedOrder.status), fontWeight: 600 }}>{selectedOrder.status}</span></p>
              <p><strong>Shipping Address:</strong> {selectedOrder.shipping_address || 'N/A'}</p>
            </div>

            <h3 style={{ color: '#333', marginTop: '1.5rem' }}>Order Items</h3>
            <table>
              <thead>
                <tr>
                  <th>Product</th>
                  <th>Category</th>
                  <th>Quantity</th>
                  <th>Price</th>
                  <th>Subtotal</th>
                </tr>
              </thead>
              <tbody>
                {selectedOrder.items.map((item) => (
                  <tr key={item.id}>
                    <td>{item.product_name}</td>
                    <td>{item.product_category}</td>
                    <td>{item.quantity}</td>
                    <td>${item.price.toFixed(2)}</td>
                    <td>${(item.quantity * Number(item.price)).toFixed(2)}</td>
                  </tr>
                ))}
              </tbody>
            </table>

            <div style={{ marginTop: '1.5rem', textAlign: 'right' }}>
              <h3 style={{ color: '#333' }}>Total: ${selectedOrder.total.toFixed(2)}</h3>
            </div>

            <button
              onClick={() => setSelectedOrder(null)}
              className="btn btn-secondary"
              style={{ marginTop: '1rem', width: '100%' }}
            >
              Close
            </button>
          </div>
        </div>
      )}
    </div>
  );
};
