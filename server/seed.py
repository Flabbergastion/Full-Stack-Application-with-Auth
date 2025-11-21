#!/usr/bin/env python3

from app import app, db
from models import User, Task, Category
from datetime import datetime, timedelta

def seed_database():
    """Seed the database with sample data"""
    
    with app.app_context():
        # Clear existing data
        print("Clearing database...")
        Task.query.delete()
        Category.query.delete()
        User.query.delete()
        db.session.commit()
        
        # Create sample users
        print("Creating users...")
        user1 = User(username='demo', email='demo@example.com')
        user1.password_hash = 'password123'
        
        user2 = User(username='alice', email='alice@example.com')
        user2.password_hash = 'password123'
        
        db.session.add_all([user1, user2])
        db.session.commit()
        
        # Create categories for user1
        print("Creating categories...")
        work = Category(name='Work', color='#EF4444', user_id=user1.id)
        personal = Category(name='Personal', color='#10B981', user_id=user1.id)
        shopping = Category(name='Shopping', color='#F59E0B', user_id=user1.id)
        
        db.session.add_all([work, personal, shopping])
        db.session.commit()
        
        # Create tasks for user1
        print("Creating tasks...")
        today = datetime.now().date()
        
        tasks = [
            Task(
                title='Complete project proposal',
                description='Write and submit the Q4 project proposal',
                completed=False,
                due_date=str(today + timedelta(days=3)),
                user_id=user1.id,
                category_id=work.id
            ),
            Task(
                title='Review pull requests',
                description='Review pending PRs on GitHub',
                completed=True,
                due_date=str(today),
                user_id=user1.id,
                category_id=work.id
            ),
            Task(
                title='Buy groceries',
                description='Milk, eggs, bread, vegetables',
                completed=False,
                due_date=str(today + timedelta(days=1)),
                user_id=user1.id,
                category_id=shopping.id
            ),
            Task(
                title='Schedule dentist appointment',
                description='Call and book a checkup',
                completed=False,
                user_id=user1.id,
                category_id=personal.id
            ),
            Task(
                title='Update resume',
                description='Add recent projects and skills',
                completed=False,
                due_date=str(today + timedelta(days=7)),
                user_id=user1.id,
                category_id=work.id
            ),
        ]
        
        db.session.add_all(tasks)
        db.session.commit()
        
        print("✅ Database seeded successfully!")
        print(f"Created {User.query.count()} users")
        print(f"Created {Category.query.count()} categories")
        print(f"Created {Task.query.count()} tasks")
        print("\nDemo credentials:")
        print("Username: demo")
        print("Password: password123")

if __name__ == '__main__':
    seed_database()
