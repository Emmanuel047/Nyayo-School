// Student Dashboard JavaScript

document.addEventListener('DOMContentLoaded', function() {
    console.log("Student dashboard loaded");
    loadStudentData();
});

function loadStudentData() {
    // Load student profile and marks
    fetch('/api/student/marks')
        .then(response => response.json())
        .then(data => {
            if (data.success) {
                updateStudentDashboard(data);
            } else {
                showNotification('Error loading student data: ' + data.message, 'error');
            }
        })
        .catch(error => {
            console.error('Error:', error);
            showNotification('Error loading student data', 'error');
        });
}

function updateStudentDashboard(data) {
    const student = data.student;
    const marks = data.marks;
    
    // Update profile cards
    document.getElementById('student-admission').textContent = student.admission_no;
    document.getElementById('student-class').textContent = student.class_name;
    document.getElementById('marks-count').textContent = new Set(marks.map(m => m.subject)).size;
    
    // Calculate average marks
    if (marks.length > 0) {
        const average = marks.reduce((sum, mark) => sum + mark.marks, 0) / marks.length;
        document.getElementById('average-marks').textContent = Math.round(average) + '%';
    }
    
    // Update marks table
    updateMarksTable(marks);
    
    // Update quick stats
    updateQuickStats(marks);
    
    // Update performance chart
    updatePerformanceChart(marks);
}

function updateMarksTable(marks) {
    const tableBody = document.querySelector('#marks-table tbody');
    tableBody.innerHTML = '';
    
    if (marks.length === 0) {
        tableBody.innerHTML = `
            <tr>
                <td colspan="5" class="table-loading">
                    <i class="fas fa-info-circle"></i> No marks recorded yet
                </td>
            </tr>
        `;
    } else {
        marks.forEach(mark => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${mark.subject}</td>
                <td>
                    <span class="badge">${mark.exam_type}</span>
                </td>
                <td>
                    <strong style="color: var(--primary);">${mark.marks}</strong>/100
                </td>
                <td>
                    <span class="grade-${mark.grade}">${mark.grade}</span>
                </td>
                <td>${mark.date}</td>
            `;
            tableBody.appendChild(row);
        });
    }
    
    // Setup search functionality
    setupMarksSearch();
}

function updateQuickStats(marks) {
    if (marks.length === 0) {
        document.getElementById('best-subject').textContent = '-';
        document.getElementById('needs-improvement').textContent = '-';
        document.getElementById('total-exams').textContent = '0';
        document.getElementById('attendance').textContent = '-';
        return;
    }
    
    // Find best and worst subjects
    const subjectAverages = {};
    marks.forEach(mark => {
        if (!subjectAverages[mark.subject]) {
            subjectAverages[mark.subject] = { total: 0, count: 0 };
        }
        subjectAverages[mark.subject].total += mark.marks;
        subjectAverages[mark.subject].count += 1;
    });
    
    let bestSubject = '';
    let bestAverage = 0;
    let worstSubject = '';
    let worstAverage = 100;
    
    Object.entries(subjectAverages).forEach(([subject, data]) => {
        const average = data.total / data.count;
        if (average > bestAverage) {
            bestSubject = subject;
            bestAverage = average;
        }
        if (average < worstAverage) {
            worstSubject = subject;
            worstAverage = average;
        }
    });
    
    document.getElementById('best-subject').textContent = bestSubject;
    document.getElementById('needs-improvement').textContent = worstSubject;
    document.getElementById('total-exams').textContent = marks.length;
    document.getElementById('attendance').textContent = '95%'; // Placeholder
}

function updatePerformanceChart(marks) {
    const chartElement = document.getElementById('performance-chart');
    
    if (marks.length === 0) {
        chartElement.innerHTML = `
            <div class="chart-loading">
                <div class="loading-icon">📈</div>
                <p>No performance data available yet</p>
                <p style="color: var(--gray); font-size: 0.9rem;">
                    Your performance chart will appear here once marks are recorded
                </p>
            </div>
        `;
        return;
    }
    
    // Simple text-based chart
    const subjects = [...new Set(marks.map(m => m.subject))];
    let chartHTML = `
        <div style="padding: 20px;">
            <div class="performance-grid">
    `;
    
    subjects.forEach(subject => {
        const subjectMarks = marks.filter(m => m.subject === subject);
        const average = subjectMarks.reduce((sum, m) => sum + m.marks, 0) / subjectMarks.length;
        const grade = calculateGrade(average);
        
        chartHTML += `
            <div class="subject-card-item">
                <div class="subject-card-header">
                    <div class="subject-name">${subject}</div>
                </div>
                <div class="subject-info">
                    <i class="fas fa-book"></i> Average: <strong>${Math.round(average)}%</strong>
                    <span class="grade-${grade}" style="margin-left: 10px;">${grade}</span>
                </div>
                <div class="performance-bar">
                    <div class="performance-fill" style="width: ${average}%;"></div>
                </div>
            </div>
        `;
    });
    
    chartHTML += `</div></div>`;
    chartElement.innerHTML = chartHTML;
}

function setupMarksSearch() {
    const searchInput = document.querySelector('.search-input');
    const searchBtn = document.querySelector('.search-btn');
    
    const performSearch = () => {
        const searchTerm = searchInput.value.toLowerCase();
        const rows = document.querySelectorAll('#marks-table tbody tr');
        
        rows.forEach(row => {
            const text = row.textContent.toLowerCase();
            row.style.display = text.includes(searchTerm) ? '' : 'none';
        });
    };
    
    searchInput.addEventListener('input', performSearch);
    searchBtn.addEventListener('click', performSearch);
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

// Add performance grid styles dynamically
const performanceGridStyles = `
.performance-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
    gap: 15px;
}
`;

const styleSheet = document.createElement('style');
styleSheet.textContent = performanceGridStyles;
document.head.appendChild(styleSheet);