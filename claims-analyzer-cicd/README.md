# 🔍 Claims Analyzer - AI-Powered Fraud Detection

> Intelligent insurance claim analysis with automated fraud risk assessment

[![CI/CD Pipeline](https://github.com/YOUR_USERNAME/claims-analyzer/actions/workflows/ci-cd.yml/badge.svg)](https://github.com/YOUR_USERNAME/claims-analyzer/actions)
[![Code Coverage](https://img.shields.io/badge/coverage-85%25-brightgreen.svg)]()
[![Python Version](https://img.shields.io/badge/python-3.10%2B-blue.svg)]()
[![License](https://img.shields.io/badge/license-MIT-green.svg)]()

---

## 📌 Overview

Claims Analyzer uses AI and NLP to automatically analyze insurance claims, detect fraud risks, and categorize urgency. Built with FastAPI and powered by machine learning.

### Example Analysis

**Input:**
```
Patient admitted to ICU after road accident. 
Claim amount ₹8,50,000. 
Policy active since 2 months.
```

**Output:**
```json
{
  "claim_category": "Urgent",
  "fraud_risk_score": 0.62,
  "risk_level": "Medium",
  "reasoning": "High claim amount and recent policy activation increases fraud probability.",
  "key_entities": {
    "policy_duration": "2 months",
    "claim_amount": "₹8,50,000",
    "admission_type": "Emergency ICU"
  },
  "suggested_action": "Send for manual review."
}
```

---

## 🏗️ Architecture

```
┌─────────────┐
│   Client    │
│   Request   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  FastAPI    │ ← API Layer
│  Endpoints  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│  Analysis   │ ← Business Logic
│   Engine    │   • Categorization
└──────┬──────┘   • Fraud Detection
       │          • Entity Extraction
       ▼
┌─────────────┐
│  ML Models  │ ← AI/NLP Layer
│  (spaCy,    │
│ scikit-learn)
└─────────────┘
```

---

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip
- Virtual environment (recommended)

### Installation

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/claims-analyzer.git
cd claims-analyzer

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the API
uvicorn src.main:app --reload
```

Visit: http://localhost:8000/docs for interactive API documentation

### Docker

```bash
# Build image
docker build -t claims-analyzer .

# Run container
docker run -p 8000:8000 claims-analyzer

# Test
curl http://localhost:8000/health
```

---

## 🔄 CI/CD Pipeline

### Pipeline Flow

```mermaid
graph TD
    A[Push Code] --> B{Branch?}
    B -->|main/develop| C[Code Quality Checks]
    B -->|PR| C
    C --> D[Automated Tests]
    D --> E[Integration Tests]
    E --> F[Build Docker Image]
    F --> G{Branch?}
    G -->|develop| H[Deploy Staging]
    G -->|main| I[Deploy Production]
    G -->|PR| J[Pipeline Complete]
```

### Features

✅ **Automated Testing** - Unit, integration, and E2E tests  
✅ **Code Quality** - Black, isort, Flake8, Pylint  
✅ **Security Scanning** - Bandit, Safety  
✅ **Multi-Python Testing** - Python 3.10, 3.11, 3.12  
✅ **Coverage Reports** - Automatic PR comments  
✅ **Docker Build** - Containerization ready  
✅ **Auto Deployment** - Staging and production

### Workflow Triggers

| Event | Branch | Action |
|-------|--------|--------|
| Push | `main` | Full pipeline + Production deploy |
| Push | `develop` | Full pipeline + Staging deploy |
| Pull Request | `main`/`develop` | Full pipeline (no deploy) |
| Manual | Any | Via GitHub Actions UI |

---

## 📊 API Endpoints

### POST `/analyze`
Analyze an insurance claim

**Request:**
```json
{
  "description": "Patient admitted to ICU after road accident",
  "claim_amount": 850000,
  "policy_duration_months": 2,
  "policy_id": "POL-123456"
}
```

**Response:**
```json
{
  "claim_category": "Urgent",
  "fraud_risk_score": 0.62,
  "risk_level": "Medium",
  "reasoning": "High claim amount and recent policy activation...",
  "key_entities": {...},
  "suggested_action": "Send for manual review.",
  "timestamp": "2024-02-16T10:30:00"
}
```

### GET `/health`
Health check endpoint

**Response:**
```json
{
  "status": "healthy",
  "timestamp": "2024-02-16T10:30:00"
}
```

---

## 🧪 Testing

### Run Tests

```bash
# All tests
pytest

# With coverage
pytest --cov=src --cov-report=html

# Specific test file
pytest tests/test_claim_analyzer.py -v

# Integration tests only
pytest tests/integration/ -v
```

### Test Coverage

Current coverage: **85%**

| Module | Coverage |
|--------|----------|
| main.py | 92% |
| fraud_detection.py | 88% |
| entity_extraction.py | 78% |

---

## 🛠️ Development

### Code Quality

```bash
# Format code
black src/ tests/
isort src/ tests/

# Lint
flake8 src/ tests/
pylint src/

# Security scan
bandit -r src/
```

### Pre-commit Setup

```bash
pip install pre-commit
pre-commit install
```

### Branch Strategy

```
main (production)
  ↑
develop (staging)
  ↑
feature/* (development)
```

---

## 📦 Project Structure

```
claims-analyzer/
├── .github/
│   └── workflows/
│       └── ci-cd.yml          # CI/CD pipeline
├── src/
│   ├── main.py                # FastAPI application
│   ├── fraud_detection.py     # Fraud detection logic
│   └── entity_extraction.py   # NLP entity extraction
├── tests/
│   ├── test_claim_analyzer.py # Unit tests
│   └── integration/           # Integration tests
├── docs/
│   └── SETUP.md               # Detailed setup guide
├── requirements.txt           # Production dependencies
├── requirements-dev.txt       # Development dependencies
├── Dockerfile                 # Docker configuration
├── pytest.ini                 # Pytest configuration
├── pyproject.toml            # Tool configurations
└── README.md                 # This file
```

---

## 🔐 Security

- **Dependency Scanning:** Automated via Safety
- **Code Scanning:** Bandit for security vulnerabilities
- **Docker:** Non-root user, minimal base image
- **Secrets:** Managed via GitHub Secrets

---

## 📈 Roadmap

- [ ] Advanced ML models for fraud detection
- [ ] Multi-language support
- [ ] Real-time claim processing
- [ ] Integration with claim management systems
- [ ] Dashboard for analytics
- [ ] A/B testing framework
- [ ] Advanced monitoring (Prometheus, Grafana)

---

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

### Contribution Guidelines

- Write tests for new features
- Maintain >80% code coverage
- Follow code style (Black, isort)
- Update documentation

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

- FastAPI for the excellent framework
- GitHub Actions for CI/CD
- spaCy for NLP capabilities
- The open-source community

---

## 📞 Contact & Support

- **Issues:** [GitHub Issues](https://github.com/YOUR_USERNAME/claims-analyzer/issues)
- **Discussions:** [GitHub Discussions](https://github.com/YOUR_USERNAME/claims-analyzer/discussions)
- **Documentation:** [Setup Guide](docs/SETUP.md)

---

**Built with ❤️ for insurance innovation**
