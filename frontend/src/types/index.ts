/**
 * TypeScript type definitions for the AI Retail Platform.
 */

export interface User {
  id: number;
  name: string;
  role: 'admin' | 'customer';
  email?: string;
}

export interface Product {
  id: number;
  name: string;
  category: string;
  price: number;
  description?: string;
  sku: string;
  image_url?: string;
}

export interface ProductWithInventory extends Product {
  quantity: number;
  warehouse_location?: string;
}

export interface Inventory {
  id: number;
  product_id: number;
  quantity: number;
  warehouse_location?: string;
  reorder_level: number;
}

export interface Customer {
  id: number;
  name: string;
  email: string;
  phone?: string;
  address?: string;
  city?: string;
  country?: string;
  created_at: string;
}

export interface OrderItem {
  id: number;
  order_id: number;
  product_id: number;
  quantity: number;
  price: number;
  product_name?: string;
  product_category?: string;
}

export interface Order {
  id: number;
  customer_id: number;
  order_date: string;
  total: number;
  status: string;
  shipping_address?: string;
  customer_name?: string;
  customer_email?: string;
  items: OrderItem[];
}

export interface CreateOrderItem {
  product_id: number;
  quantity: number;
}

export interface CreateOrder {
  customer_id: number;
  shipping_address?: string;
  items: CreateOrderItem[];
}

export interface SalesSummary {
  total_orders: number;
  total_revenue: number;
  average_order_value: number;
  top_products: Array<{
    name: string;
    quantity: number;
    revenue: number;
  }>;
  orders_by_status: Record<string, number>;
  revenue_by_category: Record<string, number>;
}

export interface LoginRequest {
  role: 'admin' | 'customer';
  user_id?: number;
}

export interface LoginResponse {
  id: number;
  name: string;
  role: string;
  email?: string;
  message: string;
}
