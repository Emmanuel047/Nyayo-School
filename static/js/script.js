// Main application functionality
document.addEventListener('DOMContentLoaded', function() {
    console.log("Nyayo School Portal loaded");
    initializeApp();
});

function initializeApp() {
    setupFormHandlers();
}

function setupFormHandlers() {
    // Login Form
    const loginForm = document.getElementById('login-form');
    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            handleLogin(this);
        });
    }
    
    // Add Student Form
    const addStudentForm = document.getElementById('add-student-form');
    if (addStudentForm) {
        addStudentForm.addEventListener('submit', function(e) {
            e.preventDefault();
            handleAddStudent(this);
        });
    }
    
    // Add Teacher Form
    const addTeacherForm = document.getElementById('add-teacher-form');
    if (addTeacherForm) {
        addTeacherForm.addEventListener('submit', function(e) {
            e.preventDefault();
            handleAddTeacher(this);
        });
    }
    
    // Enter Marks Form
    const enterMarksForm = document.getElementById('enter-marks-form');
    if (enterMarksForm) {
        enterMarksForm.addEventListener('submit', function(e) {
            e.preventDefault();
            handleLoadStudentsForMarks(this);
        });
    }
    
    // Delete buttons
    setupDeleteHandlers();
    
    // Search functionality
    setupSearchHandlers();
}

function handleLogin(form) {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const role = document.getElementById('role').value;
    
    const formData = {
        username: username,
        password: password,
        role: role
    };
    
    console.log("🔐 LOGIN ATTEMPT:", formData);
    
    // Basic validation
    if (!username || !password || !role) {
        showNotification('Please fill in all fields', 'error');
        return;
    }
    
    // Show loading state
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Signing In...';
    submitBtn.disabled = true;
    
    // Create URL-encoded data
    const urlEncodedData = new URLSearchParams();
    urlEncodedData.append('username', username);
    urlEncodedData.append('password', password);
    urlEncodedData.append('role', role);
    
    fetch('/login', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: urlEncodedData
    })
    .then(response => response.json())
    .then(result => {
        console.log("✅ Login result:", result);
        
        if (result.success) {
            showNotification('Login successful! Redirecting...', 'success');
            // Force redirect after successful login
            setTimeout(() => {
                console.log("🔄 Redirecting to dashboard...");
                window.location.href = '/dashboard';
            }, 1000);
        } else {
            showNotification('Login failed: ' + result.message, 'error');
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        }
    })
    .catch(error => {
        console.error('❌ Fetch error:', error);
        showNotification('Login failed. Please check your connection and try again.', 'error');
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    });
    
    // Prevent default form submission
    return false;
}

function handleAddStudent(form) {
    const formData = new FormData(form);
    const data = Object.fromEntries(formData);
    
    console.log("Adding student:", data);
    
    // Basic validation
    if (!data.admission_no || !data.name || !data.class_name || !data.email) {
        showNotification('Please fill in all fields', 'error');
        return;
    }
    
    // Show loading state
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Adding...';
    submitBtn.disabled = true;
    
    fetch('/api/students', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        showNotification(result.message, result.success ? 'success' : 'error');
        if (result.success) {
            form.reset();
            // Reload the page to show updated list
            setTimeout(() => {
                window.location.reload();
            }, 1500);
        } else {
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Error adding student. Please try again.', 'error');
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    });
}

function handleAddTeacher(form) {
    const formData = new FormData(form);
    const data = Object.fromEntries(formData);
    
    console.log("Adding teacher:", data);
    
    // Basic validation
    if (!data.teacher_id || !data.name || !data.subject || !data.email) {
        showNotification('Please fill in all fields', 'error');
        return;
    }
    
    // Show loading state
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Adding...';
    submitBtn.disabled = true;
    
    fetch('/api/teachers', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        showNotification(result.message, result.success ? 'success' : 'error');
        if (result.success) {
            form.reset();
            // Reload the page to show updated list
            setTimeout(() => {
                window.location.reload();
            }, 1500);
        } else {
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        }
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Error adding teacher. Please try again.', 'error');
        submitBtn.innerHTML = originalText;
        submitBtn.disabled = false;
    });
}

function setupDeleteHandlers() {
    // Delete Student
    document.querySelectorAll('.delete-student-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const admissionNo = this.getAttribute('data-admission-no');
            if (confirm(`Are you sure you want to delete student ${admissionNo}?`)) {
                this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Deleting...';
                this.disabled = true;
                
                fetch(`/api/students/${admissionNo}`, {
                    method: 'DELETE'
                })
                .then(response => response.json())
                .then(result => {
                    showNotification(result.message, result.success ? 'success' : 'error');
                    if (result.success) {
                        setTimeout(() => {
                            window.location.reload();
                        }, 1000);
                    } else {
                        this.innerHTML = '<i class="fas fa-trash"></i> Delete';
                        this.disabled = false;
                    }
                })
                .catch(error => {
                    console.error('Error:', error);
                    showNotification('Error deleting student', 'error');
                    this.innerHTML = '<i class="fas fa-trash"></i> Delete';
                    this.disabled = false;
                });
            }
        });
    });
    
    // Delete Teacher
    document.querySelectorAll('.delete-teacher-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const teacherId = this.getAttribute('data-teacher-id');
            if (confirm(`Are you sure you want to delete teacher ${teacherId}?`)) {
                this.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Deleting...';
                this.disabled = true;
                
                fetch(`/api/teachers/${teacherId}`, {
                    method: 'DELETE'
                })
                .then(response => response.json())
                .then(result => {
                    showNotification(result.message, result.success ? 'success' : 'error');
                    if (result.success) {
                        setTimeout(() => {
                            window.location.reload();
                        }, 1000);
                    } else {
                        this.innerHTML = '<i class="fas fa-trash"></i> Delete';
                        this.disabled = false;
                    }
                })
                .catch(error => {
                    console.error('Error:', error);
                    showNotification('Error deleting teacher', 'error');
                    this.innerHTML = '<i class="fas fa-trash"></i> Delete';
                    this.disabled = false;
                });
            }
        });
    });
}

