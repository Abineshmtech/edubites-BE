import requests

response = requests.post(
    'http://127.0.0.1:8000/api/signup/',
    json={
        'username': 'testuser2',
        'email': 'test2@test.com',
        'password': 'password123',
        'password_confirm': 'password123',
    }
)
print(response.status_code)
print(response.json())
