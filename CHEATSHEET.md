# Cheat Sheet - Task Manager App

Quick reference for common commands and operations.

## 🚀 Starting the Application

### Quick Start (Both Servers)
```bash
./start-dev.sh
```

### Manual Start

**Backend:**
```bash
cd server
source venv/bin/activate
python app.py
```

**Frontend:**
```bash
cd client
npm start
```

## 🛠️ Development Commands

### Backend (Flask)

**Activate Virtual Environment:**
```bash
cd server
source venv/bin/activate  # Linux/Mac
# OR
venv\Scripts\activate     # Windows
```

**Database Migrations:**
```bash
# Create migration after model changes
flask db migrate -m "Description of changes"

# Apply migrations
flask db upgrade

# Rollback last migration
flask db downgrade

# View migration history
flask db history
```

**Seed Database:**
```bash
python seed.py
```

**Reset Database:**
```bash
rm app.db
rm -rf migrations
flask db init
flask db migrate -m "Initial migration"
flask db upgrade
python seed.py
```

**Install New Package:**
```bash
pip install package-name
pip freeze > requirements.txt
```

### Frontend (React)

**Start Development Server:**
```bash
npm start
```

**Build for Production:**
```bash
npm run build
```

**Install New Package:**
```bash
npm install package-name
```

**Update Dependencies:**
```bash
npm update
```

## 🔍 Testing & Debugging

### Check Backend Status
```bash
curl http://localhost:5555
# Should return: {"message": "Task Manager API"}
```

### Test Login
```bash
curl -X POST http://localhost:5555/api/login \
  -H "Content-Type: application/json" \
  -d '{"username":"demo","password":"password123"}' \
  -c cookies.txt
```

### Test Authenticated Endpoint
```bash
curl http://localhost:5555/api/tasks \
  -b cookies.txt
```

### View Backend Logs
- Just check the terminal where `python app.py` is running

### View Frontend Console
- Open browser DevTools: `F12` → Console tab

### Check Network Requests
- Open browser DevTools: `F12` → Network tab

## 📊 Database Commands

### Access Database (SQLite)
```bash
cd server
sqlite3 app.db
```

### Useful SQL Queries
```sql
-- View all tables
.tables

-- View all users
SELECT * FROM users;

-- View all tasks for user 1
SELECT * FROM tasks WHERE user_id = 1;

-- Count tasks by status
SELECT completed, COUNT(*) FROM tasks GROUP BY completed;

-- View tasks with category names
SELECT t.title, t.completed, c.name as category
FROM tasks t
LEFT JOIN categories c ON t.category_id = c.id;

-- Exit SQLite
.quit
```

## 🎨 Frontend Development

### Component Locations
```
client/src/components/
├── Navbar.js          # Navigation bar
├── Login.js           # Login page
├── Register.js        # Registration page
├── Dashboard.js       # Dashboard with stats
├── TaskList.js        # Task list view
├── TaskForm.js        # Task create/edit modal
├── Categories.js      # Category management
└── CategoryForm.js    # Category create/edit modal
```

### Adding New Route
```javascript
// In App.js
<Route
  path="/new-route"
  element={
    user ? <NewComponent user={user} /> : <Navigate to="/login" />
  }
/>
```

### Making API Calls
```javascript
// GET request
const response = await fetch('/api/endpoint', {
  credentials: 'include'
});

// POST request
const response = await fetch('/api/endpoint', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  credentials: 'include',
  body: JSON.stringify(data)
});
```

## 🔧 Backend Development

### Adding New Route
```python
# In app.py
class NewResource(Resource):
    def get(self):
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        # Your logic here
        return {'data': 'response'}, 200

# Register route
api.add_resource(NewResource, '/api/new-route')
```

### Adding Model Field
```python
# 1. Update model in models.py
class Task(db.Model):
    # Add new field
    priority = db.Column(db.String(10), default='medium')

# 2. Create migration
flask db migrate -m "Add priority to tasks"

# 3. Apply migration
flask db upgrade
```

## 🐛 Common Issues & Solutions

### Port Already in Use
```bash
# Find and kill process on port 5555
lsof -ti:5555 | xargs kill -9

# Find and kill process on port 3000
lsof -ti:3000 | xargs kill -9
```

