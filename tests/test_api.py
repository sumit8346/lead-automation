from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_read_root():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Lead Automation API Running"}

def test_enrich():
    payload = {
        "name": "John Doe",
        "email": "john@company.com",
        "company": "Acme Inc"
    }
    response = client.post("/enrich", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["linkedin_url"] == "https://linkedin.com/in/johndoe"
    assert data["company_size"] == "500-1000"
    assert data["industry"] == "Software"

def test_enrich_invalid_email():
    payload = {
        "name": "John Doe",
        "email": "not-an-email",
        "company": "Acme Inc"
    }
    response = client.post("/enrich", json=payload)
    assert response.status_code == 422

def test_classify_sales():
    payload = {"message": "I am interested in your services"}
    response = client.post("/classify", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["intent"] == "sales_enquiry"
    assert data["confidence"] == 0.92

def test_classify_job():
    payload = {"message": "Here is my resume for the job"}
    response = client.post("/classify", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["intent"] == "job_enquiry"
    assert data["confidence"] == 0.90

def test_classify_general():
    payload = {"message": "Hello there!"}
    response = client.post("/classify", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["intent"] == "general_query"
    assert data["confidence"] == 0.60
