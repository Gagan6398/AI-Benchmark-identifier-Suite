# 🌐 Web Deployment Guide - Share Benchmarks Online

## Overview

Deploy your AI Benchmarking Suite as a web platform where anyone can:
- 🔍 **Browse** benchmark results from different devices
- 📊 **Compare** performance across GPUs and models
- 📤 **Upload** their own benchmark results
- 🏆 **View** leaderboards and rankings

---

## 🎯 Deployment Options

### Option 1: Static Website (Easiest - Free)

**Best for**: Sharing results, no user uploads needed

**Steps**:
1. Generate static HTML reports
2. Upload to GitHub Pages, Netlify, or Vercel
3. Share the URL

**Time**: 10 minutes
**Cost**: FREE

### Option 2: Flask Web App (Recommended)

**Best for**: Interactive platform with user submissions

**Features**:
- Browse all benchmarks
- Filter by model/GPU
- Submit results
- Leaderboards
- REST API

**Time**: 30 minutes
**Cost**: FREE (Heroku/Railway) or $5/month (DigitalOcean)

### Option 3: Full Platform (Advanced)

**Best for**: Production service

**Stack**:
- Frontend: React/Vue.js
- Backend: Flask/FastAPI
- Database: PostgreSQL
- Hosting: AWS/GCP/Azure

**Time**: 1-2 days
**Cost**: $10-50/month

---

## 🚀 Quick Start: Static Website (10 minutes)

### Step 1: Prepare Results

```cmd
# Generate comprehensive results
python main.py --quick

# Dashboard is already generated at results/dashboard.html
```

### Step 2: Deploy to GitHub Pages

```cmd
# Initialize git (if not done)
git init
git add .
git commit -m "Initial commit"

# Create repository on github.com
# Then push
git remote add origin https://github.com/YOUR-USERNAME/ai-benchmark-results.git
git push -u origin main

# Enable GitHub Pages
# Go to Settings → Pages → Source: main branch → Save
```

**Your site will be live at**: `https://YOUR-USERNAME.github.io/ai-benchmark-results/results/dashboard.html`

### Step 3: Share

Share the URL with anyone! They can:
- View all your benchmark results
- See performance charts
- Download JSON/CSV data

---

## 🔧 Option 2: Flask Web Platform (Full Guide)

### Architecture

```
┌─────────────────┐
│   Web Browser   │  ← Users access from anywhere
└────────┬────────┘
         │ HTTP/HTTPS
┌────────▼────────┐
│  Flask Web App  │  ← Your web server
│  - Browse results│
│  - Upload results│
│  - Leaderboards │
└────────┬────────┘
         │
┌────────▼────────┐
│  SQLite/PostgreSQL│  ← Store all benchmarks
└─────────────────┘
```

### Prerequisites

```cmd
pip install flask flask-cors
```

### Files Already Created

✅ `web/app.py` - Flask application (created above)

### Files Needed (Create These)

**1. web/requirements.txt**
```
Flask==3.0.0
Flask-CORS==4.0.0
```

