# AI-Powered Lead Automation System

## Project Overview
An end-to-end automation pipeline to receive incoming leads via a webhook, validate, enrich, classify intent, store data in Google Sheets, and notify via Slack using n8n and FastAPI.

## Features
- **Data Enrichment**: Mocks deterministic business data from simple lead inputs.
- **Intent Classification**: Evaluates lead messages to determine inquiry type.
- **Automated Workflow**: Uses n8n to integrate multiple nodes into a seamless process.
- **Notifications & Storage**: Updates a Google Sheet and pings Slack channels for high-confidence leads.

## Architecture
See `docs/system_design.md` for full design and considerations.

## Setup Instructions

### Prerequisites
- Python 3.11+
- Docker & Docker Compose (Optional)
- n8n instance
- Google Sheets API setup
- Slack Webhook

### Environment Variables
Copy `.env.example` to `.env` and fill in necessary details:
```bash
cp .env.example .env
```

### Local Development
1. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Or `venv\Scripts\activate` on Windows
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

### Docker Support
Run via Docker Compose:
```bash
docker-compose up --build
```

## API Documentation

Once the app is running, interactive Swagger UI is available at:
`http://localhost:8000/docs`

### Example Requests

**GET /**
```bash
curl http://localhost:8000/
```
*Response*: `{"message": "Lead Automation API Running"}`

**POST /enrich**
```bash
curl -X POST http://localhost:8000/enrich \
  -H "Content-Type: application/json" \
  -d '{"name":"John Doe", "email":"john@company.com", "company":"Acme Inc"}'
```
*Response*:
```json
{
  "linkedin_url": "https://linkedin.com/in/johndoe",
  "company_size": "500-1000",
  "industry": "Software"
}
```

**POST /classify**
```bash
curl -X POST http://localhost:8000/classify \
  -H "Content-Type: application/json" \
  -d '{"message":"I am interested in your services"}'
```
*Response*:
```json
{
  "intent": "sales_enquiry",
  "confidence": 0.92
}
```

## Testing
Run the pytest suite:
```bash
pytest tests/
```

## n8n Import Instructions
1. Open your n8n instance.
2. Go to Workflows -> Add Workflow.
3. Click on the context menu (three dots) -> Import from File.
4. Select `n8n/workflow.json`.
5. Update your Google Sheets credentials and Slack Webhook URLs in the nodes.
6. Activate the workflow.

## Loom Walkthrough Steps
1. Briefly explain the project structure.
2. Show the code for the FastAPI app and explain how the endpoints work.
3. Show the `system_design.md` document and explain the architecture diagram.
4. Show the `.env.example` file and explain the environment variables.
5. Show the `workflow.json` file and explain the n8n workflow.
6. Show the application running locally using `uvicorn`.
7. Hit the endpoints using Swagger UI at `/docs`.
8. Show the response body for both endpoints.
9. Explain how to run the project using Docker Compose.
10. Talk about testing strategy.

## Submission Checklist
- [x] Python 3.11 + FastAPI Implementation
- [x] Pydantic models for validation
- [x] n8n workflow export provided
- [x] Google Sheets and Slack integration logic
- [x] Dockerfile and docker-compose.yml
- [x] System Design Doc
- [x] Comprehensive README
