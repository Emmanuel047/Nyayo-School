import os
from app import app, db, User, Student, Teacher, Subject, Class
from werkzeug.security import generate_password_hash

# Remove existing database
if os.path.exists('nyayo_school.db'):
    os.remove('nyayo_school.db')
    print("🗑️ Old database removed")

with app.app_context():
    # Create all tables
    db.create_all()
    print("✅ Database tables created")
    
    # Create users with proper password hashing
    users_data = [
        {
            'username': 'admin',
            'password': 'admin123',
            'role': 'admin',
            'name': 'System Administrator',
            'email': 'admin@nyayoschool.sc.ke'
        },
        {
            'username': 'teacher1', 
            'password': 'teacher123',
            'role': 'teacher',
            'name': 'John Teacher',
            'email': 'teacher@nyayoschool.sc.ke'
        },
        {
            'username': 'student1',
            'password': 'student123', 
            'role': 'student',
            'name': 'Jane Student',
            'email': 'student@nyayoschool.sc.ke'
        }
    ]
    
    for user_data in users_data:
        user = User(
            username=user_data['username'],
            password=generate_password_hash(user_data['password']),
            role=user_data['role'],
            name=user_data['name'],
            email=user_data['email']
        )
        db.session.add(user)
        print(f"✅ Created user: {user_data['username']} with password: {user_data['password']}")
    
    # Create sample data
    subjects = [
        {'name': 'Mathematics', 'code': 'MATH'},
        {'name': 'English', 'code': 'ENG'},
        {'name': 'Kiswahili', 'code': 'KISW'},
        {'name': 'Science', 'code': 'SCI'}
    ]
    
    for subject in subjects:
        sub = Subject(name=subject['name'], code=subject['code'])
        db.session.add(sub)
    
    classes_data = [
        {'name': 'Form 1 East', 'form': '1', 'stream': 'East'},
        {'name': 'Form 1 West', 'form': '1', 'stream': 'West'},
        {'name': 'Form 2 East', 'form': '2', 'stream': 'East'},
        {'name': 'Form 2 West', 'form': '2', 'stream': 'West'}
    ]
    
    for class_data in classes_data:
        cls = Class(**class_data)
        db.session.add(cls)
    
    # Commit everything
    db.session.commit()
    print("✅ All sample data created successfully!")
    
    # Verify users
    print("\n🔍 Verifying users:")
    for user in User.query.all():
        print(f"   👤 {user.username} ({user.role}) - {user.email}")