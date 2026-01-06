/**
 * API client for the AI Retail Platform backend.
 */
import axios from 'axios';
import type {
  Product,
  ProductWithInventory,
  Inventory,
  Customer,
  Order,
  CreateOrder,
  SalesSummary,
  LoginRequest,
  LoginResponse,
} from '@/types';

const API_BASE_URL = 'http://localhost:8000/api/v1';

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
  timeout: 10000,
});

// Request interceptor for debugging
apiClient.interceptors.request.use(
  (config) => {
    console.log('API Request:', config.method?.toUpperCase(), config.url, config.data);
    return config;
  },
  (error) => {
    console.error('Request Error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor for debugging
apiClient.interceptors.response.use(
  (response) => {
    console.log('API Response:', response.status, response.config.url);
    return response;
  },
  (error) => {
    console.error('Response Error:', {
      url: error.config?.url,
      status: error.response?.status,
      data: error.response?.data,
    });
    return Promise.reject(error);
  }
);

// Auth API
export const authApi = {
  login: async (data: LoginRequest): Promise<LoginResponse> => {
    const response = await apiClient.post('/auth/login', data);
    return response.data;
  },
};

// Products API
export const productsApi = {
  getAll: async (): Promise<Product[]> => {
    const response = await apiClient.get('/products/');
    return response.data;
  },

  getAllWithInventory: async (): Promise<ProductWithInventory[]> => {
    const response = await apiClient.get('/products/with-inventory');
    return response.data;
  },

  getById: async (id: number): Promise<Product> => {
    const response = await apiClient.get(`/products/${id}`);
    return response.data;
  },

  getByCategory: async (category: string): Promise<Product[]> => {
    const response = await apiClient.get(`/products/category/${category}`);
    return response.data;
  },

  search: async (query: string): Promise<Product[]> => {
    const response = await apiClient.get(`/products/search?q=${query}`);
    return response.data;
  },

  create: async (data: Partial<Product>): Promise<Product> => {
    const response = await apiClient.post('/products/', data);
    return response.data;
  },

  update: async (id: number, data: Partial<Product>): Promise<Product> => {
    const response = await apiClient.put(`/products/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/products/${id}`);
  },
};

// Inventory API
export const inventoryApi = {
  getAll: async (): Promise<Inventory[]> => {
    const response = await apiClient.get('/inventory/');
    return response.data;
  },

  getByProductId: async (productId: number): Promise<Inventory> => {
    const response = await apiClient.get(`/inventory/product/${productId}`);
    return response.data;
  },

  getLowStock: async (): Promise<Inventory[]> => {
    const response = await apiClient.get('/inventory/low-stock');
    return response.data;
  },

  update: async (id: number, data: Partial<Inventory>): Promise<Inventory> => {
    const response = await apiClient.put(`/inventory/${id}`, data);
    return response.data;
  },

  adjust: async (productId: number, quantityChange: number): Promise<Inventory> => {
    const response = await apiClient.patch(`/inventory/adjust/${productId}?quantity_change=${quantityChange}`);
    return response.data;
  },
};

// Customers API
export const customersApi = {
  getAll: async (): Promise<Customer[]> => {
    const response = await apiClient.get('/customers/');
    return response.data;
  },

  getById: async (id: number): Promise<Customer> => {
    const response = await apiClient.get(`/customers/${id}`);
    return response.data;
  },

  search: async (query: string): Promise<Customer[]> => {
    const response = await apiClient.get(`/customers/search?q=${query}`);
    return response.data;
  },

  create: async (data: Partial<Customer>): Promise<Customer> => {
    const response = await apiClient.post('/customers/', data);
    return response.data;
  },

  update: async (id: number, data: Partial<Customer>): Promise<Customer> => {
    const response = await apiClient.put(`/customers/${id}`, data);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/customers/${id}`);
  },
};

// Orders API
export const ordersApi = {
  getAll: async (): Promise<Order[]> => {
    const response = await apiClient.get('/orders/');
    return response.data;
  },

  getById: async (id: number): Promise<Order> => {
    const response = await apiClient.get(`/orders/${id}`);
    return response.data;
  },

  getByCustomer: async (customerId: number): Promise<Order[]> => {
    const response = await apiClient.get(`/orders/customer/${customerId}`);
    return response.data;
  },

  getSalesSummary: async (): Promise<SalesSummary> => {
    const response = await apiClient.get('/orders/sales-summary');
    return response.data;
  },

  create: async (data: CreateOrder): Promise<Order> => {
    const response = await apiClient.post('/orders/', data);
    return response.data;
  },

  updateStatus: async (id: number, status: string): Promise<Order> => {
    const response = await apiClient.patch(`/orders/${id}/status?status=${status}`);
    return response.data;
  },

  delete: async (id: number): Promise<void> => {
    await apiClient.delete(`/orders/${id}`);
  },
};
