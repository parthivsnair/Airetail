# System Architecture Diagram

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         FRONTEND LAYER                          │
│                   (React + TypeScript + Vite)                   │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │  Login   │  │Dashboard │  │ Products │  │Inventory │      │
│  │   Page   │  │   Page   │  │   Page   │  │   Page   │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│                                                                 │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐                    │
│  │Customers │  │  Orders  │  │  Create  │                    │
│  │   Page   │  │   Page   │  │  Order   │                    │
│  └──────────┘  └──────────┘  └──────────┘                    │
│                                                                 │
│              ┌─────────────────────┐                           │
│              │   Auth Context      │                           │
│              │  (User State Mgmt)  │                           │
│              └─────────────────────┘                           │
│                         │                                       │
│              ┌─────────────────────┐                           │
│              │    API Client       │                           │
│              │  (Axios + Types)    │                           │
│              └─────────────────────┘                           │
└─────────────────────────────────────────────────────────────────┘
                           │
                      HTTP/REST API
                           │
┌─────────────────────────────────────────────────────────────────┐
│                         BACKEND LAYER                           │
│                        (FastAPI + Python)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  API LAYER (Controllers)                                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │  Auth    │  │ Products │  │Inventory │  │Customers │      │
│  │  Routes  │  │  Routes  │  │  Routes  │  │  Routes  │      │
│  └──────────┘  └──────────┘  └──────────┘  └──────────┘      │
│       │             │              │              │            │
│  ┌──────────┐                                                  │
│  │  Orders  │                                                  │
│  │  Routes  │                                                  │
│  └──────────┘                                                  │
│       │                                                         │
├───────┼─────────────────────────────────────────────────────────┤
│       │                                                         │
│  SERVICE LAYER (Business Logic)                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │   Product    │  │  Inventory   │  │  Customer    │        │
│  │   Service    │  │   Service    │  │   Service    │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│         │                  │                  │                │
│  ┌──────────────┐                                              │
│  │    Order     │                                              │
│  │   Service    │                                              │
│  └──────────────┘                                              │
│         │                                                       │
├─────────┼───────────────────────────────────────────────────────┤
│         │                                                       │
│  REPOSITORY LAYER (Data Access)                                │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │   Product    │  │  Inventory   │  │  Customer    │        │
│  │  Repository  │  │  Repository  │  │  Repository  │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│         │                  │                  │                │
│  ┌──────────────┐                                              │
│  │    Order     │                                              │
│  │  Repository  │                                              │
│  └──────────────┘                                              │
│         │                                                       │
├─────────┼───────────────────────────────────────────────────────┤
│         │                                                       │
│  MODEL LAYER (ORM)                                              │
│  ┌──────────────────────────────────────────────────┐          │
│  │  SQLAlchemy Models                               │          │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐           │          │
│  │  │  User   │ │ Product │ │Customer │           │          │
│  │  └─────────┘ └─────────┘ └─────────┘           │          │
│  │  ┌─────────┐ ┌─────────┐ ┌─────────┐           │          │
│  │  │  Order  │ │OrderItem│ │Inventory│           │          │
│  │  └─────────┘ └─────────┘ └─────────┘           │          │
│  └──────────────────────────────────────────────────┘          │
│                          │                                      │
│  ┌────────────────────────────────────────────────┐            │
│  │  FUTURE MODULES (Phase 2)                     │            │
│  │  ┌──────────────┐    ┌──────────────┐        │            │
│  │  │  Analytics   │    │  ML Models   │        │            │
│  │  │   Module     │    │   Module     │        │            │
│  │  └──────────────┘    └──────────────┘        │            │
│  └────────────────────────────────────────────────┘            │
└─────────────────────────────────────────────────────────────────┘
                           │
                      PostgreSQL
                           │
┌─────────────────────────────────────────────────────────────────┐
│                       DATABASE LAYER                            │
│                        (PostgreSQL 14+)                         │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │    users     │  │   products   │  │  customers   │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│                                                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐        │
│  │   orders     │  │ order_items  │  │  inventory   │        │
│  └──────────────┘  └──────────────┘  └──────────────┘        │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### Example: Creating an Order

```
1. Frontend (CreateOrderPage)
   └─> User fills order form with customer & products
       │
2. API Client
   └─> POST /api/v1/orders/
       │
3. Order Controller (API Layer)
   └─> Validates request with Pydantic
       │
4. Order Service (Business Logic)
   └─> Calculates totals
   └─> Validates customer exists
   └─> Validates products exist
       │
5. Order Repository (Data Access)
   └─> Creates Order record
   └─> Creates OrderItem records
   └─> Commits transaction
       │
6. SQLAlchemy ORM
   └─> Generates SQL queries
       │
7. PostgreSQL Database
   └─> Stores order data
       │
8. Response flows back up the stack
   └─> Repository → Service → Controller → API Client → Frontend
```

