from fastapi import FastAPI
from .models import EnrichRequest, EnrichResponse, ClassifyRequest, ClassifyResponse
from .services import enrich_lead_data, classify_lead_intent
from .utils import setup_logger

logger = setup_logger(__name__)

app = FastAPI(
    title="Lead Automation API",
    description="API for enriching and classifying lead data",
    version="1.0.0"
)

@app.get("/")
def read_root():
    """Health check endpoint."""
    logger.info("Health check endpoint called")
    return {"message": "Lead Automation API Running"}

@app.post("/enrich", response_model=EnrichResponse)
def enrich_lead(request: EnrichRequest):
    """Enriches lead information with dummy deterministic logic."""
    logger.info(f"Received enrich request for {request.email}")
    return enrich_lead_data(request)

@app.post("/classify", response_model=ClassifyResponse)
def classify_lead(request: ClassifyRequest):
    """Classifies the intent of a lead message."""
    logger.info("Received classify request")
    return classify_lead_intent(request)
