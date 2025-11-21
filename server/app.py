#!/usr/bin/env python3

from flask import Flask, request, session, jsonify
from flask_cors import CORS
from flask_migrate import Migrate
from flask_restful import Resource, Api
from models import db, User, Task, Category
from datetime import datetime
import os

# Initialize Flask app
app = Flask(__name__)

# Configuration
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URI', 'sqlite:///app.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-secret-key-change-in-production')
app.config['SESSION_COOKIE_HTTPONLY'] = True
app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'

# Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)
CORS(app, supports_credentials=True, origins=['http://localhost:3000'])
api = Api(app)

# Authentication Routes
class Register(Resource):
    def post(self):
        """Register a new user"""
        try:
            data = request.get_json()
            
            # Validate required fields
            if not data.get('username') or not data.get('email') or not data.get('password'):
                return {'error': 'Username, email, and password are required'}, 400
            
            # Check if user already exists
            if User.query.filter_by(username=data['username']).first():
                return {'error': 'Username already exists'}, 400
            
            if User.query.filter_by(email=data['email']).first():
                return {'error': 'Email already exists'}, 400
            
            # Create new user
            new_user = User(
                username=data['username'],
                email=data['email']
            )
            new_user.password_hash = data['password']  # Uses the password setter
            
            db.session.add(new_user)
            db.session.commit()
            
            # Log user in automatically
            session['user_id'] = new_user.id
            
            return new_user.to_dict(), 201
        
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500

class Login(Resource):
    def post(self):
        """Login user"""
        try:
            data = request.get_json()
            
            if not data.get('username') or not data.get('password'):
                return {'error': 'Username and password are required'}, 400
            
            user = User.query.filter_by(username=data['username']).first()
            
            if user and user.authenticate(data['password']):
                session['user_id'] = user.id
                return user.to_dict(), 200
            
            return {'error': 'Invalid username or password'}, 401
        
        except Exception as e:
            return {'error': str(e)}, 500

class Logout(Resource):
    def delete(self):
        """Logout user"""
        if session.get('user_id'):
            session.pop('user_id')
            return {}, 204
        return {'error': 'Not logged in'}, 401

class CheckSession(Resource):
    def get(self):
        """Check if user is logged in"""
        user_id = session.get('user_id')
        if user_id:
            user = User.query.filter_by(id=user_id).first()
            if user:
                return user.to_dict(), 200
        return {'error': 'Unauthorized'}, 401

# Task Routes
class Tasks(Resource):
    def get(self):
        """Get all tasks for logged-in user"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        tasks = Task.query.filter_by(user_id=user_id).all()
        return [task.to_dict() for task in tasks], 200
    
    def post(self):
        """Create a new task"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        try:
            data = request.get_json()
            
            if not data.get('title'):
                return {'error': 'Title is required'}, 400
            
            # Validate category if provided
            category_id = data.get('category_id')
            if category_id:
                category = Category.query.filter_by(id=category_id, user_id=user_id).first()
                if not category:
                    return {'error': 'Category not found or unauthorized'}, 404
            
            new_task = Task(
                title=data['title'],
                description=data.get('description', ''),
                completed=data.get('completed', False),
                user_id=user_id,
                category_id=category_id,
                due_date=data.get('due_date')
            )
            
            db.session.add(new_task)
            db.session.commit()
            
            return new_task.to_dict(), 201
        
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500

class TaskById(Resource):
    def get(self, id):
        """Get a specific task"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        task = Task.query.filter_by(id=id, user_id=user_id).first()
        if not task:
            return {'error': 'Task not found'}, 404
        
        return task.to_dict(), 200
    
    def patch(self, id):
        """Update a task"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        task = Task.query.filter_by(id=id, user_id=user_id).first()
        if not task:
            return {'error': 'Task not found'}, 404
        
        try:
            data = request.get_json()
            
            # Validate category if being updated
            if 'category_id' in data and data['category_id']:
                category = Category.query.filter_by(id=data['category_id'], user_id=user_id).first()
                if not category:
                    return {'error': 'Category not found or unauthorized'}, 404
            
            # Update fields
            for key in ['title', 'description', 'completed', 'category_id', 'due_date']:
                if key in data:
                    setattr(task, key, data[key])
            
            db.session.commit()
            return task.to_dict(), 200
        
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500
    
    def delete(self, id):
        """Delete a task"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        task = Task.query.filter_by(id=id, user_id=user_id).first()
        if not task:
            return {'error': 'Task not found'}, 404
        
        try:
            db.session.delete(task)
            db.session.commit()
            return {}, 204
        
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500

# Category Routes
class Categories(Resource):
    def get(self):
        """Get all categories for logged-in user"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        categories = Category.query.filter_by(user_id=user_id).all()
        return [category.to_dict() for category in categories], 200
    
    def post(self):
        """Create a new category"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        try:
            data = request.get_json()
            
            if not data.get('name'):
                return {'error': 'Name is required'}, 400
            
            new_category = Category(
                name=data['name'],
                color=data.get('color', '#3B82F6'),
                user_id=user_id
            )
            
            db.session.add(new_category)
            db.session.commit()
            
            return new_category.to_dict(), 201
        
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500

class CategoryById(Resource):
    def get(self, id):
        """Get a specific category"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        category = Category.query.filter_by(id=id, user_id=user_id).first()
        if not category:
            return {'error': 'Category not found'}, 404
        
        return category.to_dict(), 200
    
    def patch(self, id):
        """Update a category"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        category = Category.query.filter_by(id=id, user_id=user_id).first()
        if not category:
            return {'error': 'Category not found'}, 404
        
        try:
            data = request.get_json()
            
            for key in ['name', 'color']:
                if key in data:
                    setattr(category, key, data[key])
            
            db.session.commit()
            return category.to_dict(), 200
        
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500
    
    def delete(self, id):
        """Delete a category"""
        user_id = session.get('user_id')
        if not user_id:
            return {'error': 'Unauthorized'}, 401
        
        category = Category.query.filter_by(id=id, user_id=user_id).first()
        if not category:
            return {'error': 'Category not found'}, 404
        
        try:
            # Set category_id to None for all tasks in this category
            for task in category.tasks:
                task.category_id = None
            
            db.session.delete(category)
            db.session.commit()
            return {}, 204
        
        except Exception as e:
            db.session.rollback()
            return {'error': str(e)}, 500

# Register API routes
api.add_resource(Register, '/api/register')
api.add_resource(Login, '/api/login')
api.add_resource(Logout, '/api/logout')
api.add_resource(CheckSession, '/api/check_session')
api.add_resource(Tasks, '/api/tasks')
api.add_resource(TaskById, '/api/tasks/<int:id>')
api.add_resource(Categories, '/api/categories')
api.add_resource(CategoryById, '/api/categories/<int:id>')

@app.route('/')
def index():
    return {'message': 'Task Manager API'}, 200

if __name__ == '__main__':
    app.run(port=5555, debug=True)