## Database Schema

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│    users    │         │  customers  │         │  products   │
├─────────────┤         ├─────────────┤         ├─────────────┤
│ id          │         │ id          │         │ id          │
│ name        │         │ name        │         │ name        │
│ email       │         │ email       │         │ category    │
│ role        │         │ phone       │         │ price       │
└─────────────┘         │ address     │         │ description │
                        │ city        │         │ sku         │
                        │ country     │         └──────┬──────┘
                        │ created_at  │                │
                        └──────┬──────┘                │
                               │                       │
                               │ 1                   1 │
                               │                       │
                               │ N                   1 │
                        ┌──────┴──────┐         ┌─────┴───────┐
                        │   orders    │         │  inventory  │
                        ├─────────────┤         ├─────────────┤
                        │ id          │         │ id          │
                        │ customer_id │────┐    │ product_id  │
                        │ order_date  │    │    │ quantity    │
                        │ total       │    │    │ warehouse   │
                        │ status      │    │    │ reorder_lvl │
                        │ shipping    │    │    └─────────────┘
                        └──────┬──────┘    │
                               │           │
                               │ 1         │
                               │           │
                               │ N         │
                        ┌──────┴──────┐    │
                        │ order_items │    │
                        ├─────────────┤    │
                        │ id          │    │
                        │ order_id    │────┘
                        │ product_id  │
                        │ quantity    │
                        │ price       │
                        └─────────────┘
```

## Request/Response Flow

```
Client Request
     │
     ├─> Authentication (role-based)
     │
     ├─> Route Matching (FastAPI)
     │
     ├─> Request Validation (Pydantic schemas)
     │
     ├─> Service Layer
     │    └─> Business Logic
     │    └─> Authorization checks
     │
     ├─> Repository Layer
     │    └─> Database queries
     │    └─> ORM operations
     │
     ├─> Database
     │    └─> Execute SQL
     │    └─> Return results
     │
     ├─> Response Serialization (Pydantic)
     │
     └─> JSON Response to Client
```

## Technology Integration

```
┌──────────────────────────────────────────────────┐
│                  Development                     │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │   Vite   │  │TypeScript│  │  React   │      │
│  │  (Build) │  │ (Types)  │  │  (UI)    │      │
│  └──────────┘  └──────────┘  └──────────┘      │
│                                                  │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │ FastAPI  │  │Pydantic  │  │SQLAlchemy│      │
│  │(Backend) │  │(Validate)│  │  (ORM)   │      │
│  └──────────┘  └──────────┘  └──────────┘      │
└──────────────────────────────────────────────────┘
                     │
┌──────────────────────────────────────────────────┐
│                   Runtime                        │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐      │
│  │  Uvicorn │  │PostgreSQL│  │  Docker  │      │
│  │ (Server) │  │   (DB)   │  │(Optional)│      │
│  └──────────┘  └──────────┘  └──────────┘      │
└──────────────────────────────────────────────────┘
```

## Deployment Architecture

```
┌─────────────────────────────────────────────────┐
│              Docker Compose (Optional)          │
├─────────────────────────────────────────────────┤
│                                                 │
│  ┌──────────────┐  ┌──────────────┐           │
│  │   Frontend   │  │   Backend    │           │
│  │  Container   │  │  Container   │           │
│  │   (Node)     │  │   (Python)   │           │
│  │  Port: 5173  │  │  Port: 8000  │           │
│  └──────────────┘  └──────────────┘           │
│          │                │                     │
│          │                │                     │
│          │         ┌──────┴──────┐             │
│          │         │  PostgreSQL │             │
│          │         │  Container  │             │
│          │         │  Port: 5432 │             │
│          │         └─────────────┘             │
│          │                                      │
└──────────┼──────────────────────────────────────┘
           │
      ┌────┴────┐
      │  Users  │
      └─────────┘
```

## Phase 2 Extension Points

```
Current:                    Future Phase 2:
┌────────────┐             ┌────────────┐
│  Products  │             │  Products  │
│  Orders    │             │  Orders    │
│  Customers │             │  Customers │
└────────────┘             └──────┬─────┘
                                  │
                           ┌──────┴──────┐
                           │  Analytics  │
                           │   Engine    │
                           └──────┬──────┘
                                  │
                    ┌─────────────┼─────────────┐
                    │             │             │
             ┌──────▼─────┐ ┌────▼─────┐ ┌────▼─────┐
             │  Demand    │ │  Sales   │ │ Customer │
             │ Forecast   │ │Analytics │ │Segments  │
             └────────────┘ └──────────┘ └──────────┘
                    │             │             │
             ┌──────▼─────────────▼─────────────▼──┐
             │        ML Models Layer               │
             │  - Time Series Forecasting           │
             │  - Regression Models                 │
             │  - Clustering Algorithms             │
             └──────────────────────────────────────┘
```

---

This architecture provides:
✅ **Clean Separation**: Each layer has clear responsibilities
✅ **Scalability**: Easy to add new features and services
✅ **Maintainability**: Well-organized, documented code
✅ **Testability**: Each layer can be tested independently
✅ **Extensibility**: Ready for ML and analytics integration
