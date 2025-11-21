#!/bin/bash

# Setup Script for Task Manager Application

echo "🎯 Task Manager - Full Setup Script"
echo "===================================="
echo ""

# Backend Setup
echo "📦 Setting up Backend..."
cd server

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
else
    echo "✓ Virtual environment already exists"
fi

# Activate virtual environment and install dependencies
echo "Installing Python dependencies..."
source venv/bin/activate
pip install -r requirements.txt

# Create .env file if it doesn't exist
if [ ! -f ".env" ]; then
    echo "Creating .env file from template..."
    cp .env.example .env
    echo "⚠️  Please edit server/.env and set your SECRET_KEY"
else
    echo "✓ .env file already exists"
fi

# Initialize database
if [ ! -d "migrations" ]; then
    echo "Initializing database..."
    flask db init
    flask db migrate -m "Initial migration"
    flask db upgrade
    echo "Seeding database with demo data..."
    python seed.py
else
    echo "✓ Database already initialized"
fi

cd ..

# Frontend Setup
echo ""
echo "⚛️  Setting up Frontend..."
cd client

if [ ! -d "node_modules" ]; then
    echo "Installing Node dependencies..."
    npm install
else
    echo "✓ Node modules already installed"
fi

cd ..

echo ""
echo "✅ Setup complete!"
echo ""
echo "To start the application:"
echo "  ./start-dev.sh"
echo ""
echo "Or start servers separately:"
echo "  Backend:  cd server && source venv/bin/activate && python app.py"
echo "  Frontend: cd client && npm start"
echo ""
echo "Demo credentials:"
echo "  Username: demo"
echo "  Password: password123"