function setupSearchHandlers() {
    const searchInputs = document.querySelectorAll('.search-input');
    searchInputs.forEach(input => {
        input.addEventListener('input', function() {
            const searchTerm = this.value.toLowerCase();
            const table = this.closest('.table-container').querySelector('table');
            if (table) {
                const rows = table.querySelectorAll('tbody tr');
                
                rows.forEach(row => {
                    const text = row.textContent.toLowerCase();
                    row.style.display = text.includes(searchTerm) ? '' : 'none';
                });
            }
        });
    });
}

function handleLoadStudentsForMarks(form) {
    const className = document.getElementById('marks-class').value;
    const subjectId = document.getElementById('marks-subject').value;
    const examType = document.getElementById('marks-exam').value;
    
    if (!className || !subjectId || !examType) {
        showNotification('Please select class, subject, and exam type', 'error');
        return;
    }
    
    // Show loading state
    const submitBtn = form.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Loading...';
    submitBtn.disabled = true;
    
    showNotification(`Loading students for ${className}...`, 'success');
    
    fetch(`/api/students/class/${className}`)
        .then(response => response.json())
        .then(students => {
            const tableBody = document.querySelector('#marks-table tbody');
            if (!tableBody) {
                console.error('Marks table body not found');
                return;
            }
            
            tableBody.innerHTML = '';
            
            if (students.length === 0) {
                tableBody.innerHTML = '<tr><td colspan="5" style="text-align: center; padding: 20px;">No students found for this class</td></tr>';
                submitBtn.innerHTML = originalText;
                submitBtn.disabled = false;
                return;
            }
            
            students.forEach(student => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${student.admission_no}</td>
                    <td>${student.name}</td>
                    <td>
                        <input type="number" class="form-control marks-input" 
                               data-student-id="${student.id}" 
                               min="0" max="100" value="0">
                    </td>
                    <td class="grade-display">E</td>
                    <td>
                        <button class="btn btn-success btn-sm save-marks-btn">
                            <i class="fas fa-save"></i> Save
                        </button>
                    </td>
                `;
                tableBody.appendChild(row);
                
                // Add event listener for marks input
                const marksInput = row.querySelector('.marks-input');
                marksInput.addEventListener('input', function() {
                    const marks = parseInt(this.value) || 0;
                    const grade = calculateGrade(marks);
                    const gradeDisplay = row.querySelector('.grade-display');
                    gradeDisplay.textContent = grade;
                    gradeDisplay.className = `grade-display grade-${grade}`;
                });
                
                // Add event listener for save button
                const saveBtn = row.querySelector('.save-marks-btn');
                saveBtn.addEventListener('click', function() {
                    const marks = parseInt(marksInput.value) || 0;
                    saveStudentMarks(student.id, subjectId, examType, marks, saveBtn);
                });
            });
            
            showNotification(`Loaded ${students.length} students`, 'success');
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        })
        .catch(error => {
            console.error('Error loading students:', error);
            showNotification('Error loading students', 'error');
            submitBtn.innerHTML = originalText;
            submitBtn.disabled = false;
        });
}

function saveStudentMarks(studentId, subjectId, examType, marks, saveBtn) {
    const originalText = saveBtn.innerHTML;
    saveBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Saving...';
    saveBtn.disabled = true;
    
    const marksData = [{
        student_id: parseInt(studentId),
        subject_id: parseInt(subjectId),
        exam_type: examType,
        marks: marks
    }];
    
    fetch('/api/marks', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(marksData)
    })
    .then(response => response.json())
    .then(data => {
        showNotification(data.message, data.success ? 'success' : 'error');
        saveBtn.innerHTML = originalText;
        saveBtn.disabled = false;
    })
    .catch(error => {
        console.error('Error:', error);
        showNotification('Error saving marks', 'error');
        saveBtn.innerHTML = originalText;
        saveBtn.disabled = false;
    });
}

function calculateGrade(marks) {
    if (marks >= 80) return 'A';
    else if (marks >= 75) return 'A-';
    else if (marks >= 70) return 'B+';
    else if (marks >= 65) return 'B';
    else if (marks >= 60) return 'B-';
    else if (marks >= 55) return 'C+';
    else if (marks >= 50) return 'C';
    else if (marks >= 45) return 'C-';
    else if (marks >= 40) return 'D+';
    else if (marks >= 35) return 'D';
    else if (marks >= 30) return 'D-';
    else return 'E';
}

// Enhanced notification function
function showNotification(message, type = 'success') {
    // Remove existing notifications
    document.querySelectorAll('.custom-notification').forEach(notification => {
        notification.remove();
    });
    
    const notification = document.createElement('div');
    notification.className = 'custom-notification';
    
    let icon = '✅';
    let backgroundColor = '#2ecc71';
    
    if (type === 'error') {
        icon = '❌';
        backgroundColor = '#e74c3c';
    } else if (type === 'warning') {
        icon = '⚠️';
        backgroundColor = '#f39c12';
    }
    
    notification.style.backgroundColor = backgroundColor;
    notification.innerHTML = `${icon} ${message}`;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        if (notification.parentNode) {
            notification.remove();
        }
    }, 4000);
}