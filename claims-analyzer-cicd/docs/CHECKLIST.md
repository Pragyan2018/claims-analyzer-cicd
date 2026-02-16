# Claims Analyzer CI/CD Setup Checklist

## ✅ Pre-Setup Tasks

### Repository Setup
- [ ] Create GitHub repository
- [ ] Clone repository locally
- [ ] Create `.gitignore` file
- [ ] Add README.md with project description
- [ ] Create `develop` branch from `main`

### Local Environment
- [ ] Install Python 3.10 or higher
- [ ] Install Git
- [ ] Install Docker (optional but recommended)
- [ ] Create virtual environment (`python -m venv venv`)
- [ ] Activate virtual environment

---

## 📦 Project Files Setup

### Core Application Files
- [ ] Copy `src/main.py` to your project
- [ ] Copy `src/__init__.py` to your project
- [ ] Verify FastAPI imports work correctly
- [ ] Test application locally: `uvicorn src.main:app --reload`
- [ ] Access http://localhost:8000/docs to verify API

### Configuration Files
- [ ] Copy `requirements.txt`
- [ ] Copy `requirements-dev.txt`
- [ ] Copy `pytest.ini`
- [ ] Copy `pyproject.toml`
- [ ] Copy `.gitignore`
- [ ] Copy `Dockerfile`

### Test Files
- [ ] Copy `tests/test_claim_analyzer.py`
- [ ] Copy `tests/integration/test_api.py`
- [ ] Copy `tests/__init__.py`
- [ ] Copy `tests/integration/__init__.py`

### CI/CD Files
- [ ] Create `.github/workflows/` directory
- [ ] Copy `.github/workflows/ci-cd.yml`

### Documentation
- [ ] Copy `README.md`
- [ ] Copy `docs/SETUP.md`
- [ ] Update `YOUR_USERNAME` placeholders in README
- [ ] Review and customize documentation

---

## 🔧 Installation & Testing

### Install Dependencies
- [ ] Run: `pip install -r requirements.txt`
- [ ] Run: `pip install -r requirements-dev.txt`
- [ ] Verify all packages installed successfully
- [ ] Download spaCy model: `python -m spacy download en_core_web_sm`

### Local Testing
- [ ] Run tests: `pytest`
- [ ] Check test coverage: `pytest --cov=src`
- [ ] Verify all tests pass
- [ ] Run code formatter: `black src/ tests/`
- [ ] Run import sorter: `isort src/ tests/`
- [ ] Run linter: `flake8 src/ tests/`
- [ ] Run security scan: `bandit -r src/`

### Docker Testing (Optional)
- [ ] Build Docker image: `docker build -t claims-analyzer .`
- [ ] Run container: `docker run -p 8000:8000 claims-analyzer`
- [ ] Test health endpoint: `curl http://localhost:8000/health`
- [ ] Stop container

---

## 🚀 GitHub Setup

### Initial Commit
- [ ] Stage all files: `git add .`
- [ ] Commit: `git commit -m "Initial commit: Claims Analyzer with CI/CD"`
- [ ] Push to main: `git push origin main`
- [ ] Push to develop: `git push origin develop`

### GitHub Secrets Configuration
Go to: **Settings → Secrets and variables → Actions → New repository secret**

#### Required Secrets (add as needed for your deployment)
- [ ] `AWS_ACCESS_KEY_ID` (if deploying to AWS)
- [ ] `AWS_SECRET_ACCESS_KEY` (if deploying to AWS)
- [ ] `DOCKER_USERNAME` (if pushing to Docker Hub)
- [ ] `DOCKER_PASSWORD` (if pushing to Docker Hub)
- [ ] `DATABASE_URL` (if using database)

#### Optional Secrets
- [ ] `SLACK_WEBHOOK_URL` (for notifications)
- [ ] `SENTRY_DSN` (for error tracking)

### Branch Protection Rules
Go to: **Settings → Branches → Add rule**

For `main` branch:
- [ ] Branch name pattern: `main`
- [ ] ✅ Require a pull request before merging
- [ ] ✅ Require approvals: 1
- [ ] ✅ Require status checks to pass before merging
- [ ] ✅ Require branches to be up to date before merging
- [ ] Select required checks:
  - [ ] `Code Quality Checks`
  - [ ] `Automated Testing`
  - [ ] `Build & Validate`

For `develop` branch (optional but recommended):
- [ ] Branch name pattern: `develop`
- [ ] ✅ Require status checks to pass before merging
- [ ] Select required checks:
  - [ ] `Code Quality Checks`
  - [ ] `Automated Testing`

