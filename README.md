# Task Manager - Full-Stack Application with Authentication

A modern, full-featured task management application built with Flask (backend) and React (frontend), featuring secure user authentication and complete CRUD operations.

## 🌟 Features

### Authentication & Security
- ✅ Secure user registration and login with bcrypt password hashing
- ✅ Session-based authentication using Flask sessions
- ✅ Protected routes - users can only access and modify their own data
- ✅ Automatic session management and logout functionality

### Task Management
- ✅ Create, read, update, and delete tasks
- ✅ Mark tasks as completed/incomplete
- ✅ Add descriptions and due dates to tasks
- ✅ Filter tasks by status (all, pending, completed)
- ✅ Organize tasks with custom categories

### Category System
- ✅ Create custom categories with color coding
- ✅ Assign tasks to categories for better organization
- ✅ Full CRUD operations on categories
- ✅ Visual color indicators for easy identification

### User Experience
- ✅ Clean, responsive, and intuitive UI
- ✅ Real-time updates without page refresh
- ✅ Dashboard with task statistics and overview
- ✅ Mobile-friendly design
- ✅ Loading states and error handling

## 🛠️ Tech Stack

### Backend
- **Flask** - Python web framework
- **Flask-SQLAlchemy** - ORM for database management
- **Flask-Migrate** - Database migrations
- **Flask-RESTful** - RESTful API routes
- **Flask-CORS** - Cross-Origin Resource Sharing
- **bcrypt** - Password hashing
- **SQLite** - Database (easily upgradeable to PostgreSQL)

### Frontend
- **React** - UI library
- **React Router** - Client-side routing
- **CSS3** - Custom styling with gradients and animations
- **Fetch API** - HTTP requests to backend

## 📁 Project Structure

```
Full-Stack-Application-with-Auth/
├── client/                          # React frontend
│   ├── public/
│   │   └── index.html              # HTML template
│   ├── src/
│   │   ├── components/
│   │   │   ├── Navbar.js           # Navigation component
│   │   │   ├── Login.js            # Login page
│   │   │   ├── Register.js         # Registration page
│   │   │   ├── Dashboard.js        # Dashboard with stats
│   │   │   ├── TaskList.js         # Task list view
│   │   │   ├── TaskForm.js         # Task create/edit form
│   │   │   ├── Categories.js       # Category management
│   │   │   └── CategoryForm.js     # Category create/edit form
│   │   ├── App.js                  # Main app component
│   │   ├── App.css                 # Global styles
│   │   └── index.js                # React entry point
│   └── package.json                # Frontend dependencies
│
├── server/                          # Flask backend
│   ├── app.py                      # Main Flask application
│   ├── models.py                   # Database models
│   ├── config.py                   # Configuration settings
│   ├── seed.py                     # Database seeding script
│   ├── requirements.txt            # Python dependencies
│   └── .env.example                # Environment variables template
│
├── .gitignore                      # Git ignore rules
└── README.md                       # This file
```

## 🚀 Setup Instructions

### Prerequisites
- Python 3.8+
- Node.js 14+
- npm or yarn

### Backend Setup

1. **Navigate to the server directory:**
   ```bash
   cd server
   ```

2. **Create a virtual environment:**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env and set your SECRET_KEY
   ```

5. **Initialize the database:**
   ```bash
   flask db init
   flask db migrate -m "Initial migration"
   flask db upgrade
   ```

6. **Seed the database (optional):**
   ```bash
   python seed.py
   ```
   This creates a demo user:
   - Username: `demo`
   - Password: `password123`

7. **Run the Flask server:**
   ```bash
   python app.py
   ```
   Server runs on `http://localhost:5555`

### Frontend Setup

1. **Navigate to the client directory:**
   ```bash
   cd client
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Start the React development server:**
   ```bash
   npm start
   ```
   App runs on `http://localhost:3000`

## 📚 API Documentation

### Authentication Routes

#### Register User
```http
POST /api/register
Content-Type: application/json

{
  "username": "string",
  "email": "string",
  "password": "string"
}

Response: 201 Created
{
  "id": 1,
  "username": "string",
  "email": "string",
  "created_at": "timestamp"
}
```

#### Login
```http
POST /api/login
Content-Type: application/json

{
  "username": "string",
  "password": "string"
}

Response: 200 OK
{
  "id": 1,
  "username": "string",
  "email": "string"
}
```

#### Logout
```http
DELETE /api/logout

Response: 204 No Content
```

#### Check Session
```http
GET /api/check_session

Response: 200 OK
{
  "id": 1,
  "username": "string",
  "email": "string"
}
```

### Task Routes

