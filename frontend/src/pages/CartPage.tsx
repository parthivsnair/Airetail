/**
 * Shopping Cart page for customers.
 */
import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useCart } from '@/context/CartContext';
import { useAuth } from '@/context/AuthContext';
import { ordersApi, customersApi } from '@/api/client';

export const CartPage: React.FC = () => {
  const { cartItems, removeFromCart, updateQuantity, clearCart, getCartTotal } = useCart();
  const { user } = useAuth();
  const navigate = useNavigate();
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleCheckout = async () => {
    if (cartItems.length === 0) {
      setError('Your cart is empty');
      return;
    }

    setLoading(true);
    setError('');

    try {
      // Get or create customer
      let customers = await customersApi.getAll();
      let customer = customers.find((c) => c.email === user?.email);

      if (!customer) {
        try {
          // Create customer if doesn't exist
          customer = await customersApi.create({
            name: user?.name || 'Customer',
            email: user?.email || 'customer@example.com',
            phone: '1234567890',
            address: '123 Main St',
          });
        } catch (createError: any) {
          // If customer already exists, just refetch and use existing customer
          if (createError.response?.status === 400) {
            customers = await customersApi.getAll();
            customer = customers.find((c) => c.email === user?.email);
          }
          // If still not found or other error, throw
          if (!customer) {
            throw new Error('Unable to find or create customer');
          }
        }
      }

      // Ensure we have a valid customer
      if (!customer) {
        throw new Error('Customer not found');
      }

      // Create order
      const orderData = {
        customer_id: customer.id,
        order_date: new Date().toISOString(),
        status: 'pending',
        items: cartItems.map((item) => ({
          product_id: item.id,
          quantity: item.quantity,
          unit_price: Number(item.price),
        })),
      };

      await ordersApi.create(orderData);
      
      clearCart();
      alert('Order placed successfully!');
      navigate('/orders');
    } catch (err: any) {
      console.error('Checkout failed:', err);
      setError(err.response?.data?.detail || 'Failed to place order. Please try again.');
    } finally {
      setLoading(false);
    }
  };

  if (cartItems.length === 0) {
    return (
      <div className="container">
        <h1 style={{ color: '#333' }}>Shopping Cart</h1>
        <div className="card" style={{ textAlign: 'center', padding: '3rem' }}>
          <h2 style={{ color: '#666' }}>Your Cart is Empty</h2>
          <p style={{ color: '#999', marginTop: '1rem' }}>
            Add some products to your cart to get started!
          </p>
          <button
            onClick={() => navigate('/products')}
            className="btn btn-primary"
            style={{ marginTop: '2rem' }}
          >
            Browse Products
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="container">
      <h1 style={{ color: '#333' }}>Shopping Cart</h1>

      {error && (
        <div style={{ background: '#ffebee', color: '#c62828', padding: '1rem', borderRadius: '8px', marginBottom: '1rem' }}>
          {error}
        </div>
      )}

      <div className="grid grid-2" style={{ gap: '2rem', alignItems: 'start' }}>
        <div className="card">
          <h2 style={{ color: '#333', marginBottom: '1rem' }}>Cart Items</h2>
          {cartItems.map((item) => (
            <div
              key={item.id}
              style={{
                display: 'flex',
                gap: '1rem',
                padding: '1rem',
                borderBottom: '1px solid #eee',
                alignItems: 'center',
              }}
            >
              <div style={{ flex: 1 }}>
                <h3 style={{ margin: 0, color: '#333' }}>{item.name}</h3>
                <p style={{ color: '#666', margin: '0.5rem 0 0 0' }}>
                  ${Number(item.price).toFixed(2)} each
                </p>
              </div>

              <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
                <button
                  onClick={() => updateQuantity(item.id, item.quantity - 1)}
                  className="btn"
                  style={{ padding: '0.3rem 0.8rem' }}
                  disabled={loading}
                >
                  -
                </button>
                <span style={{ minWidth: '2rem', textAlign: 'center', fontWeight: 600 }}>
                  {item.quantity}
                </span>
                <button
                  onClick={() => updateQuantity(item.id, item.quantity + 1)}
                  className="btn"
                  style={{ padding: '0.3rem 0.8rem' }}
                  disabled={loading}
                >
                  +
                </button>
              </div>

              <div style={{ fontWeight: 700, minWidth: '5rem', textAlign: 'right' }}>
                ${(Number(item.price) * item.quantity).toFixed(2)}
              </div>

              <button
                onClick={() => removeFromCart(item.id)}
                className="btn"
                style={{ background: '#ff4444', color: 'white', padding: '0.5rem 1rem' }}
                disabled={loading}
              >
                Remove
              </button>
            </div>
          ))}
        </div>

        <div className="card">
          <h2 style={{ color: '#333', marginBottom: '1rem' }}>Order Summary</h2>
          
          <div style={{ marginBottom: '1rem' }}>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
              <span>Subtotal:</span>
              <span>${getCartTotal().toFixed(2)}</span>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
              <span>Tax (10%):</span>
              <span>${(getCartTotal() * 0.1).toFixed(2)}</span>
            </div>
            <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
              <span>Shipping:</span>
              <span>Free</span>
            </div>
            <hr style={{ margin: '1rem 0', border: 'none', borderTop: '2px solid #eee' }} />
            <div style={{ display: 'flex', justifyContent: 'space-between', fontSize: '1.3rem', fontWeight: 700 }}>
              <span>Total:</span>
              <span>${(getCartTotal() * 1.1).toFixed(2)}</span>
            </div>
          </div>

          <button
            onClick={handleCheckout}
            className="btn btn-primary"
            style={{ width: '100%', padding: '1rem', fontSize: '1.1rem' }}
            disabled={loading}
          >
            {loading ? 'Processing...' : 'Place Order'}
          </button>

          <button
            onClick={() => navigate('/products')}
            className="btn"
            style={{ width: '100%', marginTop: '1rem' }}
            disabled={loading}
          >
            Continue Shopping
          </button>
        </div>
      </div>
    </div>
  );
};