---

## 🔄 CI/CD Pipeline Verification

### First Pipeline Run
- [ ] Go to **Actions** tab in GitHub
- [ ] Verify workflow appears: "Claims Analyzer CI/CD Pipeline"
- [ ] Check if pipeline triggered on your push
- [ ] Monitor pipeline execution

### Verify Each Stage
- [ ] **Code Quality Checks** - All pass ✅
  - [ ] Black formatting
  - [ ] isort imports
  - [ ] Flake8 linting
  - [ ] Pylint analysis
  - [ ] Bandit security scan
  
- [ ] **Automated Testing** - All pass ✅
  - [ ] Python 3.10 tests
  - [ ] Python 3.11 tests
  - [ ] Python 3.12 tests
  - [ ] Coverage report generated
  
- [ ] **Integration Tests** - All pass ✅
  - [ ] API endpoint tests
  - [ ] Workflow tests
  
- [ ] **Build & Validate** - Successful ✅
  - [ ] Docker image builds
  - [ ] Image validation passes

### Artifacts & Reports
- [ ] Download coverage reports from artifacts
- [ ] Review security scan results
- [ ] Check coverage percentage (target: 80%+)

---

## 🧪 Test Pull Request Workflow

### Create Test PR
- [ ] Create feature branch: `git checkout -b feature/test-cicd`
- [ ] Make small change (e.g., add comment to README)
- [ ] Commit and push: `git push origin feature/test-cicd`
- [ ] Create PR: `feature/test-cicd` → `develop`

### Verify PR Workflow
- [ ] Pipeline automatically triggers on PR
- [ ] All checks run successfully
- [ ] Coverage comment appears on PR
- [ ] Status checks show in PR (green checkmarks)
- [ ] Can merge PR once checks pass

---

## 🌐 Deployment Setup

### Staging Environment (develop branch)
- [ ] Configure staging deployment in workflow (if applicable)
- [ ] Test deployment to staging
- [ ] Verify staging URL works
- [ ] Check application health in staging

### Production Environment (main branch)
- [ ] Configure production deployment in workflow (if applicable)
- [ ] Create test deployment to production
- [ ] Verify production URL works
- [ ] Set up monitoring for production

---

## 📊 Post-Setup Tasks

### Documentation Updates
- [ ] Update README with actual repository URL
- [ ] Add architecture diagrams (optional)
- [ ] Document API endpoints thoroughly
- [ ] Add examples of API usage

### Monitoring & Alerts
- [ ] Set up GitHub notifications for failed pipelines
- [ ] Configure Slack/Discord webhooks (optional)
- [ ] Set up error tracking (Sentry, etc.)
- [ ] Configure uptime monitoring

### Team Collaboration
- [ ] Share repository with team members
- [ ] Document development workflow
- [ ] Create contributing guidelines
- [ ] Set up code review process

### Continuous Improvement
- [ ] Review pipeline execution times
- [ ] Optimize slow tests
- [ ] Add more test cases
- [ ] Increase code coverage
- [ ] Add performance benchmarks

---

## 🎯 Success Criteria

Your CI/CD setup is complete when:

✅ All tests pass locally and in CI  
✅ Code quality checks pass  
✅ Coverage is above 80%  
✅ Pipeline runs successfully on push  
✅ Pull requests trigger full pipeline  
✅ Deployments work (if configured)  
✅ Team can collaborate effectively  
✅ Documentation is clear and complete

---

## 🆘 Troubleshooting Common Issues

### Pipeline Fails
- [ ] Check Actions tab for error logs
- [ ] Run tests locally first
- [ ] Verify all files are committed
- [ ] Check GitHub Secrets are set correctly

### Tests Fail in CI but Pass Locally
- [ ] Check Python version match
- [ ] Verify all dependencies in requirements.txt
- [ ] Check for environment-specific code
- [ ] Review test isolation

### Docker Build Fails
- [ ] Test Docker build locally
- [ ] Check Dockerfile syntax
- [ ] Verify base image availability
- [ ] Review Docker logs

### Coverage Too Low
- [ ] Write more unit tests
- [ ] Test edge cases
- [ ] Cover error handling paths
- [ ] Aim for critical path coverage first

---

## 📞 Getting Help

If you encounter issues:
1. Check the documentation in `docs/SETUP.md`
2. Review GitHub Actions logs
3. Search GitHub Issues for similar problems
4. Create new issue with detailed error logs

---

**Congratulations! 🎉**  
Your Claims Analyzer CI/CD pipeline is ready!
