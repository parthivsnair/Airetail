/**
 * Inventory management page (Admin only).
 */
import React, { useEffect, useState } from 'react';
import { productsApi } from '@/api/client';
import type { ProductWithInventory } from '@/types';

export const InventoryPage: React.FC = () => {
  const [products, setProducts] = useState<ProductWithInventory[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    loadInventory();
  }, []);

  const loadInventory = async () => {
    try {
      const data = await productsApi.getAllWithInventory();
      setProducts(data);
    } catch (error) {
      console.error('Failed to load inventory:', error);
    } finally {
      setLoading(false);
    }
  };

  const getStockStatus = (quantity: number) => {
    if (quantity === 0) return { text: 'Out of Stock', color: '#ff4444' };
    if (quantity < 50) return { text: 'Low Stock', color: '#ff8800' };
    return { text: 'In Stock', color: '#00C851' };
  };

  if (loading) return <div className="loading">Loading inventory...</div>;

  return (
    <div className="container">
      <h1 style={{ color: '#333' }}>Inventory Management</h1>

      <div className="card">
        <div style={{ overflowX: 'auto' }}>
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Product Name</th>
                <th>Category</th>
                <th>SKU</th>
                <th>Price</th>
                <th>Quantity</th>
                <th>Location</th>
                <th>Status</th>
              </tr>
            </thead>
            <tbody>
              {products.map((product) => {
                const status = getStockStatus(product.quantity);
                return (
                  <tr key={product.id}>
                    <td>{product.id}</td>
                    <td>{product.name}</td>
                    <td>{product.category}</td>
                    <td>{product.sku}</td>
                    <td>${product.price}</td>
                    <td style={{ fontWeight: 700 }}>{product.quantity}</td>
                    <td>{product.warehouse_location || 'N/A'}</td>
                    <td>
                      <span style={{ color: status.color, fontWeight: 600 }}>
                        {status.text}
                      </span>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      </div>

      <div className="stats-grid" style={{ marginTop: '2rem' }}>
        <div className="stat-card">
          <h3>Total Products</h3>
          <div className="value">{products.length}</div>
        </div>
        <div className="stat-card" style={{ background: 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)' }}>
          <h3>Low Stock Items</h3>
          <div className="value">
            {products.filter((p) => p.quantity < 50 && p.quantity > 0).length}
          </div>
        </div>
        <div className="stat-card" style={{ background: 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)' }}>
          <h3>Out of Stock</h3>
          <div className="value">{products.filter((p) => p.quantity === 0).length}</div>
        </div>
      </div>
    </div>
  );
};
