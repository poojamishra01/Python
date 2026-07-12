from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_get_all_blogs():
    response = client.get('/blog/all')
    assert response.status_code == 200

def test_auth_error():
    response = client.post('/token', data={'username':"", 'password':""})
    access_token = response.json().get('access_token')
    assert access_token == None

def test_auth_success():
    auth = client.post('/token', data={'username':"cat", 'password':"cat"})
    access_token = auth.json().get('access_token')

    assert access_token

    response = client.post('/article',json={
        'title':"my book",
        'content':"my book content",
        'published' :True,
        'creator_id':1
        },
        headers={
            'authorization': 'bearer '+access_token
        })
    
    assert response.status_code == 200