**2. web/templates/index.html** (Basic version)
```html
<!DOCTYPE html>
<html>
<head>
    <title>AI Benchmark Results</title>
    <style>
        body { font-family: Arial; max-width: 1200px; margin: 0 auto; padding: 20px; }
        .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 20px; margin: 20px 0; }
        .stat-card { background: #f0f0f0; padding: 20px; border-radius: 8px; text-align: center; }
        .stat-value { font-size: 2em; font-weight: bold; color: #667eea; }
        table { width: 100%; border-collapse: collapse; margin: 20px 0; }
        th, td { padding: 12px; text-align: left; border-bottom: 1px solid #ddd; }
        th { background: #667eea; color: white; }
    </style>
</head>
<body>
    <h1>🚀 AI Model Benchmark Results</h1>
    
    <div class="stats">
        <div class="stat-card">
            <div class="stat-value" id="total">0</div>
            <div>Total Benchmarks</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" id="models">0</div>
            <div>Unique Models</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" id="gpus">0</div>
            <div>GPU Types</div>
        </div>
        <div class="stat-card">
            <div class="stat-value" id="today">0</div>
            <div>Today</div>
        </div>
    </div>

    <h2>Recent Benchmarks</h2>
    <table id="results"></table>

    <script>
        // Fetch stats
        fetch('/api/stats')
            .then(r => r.json())
            .then(data => {
                document.getElementById('total').textContent = data.total_benchmarks;
                document.getElementById('models').textContent = data.unique_models;
                document.getElementById('gpus').textContent = data.unique_gpus;
                document.getElementById('today').textContent = data.submissions_today;
            });

        // Fetch benchmarks
        fetch('/api/benchmarks?limit=50')
            .then(r => r.json())
            .then(data => {
                const table = document.getElementById('results');
                let html = '<tr><th>Model</th><th>GPU</th><th>Latency</th><th>Throughput</th><th>Memory</th></tr>';
                data.forEach(b => {
                    html += `<tr>
                        <td>${b.model_name}</td>
                        <td>${b.gpu_name || 'CPU'}</td>
                        <td>${b.latency_mean?.toFixed(2)} ms</td>
                        <td>${b.throughput?.toFixed(2)} /s</td>
                        <td>${b.memory_peak?.toFixed(0)} MB</td>
                    </tr>`;
                });
                table.innerHTML = html;
            });
    </script>
</body>
</html>
```

Save this in: `web/templates/index.html`

### Run Locally

```cmd
cd web
python app.py
```

Visit: `http://localhost:5000`

---

## 🌍 Deploy to Internet

### Option A: Heroku (Free Tier)

```cmd
# Install Heroku CLI
# https://devcenter.heroku.com/articles/heroku-cli

# Login
heroku login

# Create app
heroku create ai-benchmark-platform

# Add Procfile
echo "web: python web/app.py" > Procfile

# Deploy
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

**Live at**: `https://ai-benchmark-platform.herokuapp.com`

### Option B: Railway (Easy + Free)

1. Go to railway.app
2. Sign in with GitHub
3. Click "New Project" → "Deploy from GitHub"
4. Select your repository
5. Railway auto-detects Flask
6. Get your URL!

### Option C: Vercel (Frontend Focus)

```cmd
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel

# Follow prompts
```

### Option D: DigitalOcean ($5/month)

1. Create Droplet (Ubuntu)
2. SSH into server
3. Install dependencies:
```bash
sudo apt update
sudo apt install python3-pip nginx
pip3 install flask flask-cors
```

4. Upload your code
5. Set up Nginx reverse proxy
6. Configure domain

**Full tutorial**: See below

---

## 📤 Client Tool for Submissions

### Modify main.py to Submit Results

Add this to `main.py`:

```python
def submit_to_web(results, api_url="https://your-site.com/api/submit"):
    """Submit results to web platform"""
    import requests
    
    data = {
        'user_name': input("Your name (optional): ") or "Anonymous",
        'device_name': input("Device name (e.g., 'My Laptop'): ") or "Unknown",
        'platform': platform.platform(),
        'cpu_info': platform.processor(),
        'timestamp': datetime.now().isoformat(),
        'results': [r.to_dict() for r in results]
    }
    
    try:
        response = requests.post(api_url, json=data)
        if response.status_code == 200:
            print("\n✅ Results submitted successfully!")
            print(f"View at: {api_url.replace('/api/submit', '')}")
        else:
            print(f"\n❌ Submission failed: {response.text}")
    except Exception as e:
        print(f"\n❌ Error submitting: {e}")

# Add to main() function after benchmarking:
if input("\nSubmit results to web platform? (y/n): ").lower() == 'y':
    submit_to_web(results)
```

---

## 🎨 Enhanced Features

### Add Search and Filtering

```javascript
// Add to index.html
function filterResults() {
    const model = document.getElementById('modelFilter').value;
    const gpu = document.getElementById('gpuFilter').value;
    
    fetch(`/api/benchmarks?model=${model}&gpu=${gpu}`)
        .then(r => r.json())
        .then(data => updateTable(data));
}
```

### Add Leaderboard

```html
<h2>🏆 Top Performers</h2>
<select onchange="updateLeaderboard(this.value)">
    <option value="throughput">Highest Throughput</option>
    <option value="latency_mean">Lowest Latency</option>
</select>
<table id="leaderboard"></table>
```

