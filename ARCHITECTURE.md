# Application Architecture

## System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                         User's Browser                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │              React Frontend (Port 3000)                   │ │
│  ├───────────────────────────────────────────────────────────┤ │
│  │  Components:                                              │ │
│  │  • Login / Register                                       │ │
│  │  • Dashboard                                              │ │
│  │  • TaskList & TaskForm                                    │ │
│  │  • Categories & CategoryForm                              │ │
│  │  • Navbar                                                 │ │
│  └───────────────────────────────────────────────────────────┘ │
│                              │                                  │
│                              │ HTTP Requests                    │
│                              │ (Fetch API + Credentials)        │
│                              ▼                                  │
└─────────────────────────────────────────────────────────────────┘
                               │
                               │
┌──────────────────────────────┼──────────────────────────────────┐
│                              │                                  │
│  ┌───────────────────────────▼───────────────────────────────┐ │
│  │           Flask Backend (Port 5555)                       │ │
│  ├───────────────────────────────────────────────────────────┤ │
│  │  API Routes:                                              │ │
│  │  • POST   /api/register                                   │ │
│  │  • POST   /api/login                                      │ │
│  │  • DELETE /api/logout                                     │ │
│  │  • GET    /api/check_session                              │ │
│  │  • GET    /api/tasks                                      │ │
│  │  • POST   /api/tasks                                      │ │
│  │  • PATCH  /api/tasks/:id                                  │ │
│  │  • DELETE /api/tasks/:id                                  │ │
│  │  • GET    /api/categories                                 │ │
│  │  • POST   /api/categories                                 │ │
│  │  • PATCH  /api/categories/:id                             │ │
│  │  • DELETE /api/categories/:id                             │ │
│  └───────────────────────────────────────────────────────────┘ │
│                              │                                  │
│                              │ SQLAlchemy ORM                   │
│                              ▼                                  │
│  ┌───────────────────────────────────────────────────────────┐ │
│  │              SQLite Database (app.db)                     │ │
│  ├───────────────────────────────────────────────────────────┤ │
│  │  Tables:                                                  │ │
│  │  • users (id, username, email, password_hash)             │ │
│  │  • tasks (id, title, description, completed, user_id)     │ │
│  │  • categories (id, name, color, user_id)                  │ │
│  └───────────────────────────────────────────────────────────┘ │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## Data Flow

### Authentication Flow

```
┌──────────┐     Register/Login      ┌─────────┐
│  Client  │ ──────────────────────> │  Flask  │
│ (React)  │                         │   API   │
└──────────┘                         └─────────┘
     │                                    │
     │                                    │ Hash Password
     │                                    │ Create Session
     │                                    ▼
     │                              ┌──────────┐
     │    Session Cookie            │ Database │
     │ <─────────────────────────── │  (User)  │
     │                              └──────────┘
     │
     │     Subsequent Requests
     │     (with cookie)
     │ ───────────────────────────>
     │                              Check Session
     │    Protected Data            Return User Data
     │ <───────────────────────────
```

### Task CRUD Flow

```
User Action          React                 Flask API              Database
─────────────────────────────────────────────────────────────────────────
                                                                         
Create Task     →    TaskForm          →   POST /api/tasks    →   INSERT
                     formData              validate session       new task
                                           validate input         
                     ← Task object     ←   return task        ←   
                     update state                                 
                                                                  
Read Tasks      →    useEffect         →   GET /api/tasks     →   SELECT
                     fetch()               filter by user_id      WHERE user_id
                                                                  
                     ← Task array      ←   return tasks       ←   
                     setTasks()                                   
                                                                  
Update Task     →    TaskForm          →   PATCH /api/tasks/:id → UPDATE
                     formData              verify ownership       SET fields
                                           update fields          WHERE id
                     ← Updated task    ←   return task        ←   
                     update state                                 
                                                                  
Delete Task     →    onClick           →   DELETE /api/tasks/:id → DELETE
                     confirm()             verify ownership       WHERE id
                                                                  
                     ← 204 No Content  ←   success            ←   
                     remove from state                            
```

