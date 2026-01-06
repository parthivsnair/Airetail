# 🛍️ AI-Powered Retail Platform

<div align="center">

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)
![TypeScript](https://img.shields.io/badge/TypeScript-007ACC?style=for-the-badge&logo=typescript&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-646CFF?style=for-the-badge&logo=vite&logoColor=white)

</div>

## 📋 Overview

A **production-grade, enterprise-ready retail e-commerce platform** with comprehensive admin and customer portals. Built with clean architecture principles, this platform features real-time analytics, inventory management, order processing, and a complete shopping cart experience. Designed to scale and integrate seamlessly with AI/ML models for demand forecasting and predictive analytics.

### Key Capabilities
- 🎯 **Full-Stack E-Commerce** - Complete shopping experience from product browsing to checkout
- 📊 **Real-Time Analytics** - Live dashboards with sales metrics, revenue tracking, and order analytics
- 🔐 **Role-Based Access** - Separate admin and customer portals with distinct functionalities
- 📦 **Inventory Management** - Multi-warehouse stock tracking with low-stock alerts
- 🛒 **Shopping Cart System** - Persistent cart with localStorage, real-time updates
- 🎨 **Modern UI/UX** - Responsive design with data visualization using Recharts
- 🏗️ **Clean Architecture** - Separation of concerns with services, repositories, and models
- 🚀 **API-First Design** - RESTful APIs with OpenAPI documentation


## 📸 Screenshots

### Admin Dashboard
<div align="center">
  <img src="screenshots/admin-dashboard.png" alt="Admin Dashboard" width="800"/>
  <p><em>Comprehensive analytics with revenue charts, order status distribution, and top products</em></p>
</div>

### Customer Portal - Product Catalog
<div align="center">
  <img src="screenshots/products-page.png" alt="Product Catalog" width="800"/>
  <p><em>Product browsing with category filters, search, and add-to-cart functionality</em></p>
</div>

### Shopping Cart
<div align="center">
  <img src="screenshots/cart-page.png" alt="Shopping Cart" width="800"/>
  <p><em>Cart management with quantity controls, order summary, and checkout</em></p>
</div>

### Customer Dashboard
<div align="center">
  <img src="screenshots/customer-dashboard.png" alt="Customer Dashboard" width="800"/>
  <p><em>Personalized dashboard showing customer's orders and total spending</em></p>
</div>

### Order Management
<div align="center">
  <img src="screenshots/admin-orders.png" alt="Orders Page" width="800"/>
  <p><em>Complete order tracking with status updates and detailed views</em></p>
</div>

### Customer Management
<div align="center">
  <img src="screenshots/customers-page.png" alt="Customers Page" width="800"/>
  <p><em>Customer database with search and comprehensive customer profiles</em></p>
</div>

### Inventory Management
<div align="center">
  <img src="screenshots/inventory-page.png" alt="Inventory" width="800"/>
  <p><em>Multi-warehouse inventory tracking with real-time stock status</em></p>
</div>

## 🏗️ Architecture & Technical Design

### System Architecture
```
┌─────────────────────────────────────────────────────────────┐
│                       Frontend Layer                         │
│  React + TypeScript + Vite + React Router + Recharts        │
│  - Admin Portal (Dashboard, Inventory, Customers, Orders)   │
│  - Customer Portal (Products, Cart, Orders)                 │
│  - Context API (Auth, Cart State Management)                │
└──────────────────────┬──────────────────────────────────────┘
                       │ REST API (Axios)
┌──────────────────────┴──────────────────────────────────────┐
│                      Backend Layer                           │
│              FastAPI + Uvicorn + Pydantic                    │
│  ┌──────────────────────────────────────────────────────┐   │
│  │  API Routes Layer (Controllers)                      │   │
│  │  /auth, /products, /inventory, /customers, /orders   │   │
│  └──────────────────┬───────────────────────────────────┘   │
│  ┌──────────────────┴───────────────────────────────────┐   │
│  │  Service Layer (Business Logic)                      │   │
│  │  ProductService, OrderService, CustomerService       │   │
│  └──────────────────┬───────────────────────────────────┘   │
│  ┌──────────────────┴───────────────────────────────────┐   │
│  │  Repository Layer (Data Access)                      │   │
│  │  ProductRepository, OrderRepository, etc.            │   │
│  └──────────────────┬───────────────────────────────────┘   │
└────────────────────┬────────────────────────────────────────┘
                     │ SQLAlchemy ORM
┌────────────────────┴────────────────────────────────────────┐
│                  Database Layer                              │
│                 PostgreSQL 14                                │
│  Tables: products, inventory, customers, orders,             │
│          order_items, users                                  │
└──────────────────────────────────────────────────────────────┘
```

### Backend Architecture (FastAPI)

**Clean Architecture Pattern**
- **API Layer**: Route handlers that orchestrate requests
- **Service Layer**: Business logic and validation
- **Repository Layer**: Database operations and queries
- **Models Layer**: SQLAlchemy ORM models
- **Schemas Layer**: Pydantic models for validation and serialization

**Design Principles**
- Dependency Injection via FastAPI's `Depends()`
- Single Responsibility Principle per service/repository
- Repository Pattern for data abstraction
- DTO pattern using Pydantic schemas
- CORS middleware for cross-origin requests

### Frontend Architecture (React + TypeScript)

**Component Structure**
- **Pages**: Top-level route components
- **Components**: Reusable UI components (Navigation)
- **Context**: Global state management (AuthContext, CartContext)
- **API Client**: Axios instance with interceptors
- **Types**: TypeScript interfaces for type safety

**State Management**
- React Context API for auth and cart state
- localStorage persistence for cart data
- Axios interceptors for request/response logging

### Database Schema

```sql
┌─────────────┐       ┌──────────────┐       ┌─────────────┐
│  products   │       │  inventory   │       │   orders    │
├─────────────┤       ├──────────────┤       ├─────────────┤
│ id (PK)     │◄──────┤ product_id   │       │ id (PK)     │
│ name        │       │ quantity     │   ┌───┤ customer_id │
│ sku         │       │ warehouse    │   │   │ order_date  │
│ category    │       │ status       │   │   │ status      │
│ price       │       └──────────────┘   │   │ total       │
│ description │                          │   └─────────────┘
│ image_url   │                          │          │
└─────────────┘                          │          │
                                         │          ▼
┌─────────────┐                          │   ┌──────────────┐
│  customers  │                          │   │ order_items  │
├─────────────┤                          │   ├──────────────┤
│ id (PK)     │──────────────────────────┘   │ id (PK)      │
│ name        │                              │ order_id     │
│ email       │                              │ product_id   │
│ phone       │                              │ quantity     │
│ address     │                              │ unit_price   │
│ city        │                              └──────────────┘
│ country     │
└─────────────┘
```

### API Design

**RESTful Conventions**
- Standard HTTP methods (GET, POST, PUT, DELETE, PATCH)
- Proper status codes (200, 201, 400, 404, 500)
- Query parameters for filtering and pagination
- Request/Response validation via Pydantic
- Comprehensive error handling

**Authentication Flow**
```
Client → POST /auth/login {role: "admin"|"customer"}
       ← {user: {id, name, role, email}, token}
Client → Stores user in AuthContext
Client → Subsequent requests include user context
```

**Shopping Cart Flow**
```
1. Browse Products → GET /products/
2. Add to Cart → Context.addToCart() → localStorage
3. View Cart → Read from CartContext
4. Checkout → 
   a. Find/Create Customer → GET/POST /customers/
   b. Create Order → POST /orders/ {customer_id, items[]}
   c. Clear Cart → Context.clearCart()
5. View Orders → GET /orders/
```

## 🛠️ Technology Stack

### Backend Stack
| Technology | Version | Purpose |
|------------|---------|---------|
| **FastAPI** | 0.109.0 | High-performance async web framework |
| **Python** | 3.9+ | Core language |
| **SQLAlchemy** | 2.0.25 | ORM for database interactions |
| **PostgreSQL** | 14+ | Relational database |
| **Pydantic** | 2.5.3 | Data validation and serialization |
| **Uvicorn** | - | ASGI server |
| **Psycopg2** | - | PostgreSQL adapter |

### Frontend Stack
| Technology | Version | Purpose |
|------------|---------|---------|
| **React** | 18.2 | UI framework |
| **TypeScript** | 5.2 | Type-safe JavaScript |
| **Vite** | 5.0 | Build tool and dev server |
| **React Router** | 6.21 | Client-side routing |
| **Axios** | 1.6 | HTTP client |
| **Recharts** | 2.10 | Data visualization library |

### DevOps & Tools
| Technology | Purpose |
|------------|---------|
| **Docker** | Container orchestration |
| **Docker Compose** | Multi-container management |
| **PostgreSQL** | Database container |


## ✨ Features

### 🔑 Admin Portal Features
- **📊 Analytics Dashboard**
  - Total orders, revenue, and average order value metrics
  - Revenue by category bar chart
  - Order status distribution pie chart
  - Top products by quantity and revenue
  - Real-time data visualization with Recharts

- **📦 Inventory Management**
  - Multi-warehouse stock tracking (Warehouse A, B, C, Distribution Center)
  - Real-time inventory status (In Stock, Low Stock)
  - Product catalog with SKU, category, and pricing
  - Inventory adjustment capabilities

- **👥 Customer Management**
  - Complete customer database with search functionality
  - Customer profiles with contact information
  - Member registration dates
  - Email and phone number tracking

- **📋 Order Management**
  - View all orders across all customers
  - Order status tracking (Pending, Processing, Shipped, Delivered)
  - Order details with line items
  - Create manual orders

### 🛍️ Customer Portal Features
- **🏪 Product Catalog**
  - Browse 55+ products across 6 categories
  - Category filtering (Electronics, Fashion, Groceries, Sports, Books, Home & Kitchen)
  - Product search functionality
  - Product images from Unsplash CDN
  - Real-time price display

- **🛒 Shopping Cart**
  - Add/remove products with quantity controls
  - Persistent cart using localStorage
  - Real-time cart badge with item count
  - Order summary with subtotal, tax (10%), and total
  - One-click checkout process

- **📱 Customer Dashboard**
  - Personalized metrics (My Orders, Total Spent)
  - Recent orders table
  - Order history filtered by customer

- **📦 Order Tracking**
  - View personal order history
  - Order status updates
  - Order details with items and pricing

## 📁 Project Structure

```
airetail/
├── backend/
│   ├── app/
│   │   ├── api/                    # API route controllers
│   │   │   ├── auth.py            # Authentication endpoints
│   │   │   ├── products.py        # Product CRUD operations
│   │   │   ├── inventory.py       # Inventory management
│   │   │   ├── customers.py       # Customer operations
│   │   │   └── orders.py          # Order processing & analytics
│   │   ├── models/                 # SQLAlchemy ORM models
│   │   │   ├── product.py
│   │   │   ├── inventory.py
│   │   │   ├── customer.py
│   │   │   ├── order.py
│   │   │   └── user.py
│   │   ├── schemas/                # Pydantic validation schemas
│   │   │   ├── product.py
│   │   │   ├── inventory.py
│   │   │   ├── customer.py
│   │   │   ├── order.py
│   │   │   └── auth.py
│   │   ├── services/               # Business logic layer
│   │   │   ├── product_service.py
│   │   │   ├── inventory_service.py
│   │   │   ├── customer_service.py
│   │   │   └── order_service.py
│   │   ├── repositories/           # Data access layer
│   │   │   ├── product_repository.py
│   │   │   ├── inventory_repository.py
│   │   │   ├── customer_repository.py
│   │   │   └── order_repository.py
│   │   ├── core/                   # Core utilities
│   │   │   ├── database.py        # Database connection
│   │   │   ├── config.py          # Configuration
│   │   │   └── auth.py            # Authentication utilities
│   │   └── main.py                # FastAPI application entry
│   ├── scripts/
│   │   ├── seed_database.py       # Database seeding with realistic data
│   │   ├── add_image_column.py    # Migration for product images
│   │   └── add_product_images.py  # Populate product image URLs
│   └── requirements.txt           # Python dependencies
│
└── frontend/
    ├── src/
    │   ├── api/
    │   │   └── client.ts          # Axios API client with interceptors
    │   ├── components/
    │   │   └── Navigation.tsx     # Navigation bar with cart badge
    │   ├── context/
    │   │   ├── AuthContext.tsx    # Authentication state management
    │   │   └── CartContext.tsx    # Shopping cart state management
    │   ├── pages/
    │   │   ├── LoginPage.tsx      # Login/role selection
    │   │   ├── DashboardPage.tsx  # Admin & customer dashboards
    │   │   ├── ProductsPage.tsx   # Product catalog
    │   │   ├── CartPage.tsx       # Shopping cart
    │   │   ├── OrdersPage.tsx     # Order management
    │   │   ├── CustomersPage.tsx  # Customer management
    │   │   ├── InventoryPage.tsx  # Inventory management
    │   │   └── CreateOrderPage.tsx # Manual order creation
    │   ├── types/
    │   │   └── index.ts           # TypeScript interfaces
    │   ├── App.tsx                # Main app with routing
    │   └── main.tsx               # React entry point
    ├── package.json
    └── vite.config.ts             # Vite configuration
```


## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 14+ (or Docker)

### Setup with Docker (Recommended)

```powershell
# Start PostgreSQL
docker-compose up -d postgres

# Backend setup
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python scripts\seed_database.py
uvicorn app.main:app --host 0.0.0.0 --reload

# Frontend setup (new terminal)
cd frontend
npm install
npm run dev
```

### Access the Application
- **Frontend**: http://localhost:5173
- **Backend API**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs

### Login Credentials
- **Admin**: Select "Admin" role
- **Customer**: Select "Customer" role

## 🔌 API Documentation

### Authentication Endpoints
```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "role": "admin" | "customer"
}

Response: {
  "id": 1,
  "name": "Admin User",
  "role": "admin",
  "email": "admin@litmus7.com"
}
```

### Product Endpoints
```http
GET    /api/v1/products/                    # Get all products
GET    /api/v1/products/with-inventory      # Products with inventory
GET    /api/v1/products/search?q={query}    # Search products
GET    /api/v1/products/category/{category} # Filter by category
GET    /api/v1/products/{id}                # Get product by ID
POST   /api/v1/products/                    # Create product
PUT    /api/v1/products/{id}                # Update product
DELETE /api/v1/products/{id}                # Delete product
```

### Inventory Endpoints
```http
GET   /api/v1/inventory/              # Get all inventory
GET   /api/v1/inventory/low-stock     # Low stock items
GET   /api/v1/inventory/{product_id}  # Get inventory by product
PATCH /api/v1/inventory/adjust/{id}   # Adjust inventory quantity
```

### Customer Endpoints
```http
GET    /api/v1/customers/              # Get all customers
GET    /api/v1/customers/search?q=     # Search customers
GET    /api/v1/customers/email/{email} # Get by email
GET    /api/v1/customers/{id}          # Get customer by ID
POST   /api/v1/customers/              # Create customer
PUT    /api/v1/customers/{id}          # Update customer
DELETE /api/v1/customers/{id}          # Delete customer
```

### Order Endpoints
```http
GET  /api/v1/orders/                      # Get all orders
GET  /api/v1/orders/{id}                  # Get order by ID
GET  /api/v1/orders/customer/{id}         # Customer orders
GET  /api/v1/orders/sales-summary         # Sales analytics
POST /api/v1/orders/                      # Create order
PUT  /api/v1/orders/{id}/status           # Update order status

# Sales Summary Response
{
  "total_orders": 284,
  "total_revenue": 690418.71,
  "average_order_value": 2431.05,
  "orders_by_status": {...},
  "revenue_by_category": {...},
  "top_products": [...]
}
```

## 📊 Database Schema & Models

### Product Model
```python
class Product(Base):
    id: int (PK)
    name: str
    sku: str (Unique)
    category: str
    price: Decimal(10, 2)
    description: str
    image_url: str (nullable)
    created_at: datetime
```

### Inventory Model
```python
class Inventory(Base):
    id: int (PK)
    product_id: int (FK -> Product)
    quantity: int
    warehouse_location: str
    status: str  # "in_stock", "low_stock", "out_of_stock"
    last_updated: datetime
```

### Customer Model
```python
class Customer(Base):
    id: int (PK)
    name: str
    email: str (Unique)
    phone: str
    address: str
    city: str
    country: str
    created_at: datetime
```

### Order Model
```python
class Order(Base):
    id: int (PK)
    customer_id: int (FK -> Customer)
    order_date: datetime
    status: str  # "pending", "processing", "shipped", "delivered"
    total: Decimal(10, 2)
    
    # Relationships
    customer: Customer
    items: List[OrderItem]
```

### OrderItem Model
```python
class OrderItem(Base):
    id: int (PK)
    order_id: int (FK -> Order)
    product_id: int (FK -> Product)
    quantity: int
    unit_price: Decimal(10, 2)
```

## 🎯 Key Features & Implementation Details

### Shopping Cart System
- **Technology**: React Context API + localStorage
- **Features**:
  - Add/remove items with quantity controls
  - Persistent cart across sessions
  - Real-time cart count badge in navigation
  - Automatic total calculation with tax
- **Implementation**: CartContext manages state, persists to localStorage on every change

### Role-Based Access Control
- **Admin Portal**: Full access to all features
- **Customer Portal**: Limited to shopping, cart, and personal orders
- **Implementation**: AuthContext stores user role, conditional rendering based on role

### Real-Time Analytics
- **Data Visualization**: Recharts library
- **Metrics**: Total orders, revenue, average order value
- **Charts**: Bar chart for revenue by category, pie chart for order status
- **Updates**: Real-time data from PostgreSQL aggregations

### Multi-Warehouse Inventory
- **Warehouses**: Warehouse A, B, C, Distribution Center
- **Status Tracking**: In Stock (green), Low Stock (orange), Out of Stock (red)
- **Thresholds**: Low stock alert when quantity < 30

### Customer Data Isolation
- **Dashboard**: Customers see only their orders and spending
- **Orders Page**: Filtered by customer email/name
- **Implementation**: Server-side filtering in OrderService

## 💾 Seed Data

The database seeding script (`scripts/seed_database.py`) populates:

| Entity | Count | Details |
|--------|-------|---------|
| **Products** | 55+ | Across 6 categories with realistic pricing |
| **Inventory** | 55+ | Multi-warehouse stock levels |
| **Customers** | 100 | Realistic names, emails, addresses |
| **Orders** | 280+ | 6 months of historical data |
| **Order Items** | 800+ | Multiple items per order |

### Product Categories
- **Electronics**: Samsung TV, Apple iPhone, Sony Headphones, Dell Laptop, Canon Camera (10 items)
- **Fashion**: Nike Sneakers, Levi's Jeans, Ray-Ban Sunglasses, North Face Jacket (10 items)
- **Groceries**: Organic produce, dairy, snacks, beverages (10 items)
- **Sports & Outdoors**: Fitness equipment, camping gear, bikes (10 items)
- **Books**: Fiction, non-fiction, educational (5 items)
- **Home & Kitchen**: Appliances, cookware, decor (10 items)

## 🔐 Security & Best Practices

### Backend
- ✅ Pydantic validation on all inputs
- ✅ SQL injection prevention via SQLAlchemy ORM
- ✅ CORS configuration for development
- ✅ Error handling with proper HTTP status codes
- ✅ Database connection pooling
- ✅ Environment variables for sensitive data

### Frontend
- ✅ TypeScript for type safety
- ✅ Axios interceptors for logging and error handling
- ✅ Protected routes requiring authentication
- ✅ Client-side validation before API calls
- ✅ localStorage for cart persistence
- ✅ Proper error boundaries

### Production Recommendations
- [ ] Implement JWT authentication
- [ ] Add password hashing (bcrypt)
- [ ] Enable HTTPS/TLS
- [ ] Add rate limiting
- [ ] Implement API key authentication
- [ ] Add input sanitization
- [ ] Enable database backups
- [ ] Add monitoring and logging (ELK stack)

## 🔮 Future Enhancements & Roadmap

### Phase 2: Advanced Analytics
- 📈 Sales trend forecasting
- 📊 Customer segmentation analysis
- 💰 Revenue prediction models
- 📉 Demand pattern recognition
- 🎯 Product recommendation engine

### Phase 3: AI/ML Integration
- 🤖 Demand forecasting models (ARIMA, Prophet, LSTM)
- 🧠 Customer churn prediction
- 💡 Dynamic pricing optimization
- 🔍 Anomaly detection for fraud prevention
- 📦 Inventory optimization algorithms

### Phase 4: Enhanced Features
- 💳 Payment gateway integration (Stripe, PayPal)
- 📧 Email notifications for order updates
- 📱 Mobile app (React Native)
- 🌍 Multi-language support
- 🎨 Customizable themes
- 📊 Advanced reporting and exports
- 🔔 Real-time notifications (WebSocket)

## 🛠️ Development Guidelines

### Backend Code Standards
```python
# Service Layer - Business Logic
class ProductService:
    def __init__(self, db: Session):
        self.repository = ProductRepository(db)
    
    def create_product(self, data: ProductCreate) -> ProductResponse:
        # Validation logic
        # Business rules
        product = self.repository.create(data)
        return ProductResponse.model_validate(product)

# Repository Layer - Data Access
class ProductRepository:
    def __init__(self, db: Session):
        self.db = db
    
    def create(self, data: ProductCreate) -> Product:
        product = Product(**data.model_dump())
        self.db.add(product)
        self.db.commit()
        return product
```

### Frontend Code Standards
```typescript
// Context for Global State
interface CartContextType {
  cartItems: CartItem[];
  addToCart: (product: Product) => void;
  removeFromCart: (productId: number) => void;
  clearCart: () => void;
  getCartTotal: () => number;
}

// API Client with Interceptors
const apiClient = axios.create({
  baseURL: 'http://localhost:8000/api/v1',
  timeout: 10000,
});

apiClient.interceptors.response.use(
  response => response,
  error => {
    console.error('API Error:', error);
    return Promise.reject(error);
  }
);
```

## 📈 Performance Optimization

### Database Optimization
- Indexes on frequently queried columns (email, sku, category)
- Connection pooling for concurrent requests
- Efficient JOIN queries using SQLAlchemy relationships
- Pagination for large datasets

### Frontend Optimization
- Vite for fast HMR (Hot Module Replacement)
- Code splitting via React Router
- Lazy loading for images
- localStorage for cart persistence (reduces API calls)
- Memoization for expensive calculations

## 🤝 Contributing

This platform is designed with extensibility in mind. To contribute:

1. Fork the repository
2. Create a feature branch
3. Follow existing code patterns
4. Write meaningful commit messages
5. Submit a pull request

## 📄 License

Built for enterprise retail analytics and e-commerce solutions.

---

<div align="center">

**Built with ❤️ using FastAPI, React, and PostgreSQL**

[![FastAPI](https://img.shields.io/badge/docs-FastAPI-009688?style=flat&logo=fastapi)](http://localhost:8000/docs)
[![Frontend](https://img.shields.io/badge/app-React-61DAFB?style=flat&logo=react)](http://localhost:5173)

</div>
