from fastapi import FastAPI
from fastapi.testclient import TestClient
from test_from_code.router import router

app = FastAPI()
app.include_router(router)
client = TestClient(app)

def test_root():
    resp = client.get('/test_from_code/')
    assert resp.status_code == 200
    assert resp.json() == {'message': 'Hello from test_from_code!'}
