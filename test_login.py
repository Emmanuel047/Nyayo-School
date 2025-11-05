import requests

# Test the login endpoint directly
test_cases = [
    {'username': 'admin', 'password': 'admin123', 'role': 'admin'},
    {'username': 'teacher1', 'password': 'teacher123', 'role': 'teacher'},
    {'username': 'student1', 'password': 'student123', 'role': 'student'},
]

base_url = 'http://localhost:5000'

for credentials in test_cases:
    response = requests.post(f'{base_url}/login', data=credentials)
    print(f"Testing {credentials['username']}: {response.json()}")