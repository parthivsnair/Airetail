# Quick Start Guide

## Prerequisites
- Python 3.9+
- Node.js 18+
- PostgreSQL 14+

## Option 1: Local Setup (Recommended for Development)

### Step 1: Setup PostgreSQL

**Using Docker (Easiest):**
```powershell
docker run --name retail-postgres -e POSTGRES_DB=retail_db -e POSTGRES_USER=retail_user -e POSTGRES_PASSWORD=retail_pass -p 5432:5432 -d postgres:14
```

**Or install PostgreSQL locally and create database.**

### Step 2: Backend Setup

```powershell
cd backend

# Create virtual environment
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
copy .env.example .env

# Initialize and seed database
python scripts\seed_database.py

# Run backend
uvicorn app.main:app --reload
```

Backend: http://localhost:8000
API Docs: http://localhost:8000/docs

### Step 3: Frontend Setup

Open a new terminal:

```powershell
cd frontend

# Install dependencies
npm install

# Run frontend
npm run dev
```

Frontend: http://localhost:5173

### Step 4: Login

Go to http://localhost:5173

**Demo Login:**
- Select "Admin" or "Customer"
- Click Login

## Option 2: Docker Compose (Full Stack)

```powershell
# Start all services
docker-compose up -d

# Seed database (first time only)
docker-compose exec backend python scripts/seed_database.py

# View logs
docker-compose logs -f
```

Access:
- Frontend: http://localhost:5173
- Backend: http://localhost:8000
- API Docs: http://localhost:8000/docs

## What's Included

✅ 55+ products across 6 categories
✅ 100 customers with realistic data
✅ 200+ orders over 6 months
✅ Full inventory tracking
✅ Sales analytics dashboard
✅ Role-based access control

## Default Users

**Admin:** Full access to all features
**Customer:** Limited access to products and orders

## Troubleshooting

**Database connection error:**
- Check PostgreSQL is running
- Verify credentials in .env file
- Ensure database exists

**Frontend can't connect to backend:**
- Verify backend is running on port 8000
- Check CORS settings in backend/app/core/config.py

**Port already in use:**
- Change ports in docker-compose.yml or config files

## Next Steps

1. Explore the API documentation at `/docs`
2. Check out the sales dashboard
3. Create test orders
4. View analytics and charts

For detailed documentation, see README.md
