from .models import EnrichRequest, EnrichResponse, ClassifyRequest, ClassifyResponse
from .utils import setup_logger

logger = setup_logger(__name__)

def enrich_lead_data(request: EnrichRequest) -> EnrichResponse:
    """
    Mock deterministic enrichment of lead data.
    """
    logger.info(f"Enriching data for: {request.email}")
    formatted_name = request.name.lower().replace(" ", "")
    linkedin_url = f"https://linkedin.com/in/{formatted_name}"
    
    return EnrichResponse(
        linkedin_url=linkedin_url,
        company_size="500-1000",
        industry="Software"
    )

def classify_lead_intent(request: ClassifyRequest) -> ClassifyResponse:
    """
    Classifies lead intent based on simple keyword matching.
    """
    logger.info("Classifying lead intent based on message content")
    message = request.message.lower()
    
    sales_keywords = ["interested", "pricing", "services"]
    job_keywords = ["job", "career", "resume"]
    support_keywords = ["support", "issue", "problem"]
    
    if any(keyword in message for keyword in sales_keywords):
        return ClassifyResponse(intent="sales_enquiry", confidence=0.92)
    elif any(keyword in message for keyword in job_keywords):
        return ClassifyResponse(intent="job_enquiry", confidence=0.90)
    elif any(keyword in message for keyword in support_keywords):
        return ClassifyResponse(intent="support_request", confidence=0.88)
    else:
        return ClassifyResponse(intent="general_query", confidence=0.60)
