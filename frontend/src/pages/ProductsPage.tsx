/**
 * Products catalog page.
 */
import React, { useEffect, useState } from 'react';
import { productsApi } from '@/api/client';
import type { Product } from '@/types';
import { useCart } from '@/context/CartContext';
import { useAuth } from '@/context/AuthContext';

export const ProductsPage: React.FC = () => {
  const [products, setProducts] = useState<Product[]>([]);
  const [loading, setLoading] = useState(true);
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState('all');
  const { addToCart } = useCart();
  const { user } = useAuth();

  useEffect(() => {
    loadProducts();
  }, []);

  const loadProducts = async () => {
    try {
      const data = await productsApi.getAll();
      setProducts(data || []);
    } catch (error) {
      console.error('Failed to load products:', error);
      setProducts([]);
    } finally {
      setLoading(false);
    }
  };

  const handleSearch = async () => {
    if (searchQuery.trim()) {
      try {
        const data = await productsApi.search(searchQuery);
        setProducts(data);
      } catch (error) {
        console.error('Search failed:', error);
      }
    } else {
      loadProducts();
    }
  };

  const categories = ['all', ...Array.from(new Set(products.map((p) => p.category)))];

  const filteredProducts = selectedCategory === 'all'
    ? products
    : products.filter((p) => p.category === selectedCategory);

  if (loading) return <div className="loading">Loading products...</div>;

  return (
    <div className="container">
      <h1 style={{ color: '#333' }}>Product Catalog</h1>

      <div className="card">
        <div style={{ display: 'flex', gap: '1rem', marginBottom: '1rem' }}>
          <input
            type="text"
            placeholder="Search products..."
            value={searchQuery}
            onChange={(e) => setSearchQuery(e.target.value)}
            onKeyPress={(e) => e.key === 'Enter' && handleSearch()}
            style={{ flex: 1 }}
          />
          <button onClick={handleSearch} className="btn btn-primary">
            Search
          </button>
          <button onClick={loadProducts} className="btn btn-secondary">
            Show All
          </button>
        </div>

        <div style={{ marginBottom: '1rem' }}>
          <label style={{ marginRight: '1rem', color: '#333', fontWeight: 500 }}>Category:</label>
          {categories.map((cat) => (
            <button
              key={cat}
              onClick={() => setSelectedCategory(cat)}
              className={selectedCategory === cat ? 'btn btn-primary' : 'btn btn-secondary'}
              style={{ marginRight: '0.5rem', marginBottom: '0.5rem' }}
            >
              {cat}
            </button>
          ))}
        </div>
      </div>

      <div className="grid grid-3">
        {filteredProducts.map((product) => (
          <div key={product.id} className="card">
            {product.image_url && (
              <img 
                src={product.image_url} 
                alt={product.name}
                style={{ 
                  width: '100%', 
                  height: '200px', 
                  objectFit: 'cover', 
                  borderRadius: '8px',
                  marginBottom: '1rem'
                }}
                onError={(e) => {
                  (e.target as HTMLImageElement).style.display = 'none';
                }}
              />
            )}
            <h3 style={{ color: '#333', marginBottom: '0.5rem' }}>{product.name}</h3>
            <p style={{ color: '#666', fontSize: '0.9rem', marginBottom: '0.5rem' }}>
              <strong>Category:</strong> {product.category}
            </p>
            <p style={{ color: '#666', fontSize: '0.9rem', marginBottom: '0.5rem' }}>
              <strong>SKU:</strong> {product.sku}
            </p>
            <p style={{ color: '#333', fontSize: '1.5rem', fontWeight: 700, marginTop: '1rem' }}>
              ${product.price}
            </p>
            {product.description && (
              <p style={{ color: '#666', fontSize: '0.85rem', marginTop: '0.5rem' }}>
                {product.description}
              </p>
            )}
            <button
              onClick={() => {
                addToCart(product);
                alert(`${product.name} added to cart!`);
              }}
              className="btn btn-primary"
              style={{ width: '100%', marginTop: '1rem' }}
            >
              Add to Cart
            </button>
          </div>
        ))}
      </div>

      {filteredProducts.length === 0 && (
        <div className="card" style={{ textAlign: 'center', padding: '2rem' }}>
          <p style={{ color: '#666' }}>No products found</p>
        </div>
      )}
    </div>
  );
};