## Database Schema

```
┌─────────────────────────────────────────────────────────────────┐
│                            USERS                                │
├─────────────────────────────────────────────────────────────────┤
│ PK │ id              │ INTEGER                                  │
│    │ username        │ VARCHAR(80)  │ UNIQUE, NOT NULL          │
│    │ email           │ VARCHAR(120) │ UNIQUE, NOT NULL          │
│    │ _password_hash  │ VARCHAR(128) │ NOT NULL                  │
│    │ created_at      │ DATETIME                                 │
└─────────────────────────────────────────────────────────────────┘
                          │
                          │ 1:M
                          │
        ┌─────────────────┴─────────────────┐
        │                                   │
        ▼                                   ▼
┌──────────────────────────────┐   ┌──────────────────────────────┐
│        CATEGORIES            │   │           TASKS              │
├──────────────────────────────┤   ├──────────────────────────────┤
│ PK │ id        │ INTEGER     │   │ PK │ id        │ INTEGER     │
│    │ name      │ VARCHAR(50) │   │    │ title     │ VARCHAR(200)│
│    │ color     │ VARCHAR(7)  │   │    │ description│ TEXT        │
│ FK │ user_id   │ INTEGER     │   │    │ completed │ BOOLEAN     │
│    │ created_at│ DATETIME    │   │    │ due_date  │ VARCHAR(10) │
└──────────────────────────────┘   │ FK │ user_id   │ INTEGER     │
          │                        │ FK │ category_id│ INTEGER     │
          │                        │    │ created_at│ DATETIME    │
          │                        │    │ updated_at│ DATETIME    │
          │                        └──────────────────────────────┘
          │                                 │
          │                                 │
          └─────────────────────────────────┘
                      1:M
              (optional relationship)
```

## Component Hierarchy

```
App
├── Navbar
│   ├── Logo (Link to /)
│   ├── Navigation Links
│   └── User Info & Logout
│
├── Routes
│   ├── / → Redirect to /dashboard or /login
│   │
│   ├── /login → Login
│   │   ├── Login Form
│   │   ├── Link to Register
│   │   └── Demo Credentials
│   │
│   ├── /register → Register
│   │   ├── Registration Form
│   │   └── Link to Login
│   │
│   ├── /dashboard → Dashboard (Protected)
│   │   ├── Welcome Header
│   │   ├── Statistics Cards
│   │   │   ├── Total Tasks
│   │   │   ├── Completed Tasks
│   │   │   ├── Pending Tasks
│   │   │   └── Categories
│   │   └── Recent Tasks List
│   │
│   ├── /tasks → TaskList (Protected)
│   │   ├── Header with "New Task" Button
│   │   ├── Filter Buttons (All/Pending/Completed)
│   │   ├── TaskForm (Modal - shown when creating/editing)
│   │   │   ├── Title Input
│   │   │   ├── Description Textarea
│   │   │   ├── Due Date Picker
│   │   │   ├── Category Select
│   │   │   └── Completed Checkbox
│   │   └── Task Cards Grid
│   │       ├── Checkbox (Toggle Complete)
│   │       ├── Title & Description
│   │       ├── Category Badge
│   │       ├── Due Date
│   │       └── Edit/Delete Buttons
│   │
│   └── /categories → Categories (Protected)
│       ├── Header with "New Category" Button
│       ├── CategoryForm (Modal - shown when creating/editing)
│       │   ├── Name Input
│       │   ├── Color Picker
│       │   └── Preview
│       └── Category Cards Grid
│           ├── Color Indicator
│           ├── Category Name
│           ├── Task Count
│           └── Edit/Delete Buttons
```

## Security Layers

