import pytest
from app import app
@pytest.fixture
def client(): app.config['TESTING']=True; return app.test_client()
def test_status(client): assert client.get('/api/status').json['ok']
def test_controls(client): assert client.post('/api/start').json['ok']; assert client.post('/api/pause').json['ok']; assert client.post('/api/reset').json['ok']
def test_invalid_config(client): r=client.post('/api/config',json={'capacity':999}); assert r.status_code==400