### CORS Errors
```python
# Verify in app.py:
CORS(app, supports_credentials=True, origins=['http://localhost:3000'])

# Verify in React fetch calls:
fetch('/api/endpoint', { credentials: 'include' })
```

### Session Not Persisting
```python
# Check SECRET_KEY is set in .env
# Check credentials: 'include' in fetch calls
# Clear browser cookies and try again
```

### Module Not Found
```bash
# Backend
cd server
source venv/bin/activate
pip install -r requirements.txt

# Frontend
cd client
npm install
```

## 📦 Git Commands

### Initial Setup
```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin <your-repo-url>
git push -u origin main
```

### Regular Workflow
```bash
# Check status
git status

# Stage changes
git add .

# Commit with message
git commit -m "Add: description of changes"

# Push to remote
git push

# Pull latest changes
git pull
```

### View Commit History
```bash
git log --oneline
```

## 🔐 Security Checklist

- [ ] SECRET_KEY set in .env (not default)
- [ ] .env file in .gitignore
- [ ] Passwords hashed with bcrypt
- [ ] Session cookies HTTP-only
- [ ] CORS configured for specific origin
- [ ] All routes check user session
- [ ] Database queries filter by user_id
- [ ] Input validation on frontend and backend

## 📝 Quick Reference URLs

**Development:**
- Frontend: http://localhost:3000
- Backend: http://localhost:5555
- API Docs: See README.md

**Demo Credentials:**
- Username: demo
- Password: password123

## 🎯 Useful Code Snippets

### Create New User (Python Shell)
```python
from app import app, db
from models import User

with app.app_context():
    user = User(username='newuser', email='user@example.com')
    user.password_hash = 'password123'
    db.session.add(user)
    db.session.commit()
```

### Update All Tasks (Python Shell)
```python
from app import app, db
from models import Task

with app.app_context():
    tasks = Task.query.filter_by(completed=False).all()
    for task in tasks:
        task.completed = True
    db.session.commit()
```

### React useEffect Pattern
```javascript
useEffect(() => {
  const fetchData = async () => {
    try {
      const response = await fetch('/api/endpoint', {
        credentials: 'include'
      });
      if (response.ok) {
        const data = await response.json();
        setData(data);
      }
    } catch (error) {
      console.error('Error:', error);
    }
  };
  
  fetchData();
}, []); // Empty array = run once on mount
```

## 📱 Keyboard Shortcuts

**VS Code:**
- `Ctrl+Shift+P` - Command Palette
- `Ctrl+`` - Toggle Terminal
- `Ctrl+B` - Toggle Sidebar
- `Ctrl+/` - Toggle Comment

**Browser DevTools:**
- `F12` - Open DevTools
- `Ctrl+Shift+C` - Inspect Element
- `Ctrl+Shift+I` - Open DevTools
- `Ctrl+R` - Reload Page
- `Ctrl+Shift+R` - Hard Reload

## 💡 Pro Tips

1. **Keep both terminals open** - One for backend, one for frontend
2. **Use browser DevTools** - Network tab shows all API requests
3. **Check backend terminal** - Errors show up there first
4. **Test with demo user** - Don't need to register repeatedly
5. **Clear browser cache** - If CSS changes don't show
6. **Use .env for secrets** - Never commit passwords or keys
7. **Read error messages** - They usually tell you exactly what's wrong
8. **Git commit often** - Small, focused commits are better
9. **Test before pushing** - Make sure everything works
10. **Read the README** - Full documentation is there

## 🚨 Emergency Recovery

### Complete Reset
```bash
# 1. Stop all servers (Ctrl+C)

# 2. Reset backend
cd server
rm -rf venv app.db migrations __pycache__
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
flask db init
flask db migrate -m "Fresh start"
flask db upgrade
python seed.py

# 3. Reset frontend
cd ../client
rm -rf node_modules package-lock.json
npm install

# 4. Restart both servers
```

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [MDN Web Docs](https://developer.mozilla.org/)

---

**Need help?** Check README.md, ARCHITECTURE.md, or error messages!
