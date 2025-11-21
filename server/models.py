from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy.orm import validates
from sqlalchemy.ext.hybrid import hybrid_property
from sqlalchemy_serializer import SerializerMixin
import bcrypt
from datetime import datetime

# Naming convention for constraints
metadata = MetaData(naming_convention={
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
})

db = SQLAlchemy(metadata=metadata)

class User(db.Model, SerializerMixin):
    """User model with authentication"""
    __tablename__ = 'users'
    
    # Serialization rules
    serialize_rules = ('-_password_hash', '-tasks.user', '-categories.user')
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    _password_hash = db.Column(db.String(128), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    tasks = db.relationship('Task', back_populates='user', cascade='all, delete-orphan')
    categories = db.relationship('Category', back_populates='user', cascade='all, delete-orphan')
    
    @hybrid_property
    def password_hash(self):
        """Prevent password hash from being accessed"""
        raise AttributeError('Password hashes may not be viewed.')
    
    @password_hash.setter
    def password_hash(self, password):
        """Hash password before storing"""
        password_hash = bcrypt.hashpw(
            password.encode('utf-8'), 
            bcrypt.gensalt()
        )
        self._password_hash = password_hash.decode('utf-8')
    
    def authenticate(self, password):
        """Check if provided password matches hash"""
        return bcrypt.checkpw(
            password.encode('utf-8'),
            self._password_hash.encode('utf-8')
        )
    
    @validates('username')
    def validate_username(self, key, username):
        """Validate username"""
        if not username or len(username) < 3:
            raise ValueError('Username must be at least 3 characters long')
        return username
    
    @validates('email')
    def validate_email(self, key, email):
        """Validate email format"""
        if not email or '@' not in email:
            raise ValueError('Invalid email address')
        return email
    
    def __repr__(self):
        return f'<User {self.username}>'

class Category(db.Model, SerializerMixin):
    """Category model for organizing tasks"""
    __tablename__ = 'categories'
    
    # Serialization rules
    serialize_rules = ('-user.categories', '-tasks.category')
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    color = db.Column(db.String(7), default='#3B82F6')  # Hex color code
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', back_populates='categories')
    tasks = db.relationship('Task', back_populates='category')
    
    @validates('name')
    def validate_name(self, key, name):
        """Validate category name"""
        if not name or len(name) < 1:
            raise ValueError('Category name is required')
        return name
    
    @validates('color')
    def validate_color(self, key, color):
        """Validate color is hex format"""
        if not color.startswith('#') or len(color) != 7:
            raise ValueError('Color must be in hex format (#RRGGBB)')
        return color
    
    def __repr__(self):
        return f'<Category {self.name}>'

class Task(db.Model, SerializerMixin):
    """Task model with user ownership"""
    __tablename__ = 'tasks'
    
    # Serialization rules
    serialize_rules = ('-user.tasks', '-category.tasks')
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, default='')
    completed = db.Column(db.Boolean, default=False)
    due_date = db.Column(db.String(10))  # Format: YYYY-MM-DD
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    category_id = db.Column(db.Integer, db.ForeignKey('categories.id'))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    user = db.relationship('User', back_populates='tasks')
    category = db.relationship('Category', back_populates='tasks')
    
    @validates('title')
    def validate_title(self, key, title):
        """Validate task title"""
        if not title or len(title) < 1:
            raise ValueError('Task title is required')
        return title
    
    def __repr__(self):
        return f'<Task {self.title}>'
