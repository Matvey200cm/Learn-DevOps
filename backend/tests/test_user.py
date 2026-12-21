from fastapi.testclient import TestClietnt
from backend.main import app

client = TestClietnt(app)

def test_read_root():
    response = client.get("/")
    assert responce.status_code == 200


    