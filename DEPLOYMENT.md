# 🚀 Deployment Guide for CAI CyberSecAI

This guide covers deployment on **Render** and **Railway** - the two best platforms for hosting Python FastAPI applications with ML dependencies.

## Option 1: Deploy to Render (Recommended for Beginners)

### Steps:
1. **Sign up/Login** at https://render.com
2. **Create New Web Service**:
   - Click "New +" → "Web Service"
   - Connect your GitHub repository: `smir1998/CAI-CyberSecAI`
   - Branch: `main` or `my-qwen-changes`

3. **Configure Service**:
   - **Name**: `cai-cybersec-ai`
   - **Region**: Choose closest to you (e.g., Oregon)
   - **Branch**: `main`
   - **Root Directory**: Leave blank
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn src.api.main:app --host 0.0.0.0 --port $PORT`

4. **Environment Variables**:
   ```
   PORT=8000
   API_AUTH_TOKEN=your_secure_token_here
   PYTHON_VERSION=3.11.0
   ```

5. **Choose Plan**:
   - **Starter** ($7/month) - Good for testing
   - **Standard** - For production use

6. **Click "Create Web Service"**

Render will automatically build and deploy your app. The service will be available at:
`https://cai-cybersec-ai.onrender.com`

### Using render.yaml (Automatic Deployment):
```bash
# If you have the Render CLI installed
render up
```

---

## Option 2: Deploy to Railway (Best for Docker)

### Steps:
1. **Sign up/Login** at https://railway.app
2. **New Project** → "Deploy from GitHub repo"
3. **Select Repository**: `smir1998/CAI-CyberSecAI`
4. **Configure**:
   - Railway will auto-detect the Dockerfile
   - No build command needed (uses Docker)

5. **Set Environment Variables**:
   ```
   PORT=8000
   API_AUTH_TOKEN=your_secure_token_here
   ```

6. **Deploy**:
   - Click "Deploy"
   - Railway will build the Docker image and start the service

### Using Railway CLI:
```bash
# Install Railway CLI
npm i -g @railway/cli

# Login
railway login

# Initialize project
railway init

# Add environment variables
railway variables set PORT=8000
railway variables set API_AUTH_TOKEN=your_secure_token_here

# Deploy
railway up
```

Your app will be available at:
`https://cai-cybersec-ai-production.up.railway.app`

---

## Option 3: Deploy with Docker (Any Platform)

### Build and Run Locally:
```bash
docker build -t cai-cybersec-ai .
docker run -p 8000:8000 -e API_AUTH_TOKEN=your_token cai-cybersec-ai
```

### Deploy to Any Docker-Compatible Platform:
- **AWS ECS/Fargate**
- **Google Cloud Run**
- **Azure Container Instances**
- **DigitalOcean App Platform**
- **Fly.io**

Example for Google Cloud Run:
```bash
gcloud builds submit --tag gcr.io/PROJECT_ID/cai-cybersec-ai
gcloud run deploy --image gcr.io/PROJECT_ID/cai-cybersec-ai --platform managed
```

---

## Post-Deployment Testing

Once deployed, test your API:

```bash
# Check status
curl https://your-app-url.com/api/status

# Test intrusion detection
curl -X POST https://your-app-url.com/api/intrusion/detect \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_token" \
  -d '{"duration": 5.2, "protocol": "tcp", "src_bytes": 1500, "dst_bytes": 800, "logged_in": false}'

# Test phishing detection
curl -X POST https://your-app-url.com/api/phishing/check \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_token" \
  -d '{"url": "https://suspicious-site.com"}'
```

---

## Troubleshooting

### Build Fails:
- Check logs in the platform dashboard
- Ensure all dependencies in `requirements.txt` are compatible
- Verify Python version is 3.9-3.12

### App Won't Start:
- Check environment variables are set correctly
- Verify the start command matches your platform
- Check if port 8000 is available

### High Memory Usage:
- ML models can be memory-intensive
- Upgrade to a higher plan if needed
- Consider optimizing model sizes

---

## Security Best Practices

1. **Change Default Auth Token**: Never use default tokens in production
2. **Use HTTPS**: All platforms provide HTTPS by default
3. **Rate Limiting**: Configure rate limits in your config
4. **Monitor Logs**: Set up log monitoring and alerts
5. **Regular Updates**: Keep dependencies updated

---

## Cost Comparison

| Platform | Free Tier | Paid Plans | Best For |
|----------|-----------|------------|----------|
| Render   | ❌ No     | $7/month   | Simplicity |
| Railway  | ✅ $5 credit | $5+/month | Docker support |
| Fly.io   | ✅ Yes    | Pay per use | Global distribution |

**Recommendation**: Start with Railway's free credit, then move to Render for production stability.