#### Get All User Tasks
```http
GET /api/tasks

Response: 200 OK
[
  {
    "id": 1,
    "title": "string",
    "description": "string",
    "completed": false,
    "due_date": "YYYY-MM-DD",
    "category_id": 1,
    "user_id": 1,
    "created_at": "timestamp",
    "updated_at": "timestamp"
  }
]
```

#### Create Task
```http
POST /api/tasks
Content-Type: application/json

{
  "title": "string",
  "description": "string",
  "completed": false,
  "due_date": "YYYY-MM-DD",
  "category_id": 1
}

Response: 201 Created
```

#### Get Single Task
```http
GET /api/tasks/:id

Response: 200 OK
```

#### Update Task
```http
PATCH /api/tasks/:id
Content-Type: application/json

{
  "title": "string",
  "completed": true
}

Response: 200 OK
```

#### Delete Task
```http
DELETE /api/tasks/:id

Response: 204 No Content
```

### Category Routes

#### Get All User Categories
```http
GET /api/categories

Response: 200 OK
[
  {
    "id": 1,
    "name": "string",
    "color": "#3B82F6",
    "user_id": 1,
    "created_at": "timestamp"
  }
]
```

#### Create Category
```http
POST /api/categories
Content-Type: application/json

{
  "name": "string",
  "color": "#3B82F6"
}

Response: 201 Created
```

#### Update Category
```http
PATCH /api/categories/:id

Response: 200 OK
```

#### Delete Category
```http
DELETE /api/categories/:id

Response: 204 No Content
```

## 🔒 Security Features

1. **Password Security:**
   - Passwords are hashed using bcrypt with salt
   - Never stored or transmitted in plain text
   - Minimum length validation

2. **Session Management:**
   - HTTP-only cookies prevent XSS attacks
   - SameSite cookie attribute for CSRF protection
   - Secure session configuration

3. **Authorization:**
   - All protected routes check for active session
   - Users can only access their own data
   - Database queries filtered by user_id

4. **Input Validation:**
   - Server-side validation on all inputs
   - SQLAlchemy model validators
   - Client-side form validation

## 🎨 Design Features

- Modern gradient backgrounds
- Smooth animations and transitions
- Card-based layout for content organization
- Color-coded categories
- Responsive grid layouts
- Mobile-first design approach
- Loading states and error handling
- Intuitive navigation

## 🧪 Testing the Application

1. **Register a new account** or use the demo credentials:
   - Username: `demo`
   - Password: `password123`

2. **Create categories** for organizing tasks (e.g., Work, Personal, Shopping)

3. **Create tasks** and assign them to categories

4. **Mark tasks as complete** by clicking the checkbox

5. **Filter tasks** by status (All, Pending, Completed)

6. **Edit or delete** tasks and categories

7. **View your dashboard** for an overview of your tasks

## 📝 Development Notes

### Adding New Features

1. **Backend:**
   - Add new models in `models.py`
   - Create routes in `app.py` using Flask-RESTful
   - Run migrations: `flask db migrate -m "description"` then `flask db upgrade`

2. **Frontend:**
   - Create new components in `client/src/components/`
   - Add routes in `App.js`
   - Style with corresponding CSS files

### Database Migrations

```bash
# Create a migration
flask db migrate -m "Description of changes"

# Apply migration
flask db upgrade

# Rollback migration
flask db downgrade
```

### Production Deployment

For production deployment:

1. **Update environment variables:**
   - Set a strong `SECRET_KEY`
   - Use PostgreSQL instead of SQLite
   - Update `DATABASE_URI` in `.env`

2. **Build React app:**
   ```bash
   cd client
   npm run build
   ```

3. **Configure Flask to serve React build:**
   - Modify `app.py` to serve static files from `client/build`

4. **Use a production WSGI server:**
   - Install gunicorn: `pip install gunicorn`
   - Run: `gunicorn -w 4 -b 0.0.0.0:5555 app:app`

## 🐛 Troubleshooting

**Issue:** CORS errors
- **Solution:** Ensure Flask-CORS is configured correctly and the React proxy is set in `package.json`

**Issue:** Session not persisting
- **Solution:** Check that `credentials: 'include'` is set in all fetch requests

**Issue:** Database errors
- **Solution:** Delete `app.db` and migrations folder, then re-run `flask db init`, `migrate`, and `upgrade`

**Issue:** Port already in use
- **Solution:** Kill the process using the port or change the port in configuration

## 📄 License

This project is open source and available under the MIT License.

## 👨‍💻 Author

Built as a capstone project demonstrating full-stack development skills with Flask and React.

## 🙏 Acknowledgments

- Flask documentation
- React documentation
- SQLAlchemy documentation
- Bcrypt for secure password hashing