# Testing Guide - AI Retail Platform

## Manual Testing Checklist

### 1. Backend API Testing (Using Swagger UI)

**Access API Documentation:**
Navigate to http://localhost:8000/docs

#### Auth Endpoints
- [ ] POST `/api/v1/auth/login` with role="admin"
- [ ] POST `/api/v1/auth/login` with role="customer"

#### Products Endpoints
- [ ] GET `/api/v1/products/` - List all products
- [ ] GET `/api/v1/products/with-inventory` - Products with stock info
- [ ] GET `/api/v1/products/{id}` - Get specific product (try id=1)
- [ ] GET `/api/v1/products/category/Electronics` - Filter by category
- [ ] GET `/api/v1/products/search?q=iPhone` - Search products
- [ ] POST `/api/v1/products/` - Create new product
- [ ] PUT `/api/v1/products/{id}` - Update product
- [ ] DELETE `/api/v1/products/{id}` - Delete product

#### Inventory Endpoints
- [ ] GET `/api/v1/inventory/` - List all inventory
- [ ] GET `/api/v1/inventory/low-stock` - Get low stock items
- [ ] GET `/api/v1/inventory/product/{product_id}` - Get inventory for product
- [ ] PATCH `/api/v1/inventory/adjust/{product_id}?quantity_change=10` - Adjust stock
- [ ] PUT `/api/v1/inventory/{id}` - Update inventory

#### Customers Endpoints
- [ ] GET `/api/v1/customers/` - List all customers
- [ ] GET `/api/v1/customers/{id}` - Get specific customer
- [ ] GET `/api/v1/customers/search?q=John` - Search customers
- [ ] POST `/api/v1/customers/` - Create new customer
- [ ] PUT `/api/v1/customers/{id}` - Update customer
- [ ] DELETE `/api/v1/customers/{id}` - Delete customer

#### Orders Endpoints
- [ ] GET `/api/v1/orders/` - List all orders
- [ ] GET `/api/v1/orders/{id}` - Get specific order
- [ ] GET `/api/v1/orders/customer/{customer_id}` - Customer orders
- [ ] GET `/api/v1/orders/sales-summary` - Sales analytics
- [ ] POST `/api/v1/orders/` - Create new order
- [ ] PATCH `/api/v1/orders/{id}/status?status=shipped` - Update status

### 2. Frontend Testing

#### Login Flow
1. [ ] Navigate to http://localhost:5173
2. [ ] Should redirect to login page
3. [ ] Select "Admin" role
4. [ ] Click Login
5. [ ] Should redirect to dashboard
6. [ ] Verify navigation shows admin menu items
7. [ ] Click Logout
8. [ ] Login as "Customer"
9. [ ] Verify limited menu items

#### Dashboard Page
**As Admin:**
- [ ] View sales statistics cards
- [ ] Check revenue by category chart loads
- [ ] Check orders by status pie chart loads
- [ ] Verify top products table displays
- [ ] Check all numbers make sense

**As Customer:**
- [ ] Same checks as admin (should see same data)

#### Products Page
- [ ] Products grid displays correctly
- [ ] Search for "iPhone"
- [ ] Click "Show All" to reset
- [ ] Filter by "Electronics" category
- [ ] Filter by "Fashion" category
- [ ] Filter by "Groceries" category
- [ ] Verify product cards show name, price, category, SKU

#### Inventory Page (Admin Only)
- [ ] Table displays all products with stock
- [ ] Check quantity columns
- [ ] Verify warehouse location shows
- [ ] Check stock status colors (red/yellow/green)
- [ ] Verify stat cards at bottom
- [ ] Sort by clicking column headers (if implemented)

#### Customers Page (Admin Only)
- [ ] Table displays all customers
- [ ] Search for a customer by name
- [ ] Search for a customer by email
- [ ] Click "Show All" to reset
- [ ] Verify all customer data displays correctly

#### Orders Page
**View Orders:**
- [ ] Table displays all orders
- [ ] Check order IDs
- [ ] Verify customer names
- [ ] Check order dates
- [ ] Verify totals are correct
- [ ] Check status colors
- [ ] Click "View Details" on an order
- [ ] Modal opens with full order details
- [ ] Verify order items table
- [ ] Check total calculation
- [ ] Close modal

#### Create Order Page (Admin Only)
- [ ] Select customer from dropdown
- [ ] Shipping address auto-fills
- [ ] Click "Add to Order" on multiple products
- [ ] Verify products appear in order summary
- [ ] Change quantity of an item
- [ ] Remove an item
- [ ] Check total updates correctly
- [ ] Click "Create Order"
- [ ] Should redirect to orders page
- [ ] Find newly created order in list

### 3. Database Verification

**Using psql or pgAdmin:**

```sql
-- Check products count
SELECT COUNT(*) FROM products;
-- Should return 55+

-- Check orders count
SELECT COUNT(*) FROM orders;
-- Should return 200+

-- Check customers count
SELECT COUNT(*) FROM customers;
-- Should return 100

-- Check inventory
SELECT p.name, i.quantity, i.warehouse_location 
FROM products p 
JOIN inventory i ON p.id = i.product_id 
LIMIT 10;

-- Check order totals
SELECT id, customer_id, total, status 
FROM orders 
ORDER BY order_date DESC 
LIMIT 10;

-- Verify relationships
SELECT o.id, c.name, COUNT(oi.id) as item_count, o.total
FROM orders o
JOIN customers c ON o.customer_id = c.id
JOIN order_items oi ON o.id = oi.order_id
GROUP BY o.id, c.name, o.total
LIMIT 10;
```

