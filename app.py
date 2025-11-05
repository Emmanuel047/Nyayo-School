from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
import os
from datetime import datetime

# Get the directory where this script is located
basedir = os.path.abspath(os.path.dirname(__file__))

app = Flask(__name__)
app.config['SECRET_KEY'] = 'nyayo-school-secret-key-2023'
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{os.path.join(basedir, "nyayo_school.db")}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy
db = SQLAlchemy(app)

print(f"Database will be created at: {os.path.join(basedir, 'nyayo_school.db')}")

# Database Models
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    admission_no = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    class_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Teacher(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    teacher_id = db.Column(db.String(20), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Subject(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    code = db.Column(db.String(10), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Class(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), nullable=False)
    form = db.Column(db.String(10), nullable=False)
    stream = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Mark(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey('student.id'), nullable=False)
    subject_id = db.Column(db.Integer, db.ForeignKey('subject.id'), nullable=False)
    exam_type = db.Column(db.String(20), nullable=False)
    marks = db.Column(db.Integer, nullable=False)
    grade = db.Column(db.String(5), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # datbase Relationships
    student = db.relationship('Student', backref='marks')
    subject = db.relationship('Subject', backref='marks')

# Initialize database function
def init_db():
    """Initialize the database with required tables"""
    try:
        print("Creating database tables...")
        db.create_all()
        print("Database tables created successfully!")
        return True
    except Exception as e:
        print(f"Error creating database tables: {str(e)}")
        return False

def create_sample_data():
    """Create sample data for testing"""
    try:
        print("Checking for existing data...")
        
        # Only create sample data if no users exist
        if User.query.first() is None:
            print("Creating sample data...")
            
            # Create admin user
            admin = User(
                username='admin',
                password=generate_password_hash('admin123'),
                role='admin',
                name='System Administrator',
                email='admin@nyayoschool.sc.ke'
            )
            db.session.add(admin)

            # sample teacher user
            teacher = User(
                username='teacher1',
                password=generate_password_hash('teacher123'),
                role='teacher',
                name='John Teacher',
                email='teacher@nyayoschool.sc.ke'
            )
            db.session.add(teacher)
            
            # Create sample student user
            student = User(
                username='student1',
                password=generate_password_hash('student123'),
                role='student',
                name='Jane Student',
                email='student@nyayoschool.sc.ke'
            )
            db.session.add(student)
            
            # Create sample subjects
            subjects = [
                {'name': 'Mathematics', 'code': 'MATH'},
                {'name': 'English', 'code': 'ENG'},
                {'name': 'Kiswahili', 'code': 'KISW'},
                {'name': 'Science', 'code': 'SCI'},
                {'name': 'History', 'code': 'HIST'},
                {'name': 'Geography', 'code': 'GEOG'},
                {'name': 'Physics', 'code': 'PHY'},
                {'name': 'Chemistry', 'code': 'CHEM'},
                {'name': 'Biology', 'code': 'BIO'},
                {'name': 'Business Studies', 'code': 'BUS'}
            ]
            for subject in subjects:
                # Check if subject already exists
                existing_subject = Subject.query.filter_by(code=subject['code']).first()
                if not existing_subject:
                    sub = Subject(name=subject['name'], code=subject['code'])
                    db.session.add(sub)
            
            # Create sample classes
            classes_data = [
                {'name': 'Form 1 East', 'form': '1', 'stream': 'East'},
                {'name': 'Form 1 West', 'form': '1', 'stream': 'West'},
                {'name': 'Form 2 East', 'form': '2', 'stream': 'East'},
                {'name': 'Form 2 West', 'form': '2', 'stream': 'West'},
                {'name': 'Form 3 East', 'form': '3', 'stream': 'East'},
                {'name': 'Form 3 West', 'form': '3', 'stream': 'West'},
                {'name': 'Form 4 East', 'form': '4', 'stream': 'East'},
                {'name': 'Form 4 West', 'form': '4', 'stream': 'West'}
            ]
            for class_data in classes_data:
                # Check if class already exists
                existing_class = Class.query.filter_by(name=class_data['name']).first()
                if not existing_class:
                    cls = Class(
                        name=class_data['name'],
                        form=class_data['form'],
                        stream=class_data['stream']
                    )
                    db.session.add(cls)
            
            # Create sample students
            sample_students = [
                {'admission_no': 'NS001', 'name': 'John kimani', 'class_name': 'Form 4 East', 'email': 'john.kimani@nyayoschool.sc.ke'},
                {'admission_no': 'NS002', 'name': 'Jane otieno', 'class_name': 'Form 3 West', 'email': 'jane.otieno @nyayoschool.sc.ke'},
                {'admission_no': 'NS003', 'name': 'Mike njeri', 'class_name': 'Form 2 East', 'email': 'mike.njeri@nyayoschool.sc.ke'},
                {'admission_no': 'NS004', 'name': 'Sarah njeru', 'class_name': 'Form 1 West', 'email': 'sarah.njeru@nyayoschool.sc.ke'},
                {'admission_no': 'NS005', 'name': 'David mutuku', 'class_name': 'Form 4 East', 'email': 'david.mutuku@nyayoschool.sc.ke'},
                {'admission_no': 'NS006', 'name': 'Emily achieng', 'class_name': 'Form 3 West', 'email': 'emily.achieng@nyayoschool.sc.ke'}
            ]
            for student_data in sample_students:
                # Check if student already exists
                existing_student = Student.query.filter_by(admission_no=student_data['admission_no']).first()
                if not existing_student:
                    student = Student(
                        admission_no=student_data['admission_no'],
                        name=student_data['name'],
                        class_name=student_data['class_name'],
                        email=student_data['email']
                    )
                    db.session.add(student)
            
            # Create sample teachers
            sample_teachers = [
                {'teacher_id': 'T001', 'name': 'Mr. James Kamau', 'subject': 'Mathematics', 'email': 'j.kamau@nyayoschool.sc.ke'},
                {'teacher_id': 'T002', 'name': 'Ms. Grace Wanjiku', 'subject': 'English', 'email': 'g.wanjiku@nyayoschool.sc.ke'},
                {'teacher_id': 'T003', 'name': 'Mr. David Ochieng', 'subject': 'Science', 'email': 'd.ochieng@nyayoschool.sc.ke'},
                {'teacher_id': 'T004', 'name': 'Mrs. Mary Achieng', 'subject': 'Kiswahili', 'email': 'm.achieng@nyayoschool.sc.ke'},
                {'teacher_id': 'T005', 'name': 'Mr. Robert Mutiso', 'subject': 'History', 'email': 'r.mutiso@nyayoschool.sc.ke'}
            ]
            for teacher_data in sample_teachers:
                # Check if teacher already exists
                existing_teacher = Teacher.query.filter_by(teacher_id=teacher_data['teacher_id']).first()
                if not existing_teacher:
                    teacher = Teacher(
                        teacher_id=teacher_data['teacher_id'],
                        name=teacher_data['name'],
                        subject=teacher_data['subject'],
                        email=teacher_data['email']
                    )
                    db.session.add(teacher)
            
            db.session.commit()
            print("✅ Sample data created successfully!")
            print("📊 Sample Data Created:")
            print(f"   👨‍🎓 Students: {Student.query.count()}")
            print(f"   👩‍🏫 Teachers: {Teacher.query.count()}")
            print(f"   🏫 Classes: {Class.query.count()}")
            print(f"   📚 Subjects: {Subject.query.count()}")
            print(f"   👤 Users: {User.query.count()}")
        else:
            print("✅ Database already has data, skipping sample data creation.")
            print("📊 Current Data Count:")
            print(f"   👨‍🎓 Students: {Student.query.count()}")
            print(f"   👩‍🏫 Teachers: {Teacher.query.count()}")
            print(f"   🏫 Classes: {Class.query.count()}")
            print(f"   📚 Subjects: {Subject.query.count()}")
            print(f"   👤 Users: {User.query.count()}")
            
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error creating sample data: {str(e)}")
        import traceback
        traceback.print_exc()

# Routes
@app.route('/')
def index():
    if 'user_id' in session:
        if session.get('role') == 'student':
            return redirect(url_for('student_dashboard_page'))
        elif session.get('role') == 'teacher':
            return redirect(url_for('teacher_dashboard_page'))
        else:
            return redirect(url_for('dashboard'))
    return redirect(url_for('login_page'))

# FIXED: Added GET route for login page
@app.route('/login', methods=['GET'])
def login_page():
    # If user is already logged in, redirect to appropriate dashboard
    if 'user_id' in session:
        if session.get('role') == 'student':
            return redirect(url_for('student_dashboard_page'))
        elif session.get('role') == 'teacher':
            return redirect(url_for('teacher_dashboard_page'))
        else:
            return redirect(url_for('dashboard'))
    
    # Render standalone login page
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    try:
        username = request.form.get('username')
        password = request.form.get('password')
        role = request.form.get('role')
        
        print(f"🔐 Login attempt: {username}, role: {role}")
        
        user = User.query.filter_by(username=username, role=role).first()
        
        if user and check_password_hash(user.password, password):
            session['user_id'] = user.id
            session['username'] = user.username
            session['role'] = user.role
            session['name'] = user.name
            
            print(f"✅ Login successful for: {user.name}")
            return jsonify({'success': True, 'message': 'Login successful'})
        
        print("❌ Login failed: Invalid credentials")
        return jsonify({'success': False, 'message': 'Invalid credentials'})
    
    except Exception as e:
        print(f"❌ Login error: {str(e)}")
        return jsonify({'success': False, 'message': 'Server error during login'})

@app.route('/dashboard')
def dashboard():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    # Get statistics for dashboard
    student_count = Student.query.count()
    teacher_count = Teacher.query.count()
    class_count = Class.query.count()
    subject_count = Subject.query.count()
    
    print(f"📊 Dashboard stats - Students: {student_count}, Teachers: {teacher_count}")
    
    return render_template('dashboard.html', 
                          student_count=student_count,
                          teacher_count=teacher_count,
                          class_count=class_count,
                          subject_count=subject_count,
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

# FIXED: Added missing student and teacher dashboard routes
@app.route('/student/dashboard')
def student_dashboard_page():
    if 'user_id' not in session or session['role'] != 'student':
        return redirect(url_for('login_page'))
    
    return render_template('student_dashboard.html',
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/teacher/dashboard')
def teacher_dashboard_page():
    if 'user_id' not in session or session['role'] != 'teacher':
        return redirect(url_for('login_page'))
    
    return render_template('teacher_dashboard.html',
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

# FIXED: Added missing student routes
@app.route('/student/profile')
def student_profile():
    if 'user_id' not in session or session['role'] != 'student':
        return redirect(url_for('login_page'))
    
    return render_template('student_profile.html',
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/student/marks')
def student_marks():
    if 'user_id' not in session or session['role'] != 'student':
        return redirect(url_for('login_page'))
    
    return render_template('student_marks.html',
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/students')
def students_page():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login_page'))
    
    students = Student.query.all()
    print(f"📋 Loading students page with {len(students)} students")
    return render_template('students.html', 
                          students=students,
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/teachers')
def teachers_page():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login_page'))
    
    teachers = Teacher.query.all()
    print(f"📋 Loading teachers page with {len(teachers)} teachers")
    return render_template('teachers.html', 
                          teachers=teachers,
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/classes')
def classes_page():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login_page'))
    
    classes = Class.query.all()
    return render_template('classes.html', 
                          classes=classes,
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/subjects')
def subjects_page():
    if 'user_id' not in session or session['role'] != 'admin':
        return redirect(url_for('login_page'))
    
    subjects = Subject.query.all()
    return render_template('subjects.html', 
                          subjects=subjects,
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/marks')
def marks_page():
    if 'user_id' not in session or session['role'] not in ['admin', 'teacher']:
        return redirect(url_for('login_page'))
    
    classes = Class.query.all()
    subjects = Subject.query.all()
    return render_template('marks.html', 
                          classes=classes,
                          subjects=subjects,
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

@app.route('/reports')
def reports_page():
    if 'user_id' not in session:
        return redirect(url_for('login_page'))
    
    return render_template('reports.html',
                          username=session['username'],
                          role=session['role'],
                          name=session['name'])

# API Routes
@app.route('/api/students', methods=['POST'])
def add_student():
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'success': False, 'message': 'Unauthorized'})
    
    try:
        data = request.get_json()
        admission_no = data.get('admission_no')
        name = data.get('name')
        class_name = data.get('class_name')
        email = data.get('email')
        
        print(f"➕ Adding student: {admission_no}, {name}, {class_name}")
        
        # Check if student already exists
        existing_student = Student.query.filter_by(admission_no=admission_no).first()
        if existing_student:
            return jsonify({'success': False, 'message': 'Student with this admission number already exists'})
        
        new_student = Student(
            admission_no=admission_no,
            name=name,
            class_name=class_name,
            email=email
        )
        
        db.session.add(new_student)
        db.session.commit()
        
        print(f"✅ Student added successfully: {admission_no}")
        return jsonify({'success': True, 'message': 'Student added successfully'})
        
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error adding student: {str(e)}")
        return jsonify({'success': False, 'message': f'Error adding student: {str(e)}'})

@app.route('/api/teachers', methods=['POST'])
def add_teacher():
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'success': False, 'message': 'Unauthorized'})
    
    try:
        data = request.get_json()
        teacher_id = data.get('teacher_id')
        name = data.get('name')
        subject = data.get('subject')
        email = data.get('email')
        
        print(f"➕ Adding teacher: {teacher_id}, {name}, {subject}")
        
        # Check if teacher already exists
        existing_teacher = Teacher.query.filter_by(teacher_id=teacher_id).first()
        if existing_teacher:
            return jsonify({'success': False, 'message': 'Teacher with this ID already exists'})
        
        new_teacher = Teacher(
            teacher_id=teacher_id,
            name=name,
            subject=subject,
            email=email
        )
        
        db.session.add(new_teacher)
        db.session.commit()
        
        print(f"✅ Teacher added successfully: {teacher_id}")
        return jsonify({'success': True, 'message': 'Teacher added successfully'})
        
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error adding teacher: {str(e)}")
        return jsonify({'success': False, 'message': f'Error adding teacher: {str(e)}'})

@app.route('/api/students/<admission_no>', methods=['DELETE'])
def delete_student(admission_no):
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'success': False, 'message': 'Unauthorized'})
    
    try:
        student = Student.query.filter_by(admission_no=admission_no).first()
        if student:
            db.session.delete(student)
            db.session.commit()
            print(f"✅ Student deleted: {admission_no}")
            return jsonify({'success': True, 'message': 'Student deleted successfully'})
        else:
            print(f"❌ Student not found: {admission_no}")
            return jsonify({'success': False, 'message': 'Student not found'})
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error deleting student: {str(e)}")
        return jsonify({'success': False, 'message': f'Error deleting student: {str(e)}'})

@app.route('/api/teachers/<teacher_id>', methods=['DELETE'])
def delete_teacher(teacher_id):
    if 'user_id' not in session or session['role'] != 'admin':
        return jsonify({'success': False, 'message': 'Unauthorized'})
    
    try:
        teacher = Teacher.query.filter_by(teacher_id=teacher_id).first()
        if teacher:
            db.session.delete(teacher)
            db.session.commit()
            print(f"✅ Teacher deleted: {teacher_id}")
            return jsonify({'success': True, 'message': 'Teacher deleted successfully'})
        else:
            print(f"❌ Teacher not found: {teacher_id}")
            return jsonify({'success': False, 'message': 'Teacher not found'})
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error deleting teacher: {str(e)}")
        return jsonify({'success': False, 'message': f'Error deleting teacher: {str(e)}'})

@app.route('/api/students/class/<class_name>')
def get_students_by_class(class_name):
    try:
        students = Student.query.filter_by(class_name=class_name).all()
        student_list = []
        
        for student in students:
            student_list.append({
                'id': student.id,
                'admission_no': student.admission_no,
                'name': student.name
            })
        
        print(f"📋 Found {len(student_list)} students in class {class_name}")
        return jsonify(student_list)
    except Exception as e:
        print(f"❌ Error getting students: {str(e)}")
        return jsonify([])

@app.route('/api/marks', methods=['POST'])
def save_marks():
    if 'user_id' not in session or session['role'] not in ['admin', 'teacher']:
        return jsonify({'success': False, 'message': 'Unauthorized'})
    
    try:
        data = request.get_json()
        print(f"💾 Saving marks for {len(data)} students")
        
        for mark_data in data:
            student_id = mark_data['student_id']
            subject_id = mark_data['subject_id']
            exam_type = mark_data['exam_type']
            marks_value = mark_data['marks']
            grade = calculate_grade(marks_value)
            
            existing_mark = Mark.query.filter_by(
                student_id=student_id, 
                subject_id=subject_id, 
                exam_type=exam_type
            ).first()
            
            if existing_mark:
                existing_mark.marks = marks_value
                existing_mark.grade = grade
                print(f"📝 Updated marks for student {student_id}")
            else:
                new_mark = Mark(
                    student_id=student_id,
                    subject_id=subject_id,
                    exam_type=exam_type,
                    marks=marks_value,
                    grade=grade
                )
                db.session.add(new_mark)
                print(f"📝 Added new marks for student {student_id}")
        
        db.session.commit()
        return jsonify({'success': True, 'message': 'Marks saved successfully'})
        
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error saving marks: {str(e)}")
        return jsonify({'success': False, 'message': f'Error saving marks: {str(e)}'})

def calculate_grade(marks):
    if marks >= 80: return 'A'
    elif marks >= 75: return 'A-'
    elif marks >= 70: return 'B+'
    elif marks >= 65: return 'B'
    elif marks >= 60: return 'B-'
    elif marks >= 55: return 'C+'
    elif marks >= 50: return 'C'
    elif marks >= 45: return 'C-'
    elif marks >= 40: return 'D+'
    elif marks >= 35: return 'D'
    elif marks >= 30: return 'D-'
    else: return 'E'

@app.route('/logout')
def logout():
    print(f"👋 User {session.get('username')} logging out")
    session.clear()
    return redirect(url_for('login_page'))

@app.route('/debug/db')
def debug_db():
    """Debug route to check database status"""
    if 'user_id' not in session or session['role'] != 'admin':
        return "Unauthorized", 403
    
    db_info = {
        'database_path': app.config['SQLALCHEMY_DATABASE_URI'],
        'file_exists': os.path.exists(os.path.join(basedir, "nyayo_school.db")),
        'tables': {
            'users': User.query.count(),
            'students': Student.query.count(),
            'teachers': Teacher.query.count(),
            'classes': Class.query.count(),
            'subjects': Subject.query.count(),
            'marks': Mark.query.count()
        }
    }
    
    return jsonify(db_info)

# Initialize the application
with app.app_context():
    print("🚀 Initializing Nyayo School Examination Portal...")
    print(f"📁 Working directory: {basedir}")
    print(f"🗄️ Database location: {app.config['SQLALCHEMY_DATABASE_URI']}")
    
    if init_db():
        create_sample_data()
    else:
        print("❌ Failed to initialize database!")

if __name__ == '__main__':
    print("\n🌈 Starting Nyayo School Examination Portal...")
    print("📍 Access the application at: http://localhost:5000")
    print("🔑 Default login credentials:")
    print("   👨‍💼 Admin: username 'admin', password 'admin123'")
    print("   👩‍🏫 Teacher: username 'teacher1', password 'teacher123'")
    print("   👨‍🎓 Student: username 'student1', password 'student123'")
    print("\nPress Ctrl+C to stop the server\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)