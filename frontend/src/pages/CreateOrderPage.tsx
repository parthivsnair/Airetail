/**
 * Create order page (Admin only).
 */
import React, { useEffect, useState } from 'react';
import { productsApi, customersApi, ordersApi } from '@/api/client';
import type { Product, Customer, CreateOrderItem } from '@/types';
import { useNavigate } from 'react-router-dom';

export const CreateOrderPage: React.FC = () => {
  const [products, setProducts] = useState<Product[]>([]);
  const [customers, setCustomers] = useState<Customer[]>([]);
  const [selectedCustomer, setSelectedCustomer] = useState<number>(0);
  const [orderItems, setOrderItems] = useState<CreateOrderItem[]>([]);
  const [shippingAddress, setShippingAddress] = useState('');
  const [loading, setLoading] = useState(true);
  const [submitting, setSubmitting] = useState(false);
  const navigate = useNavigate();

  useEffect(() => {
    loadData();
  }, []);

  const loadData = async () => {
    try {
      const [productsData, customersData] = await Promise.all([
        productsApi.getAll(),
        customersApi.getAll(),
      ]);
      setProducts(productsData);
      setCustomers(customersData);
      if (customersData.length > 0) {
        setSelectedCustomer(customersData[0].id);
        setShippingAddress(customersData[0].address || '');
      }
    } catch (error) {
      console.error('Failed to load data:', error);
    } finally {
      setLoading(false);
    }
  };

  const handleCustomerChange = (customerId: number) => {
    setSelectedCustomer(customerId);
    const customer = customers.find((c) => c.id === customerId);
    if (customer) {
      setShippingAddress(customer.address || '');
    }
  };

  const addItem = (productId: number) => {
    const existing = orderItems.find((item) => item.product_id === productId);
    if (existing) {
      setOrderItems(
        orderItems.map((item) =>
          item.product_id === productId
            ? { ...item, quantity: item.quantity + 1 }
            : item
        )
      );
    } else {
      setOrderItems([...orderItems, { product_id: productId, quantity: 1 }]);
    }
  };

  const updateQuantity = (productId: number, quantity: number) => {
    if (quantity <= 0) {
      setOrderItems(orderItems.filter((item) => item.product_id !== productId));
    } else {
      setOrderItems(
        orderItems.map((item) =>
          item.product_id === productId ? { ...item, quantity } : item
        )
      );
    }
  };

  const calculateTotal = () => {
    return orderItems.reduce((sum, item) => {
      const product = products.find((p) => p.id === item.product_id);
      return sum + (product ? Number(product.price) * item.quantity : 0);
    }, 0);
  };

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (orderItems.length === 0) {
      alert('Please add at least one item to the order');
      return;
    }

    setSubmitting(true);
    try {
      await ordersApi.create({
        customer_id: selectedCustomer,
        shipping_address: shippingAddress,
        items: orderItems,
      });
      alert('Order created successfully!');
      navigate('/orders');
    } catch (error) {
      console.error('Failed to create order:', error);
      alert('Failed to create order. Please try again.');
    } finally {
      setSubmitting(false);
    }
  };

  if (loading) return <div className="loading">Loading...</div>;

  return (
    <div className="container">
      <h1 style={{ color: '#333' }}>Create New Order</h1>

      <form onSubmit={handleSubmit}>
        <div className="grid grid-2">
          <div className="card">
            <h2 style={{ color: '#333' }}>Customer Information</h2>
            <div className="form-group">
              <label>Select Customer</label>
              <select
                value={selectedCustomer}
                onChange={(e) => handleCustomerChange(Number(e.target.value))}
                required
              >
                {customers.map((customer) => (
                  <option key={customer.id} value={customer.id}>
                    {customer.name} ({customer.email})
                  </option>
                ))}
              </select>
            </div>

            <div className="form-group">
              <label>Shipping Address</label>
              <textarea
                value={shippingAddress}
                onChange={(e) => setShippingAddress(e.target.value)}
                rows={3}
                placeholder="Enter shipping address"
              />
            </div>
          </div>

          <div className="card">
            <h2 style={{ color: '#333' }}>Order Summary</h2>
            {orderItems.length === 0 ? (
              <p style={{ color: '#666' }}>No items added yet</p>
            ) : (
              <div>
                {orderItems.map((item) => {
                  const product = products.find((p) => p.id === item.product_id);
                  if (!product) return null;
                  return (
                    <div
                      key={item.product_id}
                      style={{
                        display: 'flex',
                        justifyContent: 'space-between',
                        alignItems: 'center',
                        padding: '0.5rem 0',
                        borderBottom: '1px solid #eee',
                      }}
                    >
                      <div>
                        <strong>{product.name}</strong>
                        <div style={{ fontSize: '0.9rem', color: '#666' }}>
                          ${product.price} each
                        </div>
                      </div>
                      <div style={{ display: 'flex', gap: '0.5rem', alignItems: 'center' }}>
                        <input
                          type="number"
                          value={item.quantity}
                          onChange={(e) =>
                            updateQuantity(item.product_id, parseInt(e.target.value))
                          }
                          min="1"
                          style={{ width: '60px' }}
                        />
                        <button
                          type="button"
                          onClick={() => updateQuantity(item.product_id, 0)}
                          className="btn btn-danger"
                          style={{ padding: '0.3em 0.6em' }}
                        >
                          Remove
                        </button>
                      </div>
                    </div>
                  );
                })}
                <div style={{ marginTop: '1rem', textAlign: 'right' }}>
                  <h3 style={{ color: '#333' }}>Total: ${calculateTotal().toFixed(2)}</h3>
                </div>
              </div>
            )}
          </div>
        </div>

        <div className="card">
          <h2 style={{ color: '#333' }}>Add Products</h2>
          <div className="grid grid-4">
            {products.map((product) => (
              <div
                key={product.id}
                style={{
                  padding: '1rem',
                  border: '1px solid #ddd',
                  borderRadius: '4px',
                  textAlign: 'center',
                }}
              >
                <h4 style={{ color: '#333', fontSize: '0.9rem' }}>{product.name}</h4>
                <p style={{ color: '#666', fontSize: '0.8rem' }}>{product.category}</p>
                <p style={{ fontWeight: 700, color: '#333' }}>${product.price}</p>
                <button
                  type="button"
                  onClick={() => addItem(product.id)}
                  className="btn btn-success"
                  style={{ padding: '0.4em 0.8em', fontSize: '0.9em', width: '100%' }}
                >
                  Add to Order
                </button>
              </div>
            ))}
          </div>
        </div>

        <div style={{ display: 'flex', gap: '1rem', justifyContent: 'flex-end', marginTop: '2rem' }}>
          <button
            type="button"
            onClick={() => navigate('/orders')}
            className="btn btn-secondary"
          >
            Cancel
          </button>
          <button
            type="submit"
            className="btn btn-primary"
            disabled={submitting || orderItems.length === 0}
          >
            {submitting ? 'Creating Order...' : 'Create Order'}
          </button>
        </div>
      </form>
    </div>
  );
};
