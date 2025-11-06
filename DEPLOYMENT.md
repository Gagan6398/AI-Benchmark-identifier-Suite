# 🚀 Deployment Guide

Multiple deployment options for different use cases.

## Table of Contents
- [Option 1: Pip Installation (Recommended)](#option-1-pip-installation)
- [Option 2: Docker Container](#option-2-docker-container)
- [Option 3: Team/Organization Sharing](#option-3-team-sharing)
- [Option 4: GitHub/GitLab Repository](#option-4-repository)
- [Option 5: Standalone Executable](#option-5-standalone)

---

## Option 1: Pip Installation (Recommended)

### For Local Development

Install in editable mode for development:

```bash
# From project directory
pip install -e .
```

Now you can run from anywhere:
```bash
ai-benchmark --help
ai-benchmark --quick
ai-benchmark-dashboard
```

### For Distribution

Build and install as a package:

```bash
# Build the package
python setup.py sdist bdist_wheel

# Install from wheel
pip install dist/ai_benchmark_suite-1.0.0-py3-none-any.whl
```

### Publish to PyPI (Optional)

```bash
# Install twine
pip install twine

# Build package
python setup.py sdist bdist_wheel

# Upload to PyPI
twine upload dist/*
```

Then anyone can install with:
```bash
pip install ai-benchmark-suite
```

---

## Option 2: Docker Container

### Build Docker Image

```bash
# Build image
docker build -t ai-benchmark-suite:latest .

# Or use docker-compose
docker-compose build
```

### Run Container

```bash
# Quick benchmark
docker run --rm -v $(pwd)/results:/app/results ai-benchmark-suite:latest python main.py --quick

# Interactive mode
docker run -it --rm -v $(pwd)/results:/app/results ai-benchmark-suite:latest bash

# With GPU support (requires nvidia-docker)
docker run --gpus all --rm -v $(pwd)/results:/app/results ai-benchmark-suite:latest python main.py
```

### Using Docker Compose

```bash
# Run quick benchmark
docker-compose up

# Custom config
docker-compose run ai-benchmark python main.py --config examples/vision_benchmark.yaml

# Interactive shell
docker-compose run ai-benchmark bash
```

### Share Docker Image

```bash
# Save image
docker save ai-benchmark-suite:latest | gzip > ai-benchmark-suite.tar.gz

# Load on another machine
docker load < ai-benchmark-suite.tar.gz

# Or push to Docker Hub
docker tag ai-benchmark-suite:latest username/ai-benchmark-suite:latest
docker push username/ai-benchmark-suite:latest
```

---

## Option 3: Team/Organization Sharing

### Shared Network Drive

1. **Copy entire project folder** to shared drive:
   ```
   \\shared-drive\ai-benchmark\
   ```

2. **Team members run**:
   ```bash
   # Navigate to folder
   cd \\shared-drive\ai-benchmark\
   
   # Install dependencies (first time only)
   pip install -r requirements.txt
   
   # Run benchmarks
   python main.py
   ```

3. **Results are shared**:
   - All team members see the same `results/` folder
   - Dashboard shows everyone's benchmarks
   - Easy collaboration

### Internal Git Repository

1. **Create Git repository**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   ```

2. **Push to internal Git server** (GitLab, GitHub Enterprise, Bitbucket):
   ```bash
   git remote add origin https://git.company.com/team/ai-benchmark.git
   git push -u origin main
   ```

3. **Team members clone**:
   ```bash
   git clone https://git.company.com/team/ai-benchmark.git
   cd ai-benchmark
   pip install -r requirements.txt
   python main.py
   ```

### ZIP Archive Distribution

1. **Create distributable ZIP**:
   ```bash
   # Exclude results and cache
   zip -r ai-benchmark-suite.zip . -x "results/*" "**/__pycache__/*" "**/*.pyc"
   ```

2. **Share ZIP via**:
   - Email
   - Cloud storage (OneDrive, Google Drive, Dropbox)
   - Internal file server

3. **Recipients extract and run**:
   ```bash
   unzip ai-benchmark-suite.zip
   cd ai-benchmark-suite
   pip install -r requirements.txt
   python verify_installation.py
   python main.py --quick
   ```

---

## Option 4: Repository Deployment

### GitHub/GitLab

1. **Create repository** on GitHub/GitLab

2. **Update setup.py** with your details:
   ```python
   url="https://github.com/yourusername/ai-benchmark-suite"
   author="Your Name"
   author_email="your.email@example.com"
   ```

3. **Push code**:
   ```bash
   git init
   git add .
   git commit -m "Initial commit: AI Benchmark Suite v1.0.0"
   git branch -M main
   git remote add origin https://github.com/yourusername/ai-benchmark-suite.git
   git push -u origin main
   ```

4. **Anyone can install directly from GitHub**:
   ```bash
   pip install git+https://github.com/yourusername/ai-benchmark-suite.git
   ```

### Create GitHub Release

1. **Tag version**:
   ```bash
   git tag -a v1.0.0 -m "Release version 1.0.0"
   git push origin v1.0.0
   ```

2. **Create release on GitHub**:
   - Go to Releases → Create new release
   - Upload built wheel from `dist/`
   - Add release notes

3. **Users download and install**:
   ```bash
   pip install ai_benchmark_suite-1.0.0-py3-none-any.whl
   ```

---

## Option 5: Standalone Executable

### Using PyInstaller

Create standalone executable for Windows:

```bash
# Install PyInstaller
pip install pyinstaller

# Create executable
pyinstaller --name=ai-benchmark --onefile main.py

# Executable will be in dist/ai-benchmark.exe
```

For full application with dependencies:

```bash
pyinstaller --name=ai-benchmark \
    --add-data "config.yaml;." \
    --add-data "src;src" \
    --hidden-import=torch \
    --hidden-import=transformers \
    main.py
```

### Distribution

Package with installer:
- Use **Inno Setup** (Windows)
- Use **NSIS** (Windows)
- Create **MSI installer**

---

## Cloud Deployment Options

### AWS

**Option A: EC2 Instance**
```bash
# Launch EC2 with GPU (p3.2xlarge, p3.8xlarge, etc.)
# SSH into instance
ssh -i key.pem ubuntu@ec2-xxx.compute.amazonaws.com

# Install and run
git clone https://github.com/yourusername/ai-benchmark-suite.git
cd ai-benchmark-suite
pip install -r requirements.txt
python main.py
```

**Option B: AWS Batch**
- Create Docker image
- Push to ECR
- Create Batch job definition
- Run benchmarks as batch jobs

### Google Cloud Platform

```bash
# Create VM with GPU
gcloud compute instances create ai-benchmark \
    --zone=us-central1-a \
    --machine-type=n1-standard-8 \
    --accelerator=type=nvidia-tesla-v100,count=1

# SSH and setup
gcloud compute ssh ai-benchmark
git clone https://github.com/yourusername/ai-benchmark-suite.git
cd ai-benchmark-suite
pip install -r requirements.txt
python main.py
```

### Azure

```bash
# Create GPU VM
az vm create \
    --resource-group myResourceGroup \
    --name ai-benchmark-vm \
    --size Standard_NC6 \
    --image UbuntuLTS

# SSH and setup
ssh username@vm-ip-address
# Follow standard installation
```

---

## CI/CD Integration

### GitHub Actions

Create `.github/workflows/benchmark.yml`:

```yaml
name: Automated Benchmarks

on:
  schedule:
    - cron: '0 0 * * *'  # Daily at midnight
  workflow_dispatch:  # Manual trigger

jobs:
  benchmark:
    runs-on: ubuntu-latest
    
    steps:
    - uses: actions/checkout@v3
    
    - name: Setup Python
      uses: actions/setup-python@v4
      with:
        python-version: '3.11'
    
    - name: Install dependencies
      run: |
        pip install -r requirements.txt
    
    - name: Run benchmarks
      run: |
        python main.py --quick
    
    - name: Upload results
      uses: actions/upload-artifact@v3
      with:
        name: benchmark-results
        path: results/
```

### GitLab CI

Create `.gitlab-ci.yml`:

```yaml
benchmark:
  image: python:3.11
  script:
    - pip install -r requirements.txt
    - python main.py --quick
  artifacts:
    paths:
      - results/
    expire_in: 30 days
```

---

## Best Practices

### For Production Deployment

1. **Pin Dependencies**: Use exact versions in requirements.txt
   ```bash
   pip freeze > requirements.txt
   ```

2. **Environment Variables**: Store sensitive data in env vars
   ```bash
   export HUGGINGFACE_TOKEN=your_token
   ```

3. **Monitoring**: Add logging and monitoring
   ```python
   import logging
   logging.basicConfig(level=logging.INFO)
   ```

4. **Backups**: Regularly backup results/
   ```bash
   tar -czf results-backup-$(date +%Y%m%d).tar.gz results/
   ```

### Security

- Don't commit sensitive data to git
- Use `.gitignore` for results/ and cache/
- Sanitize inputs if accepting user data
- Keep dependencies updated

### Performance

- Use GPU instances for large-scale benchmarks
- Batch multiple models in single run
- Use quick mode for testing
- Monitor system resources

---

## Quick Deploy Commands

### Local Pip Install
```bash
pip install -e .
ai-benchmark --quick
```

### Docker
```bash
docker build -t ai-benchmark .
docker run --rm -v $(pwd)/results:/app/results ai-benchmark python main.py --quick
```

### Team Sharing
```bash
# Create distributable
zip -r ai-benchmark.zip . -x "results/*" "**/__pycache__/*"
# Share zip file
```

### GitHub
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/ai-benchmark-suite.git
git push -u origin main
```

---

## Troubleshooting Deployment

### Pip Install Issues
```bash
# Clean install
pip uninstall ai-benchmark-suite
pip cache purge
pip install -e .
```

### Docker Build Fails
```bash
# Clean Docker cache
docker system prune -a
docker build --no-cache -t ai-benchmark .
```

### Import Errors After Install
```bash
# Ensure package is in Python path
pip show ai-benchmark-suite
python -c "import src; print(src.__file__)"
```

---

## Support

For deployment issues:
1. Check [INSTALL.md](INSTALL.md) for prerequisites
2. Run `python verify_installation.py`
3. Check logs in console output
4. Open GitHub issue with deployment details

---

**Choose the deployment method that best fits your needs!** 🚀