### Add Charts

```html
<script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
<canvas id="performanceChart"></canvas>
```

---

## 🔐 Security Considerations

### For Public Deployment

1. **Rate Limiting**:
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/api/submit', methods=['POST'])
@limiter.limit("10 per hour")
def submit_benchmark():
    # ...
```

2. **Input Validation**:
```python
from jsonschema import validate

schema = {
    "type": "object",
    "properties": {
        "model_name": {"type": "string"},
        "latency_mean": {"type": "number", "minimum": 0}
    }
}

validate(data, schema)
```

3. **HTTPS**: Use Let's Encrypt for free SSL

4. **Authentication** (optional):
```python
from flask_httpauth import HTTPBasicAuth

auth = HTTPBasicAuth()

@auth.verify_password
def verify(username, password):
    # Verify credentials
    pass
```

---

## 📊 Database Migration (SQLite → PostgreSQL)

For production, migrate to PostgreSQL:

```python
# Update app.py
import psycopg2

DATABASE_URL = os.environ.get('DATABASE_URL')
conn = psycopg2.connect(DATABASE_URL)
```

On Heroku:
```cmd
heroku addons:create heroku-postgresql:hobby-dev
```

---

## 🎯 Complete DigitalOcean Deployment

### Step 1: Create Droplet

1. Go to digitalocean.com
2. Create → Droplets
3. Choose Ubuntu 22.04
4. Select $5/month plan
5. Add SSH key
6. Create

### Step 2: Configure Server

```bash
# SSH into server
ssh root@YOUR_DROPLET_IP

# Update system
sudo apt update && sudo apt upgrade -y

# Install Python and dependencies
sudo apt install python3-pip python3-venv nginx -y

# Create app directory
mkdir /var/www/ai-benchmark
cd /var/www/ai-benchmark

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install flask flask-cors gunicorn
```

### Step 3: Upload Code

```bash
# On your local machine
scp -r web/ root@YOUR_DROPLET_IP:/var/www/ai-benchmark/
```

### Step 4: Create Systemd Service

```bash
sudo nano /etc/systemd/system/ai-benchmark.service
```

Add:
```ini
[Unit]
Description=AI Benchmark Web Service
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/ai-benchmark
Environment="PATH=/var/www/ai-benchmark/venv/bin"
ExecStart=/var/www/ai-benchmark/venv/bin/gunicorn -w 4 -b 127.0.0.1:5000 web.app:app

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl start ai-benchmark
sudo systemctl enable ai-benchmark
```

### Step 5: Configure Nginx

```bash
sudo nano /etc/nginx/sites-available/ai-benchmark
```

Add:
```nginx
server {
    listen 80;
    server_name YOUR_DOMAIN_OR_IP;

    location / {
        proxy_pass http://127.0.0.1:5000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
sudo ln -s /etc/nginx/sites-available/ai-benchmark /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Step 6: Get Free SSL

```bash
sudo apt install certbot python3-certbot-nginx -y
sudo certbot --nginx -d YOUR_DOMAIN
```

---

## 📱 Complete URLs

After deployment, your platform will have:

- **Homepage**: `https://your-site.com/`
- **API**: `https://your-site.com/api/benchmarks`
- **Submit**: `https://your-site.com/api/submit`
- **Leaderboard**: `https://your-site.com/api/leaderboard`
- **Stats**: `https://your-site.com/api/stats`

---

## 🎉 Quick Deploy Summary

### Fastest (5 minutes):
```cmd
# GitHub Pages
git push origin main
# Enable Pages in settings
```

### Easy (15 minutes):
```cmd
# Railway.app
railway login
railway init
railway up
```

### Production (30 minutes):
```cmd
# DigitalOcean
# Follow Step-by-step guide above
```

---

## 📞 Need Help?

**Next Steps**:
1. Choose deployment option
2. Follow the guide for that option
3. Test with your benchmarks
4. Share the URL!

**For more help, see**:
- Flask docs: flask.palletsprojects.com
- Heroku docs: devcenter.heroku.com
- Railway docs: docs.railway.app

---

**Your benchmarking platform will be live and accessible to anyone!** 🌍