### 4. Error Handling Tests

#### Backend Error Cases
- [ ] Try to get non-existent product (404)
- [ ] Try to create product with invalid data (422)
- [ ] Try to create customer with duplicate email (400)
- [ ] Try to create order with empty items (422)
- [ ] Try to get non-existent order (404)

#### Frontend Error Cases
- [ ] Disconnect backend, try to load page
- [ ] Should show loading or error state
- [ ] Try to create order without items
- [ ] Should show validation error
- [ ] Search for non-existent product
- [ ] Should show "No products found"

### 5. Role-Based Access Tests

**As Customer:**
- [ ] Try to access `/inventory` - Should redirect to dashboard
- [ ] Try to access `/customers` - Should redirect to dashboard
- [ ] Try to access `/create-order` - Should redirect to dashboard
- [ ] Can access: Dashboard, Products, Orders

**As Admin:**
- [ ] Can access all pages
- [ ] Can see "Create Order" in navigation
- [ ] Can see "Inventory" in navigation
- [ ] Can see "Customers" in navigation

### 6. Performance Tests

#### Load Testing
- [ ] Load 100 products - Should be instant
- [ ] Load orders page - Should load in < 2 seconds
- [ ] Dashboard with charts - Should render in < 3 seconds
- [ ] Search products - Should return results instantly

#### Database Query Efficiency
```sql
-- Check for N+1 queries
EXPLAIN ANALYZE 
SELECT * FROM orders 
WHERE id IN (SELECT id FROM orders LIMIT 10);

-- Verify indexes are used
EXPLAIN SELECT * FROM products WHERE category = 'Electronics';
```

### 7. Integration Tests

#### Full Order Flow
1. [ ] Login as admin
2. [ ] Go to create order page
3. [ ] Select customer
4. [ ] Add 3 products to order
5. [ ] Verify total calculates correctly
6. [ ] Submit order
7. [ ] Go to orders page
8. [ ] Find and open new order
9. [ ] Verify all details are correct
10. [ ] Check database for order record

#### Inventory Update Flow
1. [ ] Note current inventory for a product
2. [ ] Create order with that product
3. [ ] **Note:** Current version doesn't auto-decrement inventory
4. [ ] This is a feature for Phase 2

### 8. Browser Compatibility

Test in multiple browsers:
- [ ] Chrome/Edge (Chromium)
- [ ] Firefox
- [ ] Safari (if on Mac)

### 9. Responsive Design Tests

Test at different screen sizes:
- [ ] Desktop (1920x1080)
- [ ] Laptop (1366x768)
- [ ] Tablet (768x1024)
- [ ] Mobile (375x667)

### 10. Data Validation Tests

#### Create Product
```json
{
  "name": "Test Product",
  "category": "Test",
  "price": 99.99,
  "sku": "TEST-001",
  "description": "Test description"
}
```
- [ ] Valid data - Should succeed
- [ ] Missing name - Should fail
- [ ] Negative price - Should fail
- [ ] Duplicate SKU - Should fail

#### Create Order
```json
{
  "customer_id": 1,
  "shipping_address": "123 Test St",
  "items": [
    {"product_id": 1, "quantity": 2},
    {"product_id": 2, "quantity": 1}
  ]
}
```
- [ ] Valid data - Should succeed
- [ ] Empty items - Should fail
- [ ] Invalid customer_id - Should fail
- [ ] Invalid product_id - Should fail
- [ ] Zero quantity - Should fail

## Expected Test Results

### Sales Summary (Approximate)
- Total Orders: ~200+
- Total Revenue: $50,000 - $100,000
- Average Order Value: $200 - $500
- Top Products: Should show 10 items
- Orders by Status: Mix of all statuses
- Revenue by Category: All categories represented

### Inventory Status
- Total Products: 55
- Low Stock Items: 5-10
- Out of Stock: 0-2

### Performance Benchmarks
- API Response Time: < 100ms for simple queries
- Dashboard Load: < 3 seconds
- Order Creation: < 1 second
- Search Results: < 500ms

## Bug Reporting Template

If you find issues, report them with:

```
Title: [Component] Brief description

Environment:
- OS: Windows/Mac/Linux
- Browser: Chrome 120
- Backend: Running/Not Running
- Database: Running/Not Running

Steps to Reproduce:
1. Go to ...
2. Click on ...
3. Enter ...
4. Observe ...

Expected Behavior:
What should happen

Actual Behavior:
What actually happens

Screenshots:
[Attach if applicable]

Console Errors:
[Browser console or server logs]
```

## Success Criteria

✅ All API endpoints return correct status codes
✅ Frontend loads without console errors
✅ All CRUD operations work correctly
✅ Charts and visualizations display properly
✅ Role-based access control functions correctly
✅ Data persistence across page refreshes
✅ Responsive design works on different screen sizes
✅ Search and filter functions work correctly
✅ Order creation flow completes successfully
✅ Database relationships maintained properly

## Next Steps After Testing

1. Document any bugs found
2. Test fixes
3. Performance optimization if needed
4. Security audit
5. Prepare for Phase 2 features

---

**Note:** This is Phase 1 testing. Phase 2 will include:
- ML model integration testing
- Analytics accuracy validation
- Forecasting model performance
- Real-time updates testing
