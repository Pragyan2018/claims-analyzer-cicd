"""
Integration tests for Claims Analyzer API
"""
import pytest
from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)


class TestAPIIntegration:
    """Integration tests for API endpoints"""
    
    def test_root_endpoint(self):
        """Test root endpoint returns correct response"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data
        assert data["status"] == "active"
    
    def test_health_check(self):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        data = response.json()
        assert data["status"] == "healthy"
        assert "timestamp" in data
    
    def test_analyze_claim_urgent_case(self):
        """Test claim analysis for urgent ICU case"""
        claim_data = {
            "description": "Patient admitted to ICU after road accident. Critical condition.",
            "claim_amount": 850000,
            "policy_duration_months": 2,
            "policy_id": "POL-123456"
        }
        
        response = client.post("/analyze", json=claim_data)
        assert response.status_code == 200
        
        data = response.json()
        assert data["claim_category"] == "Urgent"
        assert 0 <= data["fraud_risk_score"] <= 1
        assert data["risk_level"] in ["Low", "Medium", "High"]
        assert "reasoning" in data
        assert "suggested_action" in data
        assert "key_entities" in data
    
    def test_analyze_claim_high_amount(self):
        """Test claim analysis with high amount"""
        claim_data = {
            "description": "Hospitalization for surgery",
            "claim_amount": 1500000,
            "policy_duration_months": 3,
            "policy_id": "POL-789012"
        }
        
        response = client.post("/analyze", json=claim_data)
        assert response.status_code == 200
        
        data = response.json()
        # High amount + recent policy should trigger higher fraud risk
        assert data["fraud_risk_score"] > 0.5
    
    def test_analyze_claim_low_risk(self):
        """Test claim analysis for low-risk scenario"""
        claim_data = {
            "description": "Regular outpatient consultation",
            "claim_amount": 5000,
            "policy_duration_months": 36,
            "policy_id": "POL-345678"
        }
        
        response = client.post("/analyze", json=claim_data)
        assert response.status_code == 200
        
        data = response.json()
        # Low amount + old policy should be low risk
        assert data["fraud_risk_score"] < 0.4
    
    def test_analyze_claim_invalid_amount(self):
        """Test validation for invalid claim amount"""
        claim_data = {
            "description": "Test claim",
            "claim_amount": -1000,  # Invalid negative amount
            "policy_duration_months": 12
        }
        
        response = client.post("/analyze", json=claim_data)
        assert response.status_code == 422  # Validation error
    
    def test_analyze_claim_missing_required_fields(self):
        """Test validation for missing required fields"""
        claim_data = {
            "description": "Test claim"
            # Missing claim_amount and policy_duration_months
        }
        
        response = client.post("/analyze", json=claim_data)
        assert response.status_code == 422  # Validation error
    
    def test_full_workflow_urgent_to_review(self):
        """Test complete workflow from urgent claim to manual review suggestion"""
        # Step 1: Submit urgent, high-value claim
        claim_data = {
            "description": "Emergency ICU admission after major accident",
            "claim_amount": 900000,
            "policy_duration_months": 1,
            "policy_id": "POL-URGENT-001"
        }
        
        response = client.post("/analyze", json=claim_data)
        assert response.status_code == 200
        
        # Step 2: Verify analysis
        data = response.json()
        assert data["claim_category"] == "Urgent"
        
        # Step 3: Verify fraud risk calculation
        assert data["fraud_risk_score"] >= 0.5
        
        # Step 4: Verify suggested action
        assert "manual review" in data["suggested_action"].lower()
        
        # Step 5: Verify entities extracted
        entities = data["key_entities"]
        assert "claim_amount" in entities
        assert "admission_type" in entities
        assert "ICU" in entities["admission_type"]


@pytest.mark.asyncio
class TestAsyncEndpoints:
    """Test async functionality if needed"""
    
    async def test_concurrent_requests(self):
        """Test handling of concurrent claim analysis requests"""
        # This would test concurrent request handling
        # Can be implemented with httpx AsyncClient if needed
        pass
