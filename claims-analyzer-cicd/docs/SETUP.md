# Claims Analyzer CI/CD Pipeline - Setup Guide

## 🚀 Quick Start

### Prerequisites
- GitHub account with repository access
- Python 3.10+ installed locally
- Git installed
- Docker installed (optional, for containerization)

### Initial Setup

1. **Create GitHub Repository**
   ```bash
   # Create new repo on GitHub, then:
   git init
   git add .
   git commit -m "Initial commit: Claims Analyzer with CI/CD"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/claims-analyzer.git
   git push -u origin main
   ```

2. **Create Development Branch**
   ```bash
   git checkout -b develop
   git push -u origin develop
   ```

3. **Install Dependencies Locally**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

4. **Run Tests Locally**
   ```bash
   # Run all tests
   pytest
   
   # Run with coverage
   pytest --cov=src --cov-report=html
   
   # Run specific test file
   pytest tests/test_claim_analyzer.py -v
   ```

5. **Code Quality Checks**
   ```bash
   # Format code
   black src/ tests/
   isort src/ tests/
   
   # Lint code
   flake8 src/ tests/
   pylint src/
   
   # Security scan
   bandit -r src/
   ```

---

## 📋 CI/CD Pipeline Overview

### Pipeline Stages

```
┌─────────────────┐
│  Code Quality   │ ← Black, isort, Flake8, Pylint, Bandit
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Unit Tests     │ ← pytest on Python 3.10, 3.11, 3.12
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Integration     │ ← API and system tests
│     Tests       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│ Build & Validate│ ← Docker image build
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  Deploy         │ ← Staging (develop) / Production (main)
└─────────────────┘
```

### Workflow Triggers

**Automatic Triggers:**
- Push to `main` branch → Full pipeline + Production deployment
- Push to `develop` branch → Full pipeline + Staging deployment
- Pull requests to `main` or `develop` → Full pipeline (no deployment)

**Manual Trigger:**
- Via GitHub Actions UI using `workflow_dispatch`

---

## 🔧 Configuration Details

### Environment Variables (GitHub Secrets)

Set these in: **Settings → Secrets and variables → Actions**

```bash
# Required for deployment (examples)
AWS_ACCESS_KEY_ID=<your-aws-key>
AWS_SECRET_ACCESS_KEY=<your-aws-secret>
DOCKER_USERNAME=<your-dockerhub-username>
DOCKER_PASSWORD=<your-dockerhub-token>

# Optional
SLACK_WEBHOOK_URL=<for-notifications>
DATABASE_URL=<production-database>
```

### Branch Protection Rules

Recommended settings for `main` branch:
1. Go to: **Settings → Branches → Add rule**
2. Branch name pattern: `main`
3. Enable:
   - ✅ Require a pull request before merging
   - ✅ Require status checks to pass
   - ✅ Require branches to be up to date
   - ✅ Status checks: `Code Quality Checks`, `Automated Testing`

---

## 🧪 Testing Strategy

### Test Structure
```
tests/
├── __init__.py
├── test_claim_analyzer.py      # Unit tests
├── integration/
│   ├── __init__.py
│   └── test_api.py              # Integration tests
└── fixtures/
    └── sample_claims.json       # Test data
```

### Writing Tests

**Unit Test Example:**
```python
def test_fraud_risk_high_amount():
    """Test fraud detection for high claim amounts"""
    claim = {
        "amount": 1000000,
        "policy_duration_months": 2
    }
    risk = calculate_fraud_risk(claim)
    assert risk > 0.6, "High amount should trigger high risk"
```

**Integration Test Example:**
```python
@pytest.mark.asyncio
async def test_analyze_endpoint():
    """Test the /analyze endpoint"""
    async with AsyncClient(app=app, base_url="http://test") as client:
        response = await client.post(
            "/analyze",
            json={
                "description": "ICU admission",
                "claim_amount": 850000,
                "policy_duration_months": 2
            }
        )
    assert response.status_code == 200
    data = response.json()
    assert data["claim_category"] == "Urgent"
```

### Coverage Goals
- **Minimum:** 60% (Orange threshold)
- **Target:** 80% (Green threshold)
- **Ideal:** 90%+

---

## 🐳 Docker Usage

### Build Image
```bash
docker build -t claims-analyzer:latest .
```

### Run Container
```bash
docker run -p 8000:8000 claims-analyzer:latest
```

### Test Container
```bash
curl http://localhost:8000/health
```

---

## 📊 Monitoring & Reports

### Viewing Pipeline Results

1. **GitHub Actions Tab:** See real-time pipeline execution
2. **Artifacts:** Download coverage reports and security scans
   - Go to: Actions → [Workflow Run] → Artifacts
3. **Coverage Comments:** Automatic comments on PRs with coverage changes

### Key Metrics Tracked

- ✅ Code coverage percentage
- ✅ Test pass/fail rate
- ✅ Security vulnerabilities (Bandit)
- ✅ Dependency vulnerabilities (Safety)
- ✅ Code quality score (Pylint)

---

## 🔄 Development Workflow

### Feature Development
```bash
# 1. Create feature branch from develop
git checkout develop
git pull origin develop
git checkout -b feature/fraud-detection-improvement

# 2. Make changes and commit
git add .
git commit -m "Improve fraud detection algorithm"

# 3. Run tests locally
pytest
black src/ tests/
flake8 src/

# 4. Push and create PR
git push origin feature/fraud-detection-improvement
# Create PR on GitHub: feature/fraud-detection-improvement → develop
```

### Release Process
```bash
# 1. Merge develop → main when ready for release
# 2. Pipeline automatically runs
# 3. Deploys to production
# 4. Creates GitHub release tag
```

---

## 🚨 Troubleshooting

### Pipeline Fails on Code Quality
```bash
# Fix formatting issues
black src/ tests/ --check  # Check first
black src/ tests/          # Auto-fix

# Fix import sorting
isort src/ tests/ --check-only
isort src/ tests/
```

### Tests Fail Locally
```bash
# Clear cache and reinstall
rm -rf .pytest_cache __pycache__
pip install -r requirements.txt --force-reinstall

# Run with verbose output
pytest -vv
```

### Docker Build Issues
```bash
# Clean Docker cache
docker system prune -a

# Build with no cache
docker build --no-cache -t claims-analyzer:latest .
```

---

## 📈 Next Steps

### Enhancements to Consider

1. **Add More Tests**
   - E2E tests
   - Load testing
   - Security testing

2. **Improve Code Quality**
   - Add type hints (mypy)
   - Increase coverage to 90%+
   - Add pre-commit hooks

3. **Enhanced Deployment**
   - Blue-green deployments
   - Canary releases
   - Rollback mechanisms

4. **Monitoring**
   - Add Prometheus metrics
   - Set up alerting
   - Log aggregation

5. **Documentation**
   - API documentation (Swagger/OpenAPI)
   - Architecture diagrams
   - Runbooks

---

## 📞 Support

- **GitHub Issues:** Report bugs or request features
- **Documentation:** Check FastAPI docs and pytest docs
- **CI/CD:** GitHub Actions documentation

---

**Happy Coding! 🎉**
