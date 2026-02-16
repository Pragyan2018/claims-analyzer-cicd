"""
Claims Analyzer API - Main Application
FastAPI-based claim analysis with fraud detection
"""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional, Dict, Any, List
from datetime import datetime
import logging

# Initialize FastAPI app
app = FastAPI(
    title="Claims Analyzer API",
    description="AI-powered insurance claim analysis with fraud detection",
    version="1.0.0"
)

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# Request/Response Models
class ClaimInput(BaseModel):
    """Input model for claim analysis"""
    description: str = Field(..., description="Claim description text")
    claim_amount: float = Field(..., gt=0, description="Claim amount in currency")
    policy_duration_months: int = Field(..., ge=0, description="Policy active duration in months")
    policy_id: Optional[str] = Field(None, description="Policy identifier")
    patient_info: Optional[Dict[str, Any]] = Field(None, description="Additional patient information")


class EntityInfo(BaseModel):
    """Extracted entity information"""
    policy_duration: str
    claim_amount: str
    admission_type: str


class ClaimAnalysisOutput(BaseModel):
    """Output model for claim analysis results"""
    claim_category: str
    fraud_risk_score: float = Field(..., ge=0, le=1)
    risk_level: str
    reasoning: str
    key_entities: EntityInfo
    suggested_action: str
    timestamp: datetime = Field(default_factory=datetime.now)


# API Endpoints
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Claims Analyzer API",
        "version": "1.0.0",
        "status": "active"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint for monitoring"""
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat()
    }


@app.post("/analyze", response_model=ClaimAnalysisOutput)
async def analyze_claim(claim: ClaimInput):
    """
    Analyze insurance claim for fraud risk and categorization
    
    Args:
        claim: Claim input data
        
    Returns:
        ClaimAnalysisOutput with analysis results
    """
    try:
        logger.info(f"Analyzing claim: {claim.policy_id or 'UNKNOWN'}")
        
        # Extract entities from description
        entities = extract_entities_from_text(claim.description, claim.claim_amount)
        
        # Categorize claim
        category = categorize_claim(claim.description, claim.claim_amount)
        
        # Calculate fraud risk
        fraud_score = calculate_fraud_risk_score(
            claim.claim_amount,
            claim.policy_duration_months,
            claim.description
        )
        
        # Determine risk level
        risk_level = determine_risk_level(fraud_score)
        
        # Generate reasoning
        reasoning = generate_reasoning(
            fraud_score,
            claim.claim_amount,
            claim.policy_duration_months
        )
        
        # Suggest action
        action = suggest_action_based_on_risk(fraud_score, category)
        
        return ClaimAnalysisOutput(
            claim_category=category,
            fraud_risk_score=round(fraud_score, 2),
            risk_level=risk_level,
            reasoning=reasoning,
            key_entities=entities,
            suggested_action=action
        )
        
    except Exception as e:
        logger.error(f"Error analyzing claim: {str(e)}")
        raise HTTPException(status_code=500, detail="Error processing claim")


# Helper Functions
def extract_entities_from_text(text: str, amount: float) -> EntityInfo:
    """Extract key entities from claim text"""
    # Simple extraction (replace with NLP in production)
    policy_duration = "2 months"  # Extract from text
    claim_amount = f"₹{amount:,.0f}"
    
    admission_type = "Emergency ICU" if "ICU" in text else "Regular"
    
    return EntityInfo(
        policy_duration=policy_duration,
        claim_amount=claim_amount,
        admission_type=admission_type
    )


def categorize_claim(description: str, amount: float) -> str:
    """Categorize claim based on urgency"""
    urgent_keywords = ["ICU", "emergency", "accident", "critical"]
    
    if any(keyword.lower() in description.lower() for keyword in urgent_keywords):
        return "Urgent"
    elif amount > 500000:
        return "High-Value"
    else:
        return "Standard"


def calculate_fraud_risk_score(amount: float, policy_duration: int, description: str) -> float:
    """Calculate fraud risk score (0-1)"""
    risk = 0.0
    
    # High amount increases risk
    if amount > 500000:
        risk += 0.3
    elif amount > 1000000:
        risk += 0.4
    
    # Recent policy increases risk
    if policy_duration < 3:
        risk += 0.3
    elif policy_duration < 6:
        risk += 0.2
    
    # Emergency cases add slight risk
    if any(word in description.lower() for word in ["emergency", "accident", "icu"]):
        risk += 0.1
    
    return min(risk, 0.95)  # Cap at 0.95


def determine_risk_level(score: float) -> str:
    """Determine risk level from score"""
    if score < 0.3:
        return "Low"
    elif score < 0.6:
        return "Medium"
    else:
        return "High"


def generate_reasoning(score: float, amount: float, duration: int) -> str:
    """Generate human-readable reasoning"""
    reasons = []
    
    if amount > 500000:
        reasons.append("high claim amount")
    if duration < 6:
        reasons.append("recent policy activation")
    
    if reasons:
        return f"{' and '.join(reasons).capitalize()} increases fraud probability."
    return "Standard risk profile detected."


def suggest_action_based_on_risk(score: float, category: str) -> str:
    """Suggest action based on fraud risk"""
    if score < 0.3:
        return "Auto-approve with standard verification."
    elif score < 0.6:
        return "Send for manual review."
    else:
        return "Flag for detailed investigation and manual review."


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