```
┌─────────────────────────────────────────────────────────────────┐
│                        Security Layers                          │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Layer 1: Frontend Route Protection                            │
│  ────────────────────────────────────────────────────────────  │
│  • Check user state before rendering protected routes          │
│  • Redirect to /login if not authenticated                     │
│  • Hide navigation items based on auth state                   │
│                                                                 │
│  Layer 2: Session Management                                   │
│  ────────────────────────────────────────────────────────────  │
│  • HTTP-only cookies prevent XSS attacks                       │
│  • SameSite=Lax prevents CSRF attacks                          │
│  • Secure flag in production (HTTPS only)                      │
│  • Session ID is cryptographically random                      │
│                                                                 │
│  Layer 3: Password Security                                    │
│  ────────────────────────────────────────────────────────────  │
│  • Bcrypt hashing with automatic salt                          │
│  • Never store plain text passwords                            │
│  • Password complexity validation                              │
│  • Passwords never sent in responses                           │
│                                                                 │
│  Layer 4: Backend Authorization                                │
│  ────────────────────────────────────────────────────────────  │
│  • Every protected route checks session                        │
│  • Database queries filtered by user_id                        │
│  • Ownership verification before updates/deletes               │
│  • 401 Unauthorized for invalid sessions                       │
│                                                                 │
│  Layer 5: Input Validation                                     │
│  ────────────────────────────────────────────────────────────  │
│  • Frontend: HTML5 validation, type checking                   │
│  • Backend: SQLAlchemy validators                              │
│  • Sanitization of user inputs                                 │
│  • Error messages without sensitive info                       │
│                                                                 │
│  Layer 6: CORS Configuration                                   │
│  ────────────────────────────────────────────────────────────  │
│  • Specific origin (http://localhost:3000)                     │
│  • Credentials support enabled                                 │
│  • Proper preflight handling                                   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

## State Management Flow

```
React Component State Flow:
───────────────────────────────

App Component (Top Level)
│
├─ user (object | null)
│  ├─ Updated on: login, register, checkSession
│  └─ Cleared on: logout
│
├─ loading (boolean)
│  ├─ true: During session check
│  └─ false: After session check
│
│
TaskList Component
│
├─ tasks (array)
│  ├─ Fetched on: mount
│  └─ Updated on: create, update, delete
│
├─ categories (array)
│  └─ Fetched for: category select dropdown
│
├─ showForm (boolean)
│  └─ Toggles TaskForm modal
│
├─ editingTask (object | null)
│  └─ Passed to TaskForm for editing
│
└─ filter (string: 'all' | 'pending' | 'completed')
   └─ Determines which tasks to display


Categories Component
│
├─ categories (array)
│  ├─ Fetched on: mount
│  └─ Updated on: create, update, delete
│
├─ showForm (boolean)
│  └─ Toggles CategoryForm modal
│
└─ editingCategory (object | null)
   └─ Passed to CategoryForm for editing
```

## Technology Stack Visualization

```
┌───────────────────────────────────────────────────────────────┐
│                     Frontend Stack                            │
├───────────────────────────────────────────────────────────────┤
│  React 18.2.0          │ UI Library                           │
│  React Router 6.20.0   │ Client-side Routing                  │
│  Fetch API             │ HTTP Requests                        │
│  CSS3                  │ Styling (Grid, Flexbox, Animations) │
└───────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────┐
│                     Backend Stack                             │
├───────────────────────────────────────────────────────────────┤
│  Flask 3.0.0           │ Web Framework                        │
│  Flask-SQLAlchemy      │ ORM                                  │
│  Flask-Migrate         │ Database Migrations                  │
│  Flask-RESTful         │ RESTful API                          │
│  Flask-CORS            │ Cross-Origin Support                 │
│  bcrypt                │ Password Hashing                     │
│  SQLite                │ Database (Dev) / PostgreSQL (Prod)   │
└───────────────────────────────────────────────────────────────┘

┌───────────────────────────────────────────────────────────────┐
│                    Development Tools                          │
├───────────────────────────────────────────────────────────────┤
│  python-dotenv         │ Environment Variables                │
│  Alembic               │ Migration Management                 │
│  Git                   │ Version Control                      │
│  npm                   │ Package Management                   │
└───────────────────────────────────────────────────────────────┘
```

This architecture provides:
✅ Clear separation of concerns
✅ Secure authentication and authorization
✅ RESTful API design
✅ Scalable component structure
✅ Maintainable codebase
✅ Production-ready security
