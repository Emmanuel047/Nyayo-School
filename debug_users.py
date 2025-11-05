from app import app, db, User
from werkzeug.security import check_password_hash

with app.app_context():
    print("=== DEBUGGING USER CREDENTIALS ===")
    
    # Check all users in the database
    users = User.query.all()
    print(f"Total users in database: {len(users)}")
    
    for user in users:
        print(f"\nUser: {user.username}")
        print(f"Role: {user.role}")
        print(f"Name: {user.name}")
        print(f"Password hash: {user.password}")
        
        # Test the passwords
        test_passwords = ['admin123', 'teacher123', 'student123']
        for pwd in test_passwords:
            if check_password_hash(user.password, pwd):
                print(f"✅ Password matches: {pwd}")
            else:
                print(f"❌ Password doesn't match: {pwd}")

    print("\n=== TESTING LOGIN CREDENTIALS ===")
    test_credentials = [
        ('admin', 'admin123', 'admin'),
        ('teacher1', 'teacher123', 'teacher'),
        ('student1', 'student123', 'student')
    ]
    
    for username, password, role in test_credentials:
        user = User.query.filter_by(username=username, role=role).first()
        if user:
            if check_password_hash(user.password, password):
                print(f"✅ {username}/{role}: LOGIN SUCCESS")
            else:
                print(f"❌ {username}/{role}: PASSWORD MISMATCH")
        else:
            print(f"❌ {username}/{role}: USER NOT FOUND")