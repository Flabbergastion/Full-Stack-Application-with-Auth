#!/bin/bash

# Start Backend and Frontend Development Servers

echo "🚀 Starting Task Manager Application..."

# Check if virtual environment exists
if [ ! -d "server/venv" ]; then
    echo "❌ Virtual environment not found. Please run setup first:"
    echo "   cd server && python3 -m venv venv && source venv/bin/activate && pip install -r requirements.txt"
    exit 1
fi

# Check if node_modules exists
if [ ! -d "client/node_modules" ]; then
    echo "❌ Node modules not found. Please run setup first:"
    echo "   cd client && npm install"
    exit 1
fi

# Start backend server
echo "🔧 Starting Flask backend server on port 5555..."
cd server
source venv/bin/activate
python app.py &
BACKEND_PID=$!
cd ..

# Wait a moment for backend to start
sleep 2

# Start frontend server
echo "⚛️  Starting React frontend server on port 3000..."
cd client
npm start &
FRONTEND_PID=$!
cd ..

echo ""
echo "✅ Both servers are running!"
echo "   Backend:  http://localhost:5555"
echo "   Frontend: http://localhost:3000"
echo ""
echo "Press Ctrl+C to stop both servers"

# Wait for Ctrl+C
trap "kill $BACKEND_PID $FRONTEND_PID; exit" INT
wait
