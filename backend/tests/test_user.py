from fastapi.testclient import TestClient


from user_backend.__main__ import app


client = TestClient(app)

def test_read_root():
    response = client.get("/docs")
    assert response.status_code == 200


