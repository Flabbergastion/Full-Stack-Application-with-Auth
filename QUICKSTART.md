# Quick Start Guide

Get your Task Manager application running in 5 minutes!

## Prerequisites

- Python 3.8+ installed
- Node.js 14+ installed
- Git installed

## Installation

### Option 1: Automated Setup (Recommended)

```bash
# Clone or navigate to the project
cd Full-Stack-Application-with-Auth

# Run the setup script
./setup.sh
```

This will:
- Create Python virtual environment
- Install all Python dependencies
- Set up database with migrations
- Create demo user with sample data
- Install Node.js dependencies

### Option 2: Manual Setup

**Backend Setup:**
```bash
cd server
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
python seed.py
cd ..
```

**Frontend Setup:**
```bash
cd client
npm install
cd ..
```

## Running the Application

### Option 1: Both Servers at Once

```bash
./start-dev.sh
```

This starts both backend (port 5555) and frontend (port 3000).

### Option 2: Separate Terminals

**Terminal 1 - Backend:**
```bash
cd server
source venv/bin/activate
python app.py
```

**Terminal 2 - Frontend:**
```bash
cd client
npm start
```

## Access the Application

Open your browser and go to:
- **Frontend**: http://localhost:3000
- **Backend API**: http://localhost:5555

## Demo Login

Use these credentials to explore the app:
- **Username**: demo
- **Password**: password123

The demo account has sample tasks and categories already created.

## First Steps

1. **Login** with the demo credentials
2. **View the Dashboard** to see your task statistics
3. **Create a Category** (e.g., "Work", "Personal")
4. **Create a Task** and assign it to a category
5. **Mark tasks as complete** by clicking the checkbox
6. **Filter tasks** by status (All, Pending, Completed)
7. **Try creating your own account** by clicking Register

## What's Next?

- Read the full [README.md](README.md) for detailed documentation
- Check [CONTRIBUTING.md](CONTRIBUTING.md) for development guidelines
- See [DEPLOYMENT.md](DEPLOYMENT.md) when ready to deploy

## Troubleshooting

**Port already in use?**
```bash
# Find and kill the process using port 5555 or 3000
lsof -ti:5555 | xargs kill -9
lsof -ti:3000 | xargs kill -9
```

**Database issues?**
```bash
cd server
rm app.db
rm -rf migrations
flask db init
flask db migrate -m "Fresh start"
flask db upgrade
python seed.py
```

**Frontend errors?**
```bash
cd client
rm -rf node_modules package-lock.json
npm install
```

**Backend errors?**
```bash
cd server
source venv/bin/activate
pip install --upgrade -r requirements.txt
```

## Need Help?

Check the error messages in:
- Terminal where backend is running
- Terminal where frontend is running
- Browser console (F12 → Console tab)
- Browser Network tab (F12 → Network tab)

## Feature Overview

### ✅ What You Can Do

- **User Management**
  - Register new account
  - Login securely
  - Logout
  - Session persistence

- **Task Management**
  - Create tasks with title, description, due date
  - Edit existing tasks
  - Mark tasks as complete/incomplete
  - Delete tasks
  - Filter by status
  - Assign to categories

- **Category Management**
  - Create color-coded categories
  - Edit category name and color
  - Delete categories (tasks remain)
  - View task counts per category

- **Dashboard**
  - View total tasks
  - See completed vs pending
  - Check category count
  - Quick access to recent tasks

## Security Notes

✅ All passwords are hashed with bcrypt  
✅ Sessions are secure and HTTP-only  
✅ Users can only access their own data  
✅ Input is validated on both frontend and backend  
✅ CORS is configured for frontend access  

## Development Tips

- **Backend runs on**: http://localhost:5555
- **Frontend runs on**: http://localhost:3000
- **Frontend proxies API calls** to backend automatically
- **Changes auto-reload** on both frontend and backend
- **Database is SQLite** (`server/app.db`)
- **Migrations are in** `server/migrations/`

## API Quick Reference

```bash
# Check if backend is running
curl http://localhost:5555

# Check session (requires login)
curl http://localhost:5555/api/check_session -b cookies.txt

# Get tasks (requires login)
curl http://localhost:5555/api/tasks -b cookies.txt
```

## Project Structure

```
server/          # Flask backend
├── app.py       # Main application
├── models.py    # Database models
├── seed.py      # Demo data
└── .env         # Configuration

client/          # React frontend
├── src/
│   ├── App.js           # Main component
│   └── components/      # UI components
└── package.json         # Dependencies
```

## Success Indicators

✅ You see "Running on http://127.0.0.1:5555" in backend terminal  
✅ You see "webpack compiled successfully" in frontend terminal  
✅ Browser opens to http://localhost:3000  
✅ You can see the login page  
✅ You can login with demo credentials  
✅ Dashboard shows task statistics  

## Happy Coding! 🚀

You're all set! Start building amazing features or deploy to production.

For questions or issues, check the full documentation in [README.md](README.md).
