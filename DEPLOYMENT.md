# Personal Finance Chatbot - Deployment Guide

This guide covers different deployment options for the Personal Finance Chatbot.

## Quick Start

### Option 1: Automated Setup (Recommended)

**Windows:**
\`\`\`bash
start.bat
\`\`\`

**Linux/macOS:**
\`\`\`bash
chmod +x start.sh
./start.sh
\`\`\`

**Cross-platform:**
\`\`\`bash
python setup_environment.py
python deploy.py
\`\`\`

### Option 2: Manual Setup

1. **Install Dependencies:**
\`\`\`bash
pip install -r requirements.txt
\`\`\`

2. **Install PyTorch:**
\`\`\`bash
# For CUDA GPU support
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118

# For CPU only
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
\`\`\`

3. **Configure Environment (Optional):**
\`\`\`bash
cp .env.example .env
# Edit .env with your IBM Watson credentials
\`\`\`

4. **Start Services:**
\`\`\`bash
# Terminal 1: FastAPI Backend
python -m uvicorn main:app --host 0.0.0.0 --port 8000 --reload

# Terminal 2: Streamlit Frontend
streamlit run streamlit_app.py

# Terminal 3: Next.js Frontend (optional)
npm run dev
\`\`\`

## Deployment Options

### 1. Local Development

**Access Points:**
- FastAPI Backend: http://localhost:8000
- FastAPI Documentation: http://localhost:8000/docs
- Streamlit UI: http://localhost:8501
- Next.js UI: http://localhost:3000

### 2. Docker Deployment

**Single Container:**
\`\`\`bash
docker build -t personal-finance-chatbot .
docker run -p 8000:8000 -p 8501:8501 personal-finance-chatbot
\`\`\`

**Multi-Service with Docker Compose:**
\`\`\`bash
docker-compose up -d
\`\`\`

**Stop Services:**
\`\`\`bash
docker-compose down
\`\`\`

### 3. Production Deployment

#### Cloud Platforms

**Vercel (Next.js Frontend):**
1. Push code to GitHub
2. Connect repository to Vercel
3. Deploy automatically

**Railway/Render (FastAPI Backend):**
1. Create new service
2. Connect GitHub repository
3. Set environment variables
4. Deploy

**Streamlit Cloud (Streamlit Frontend):**
1. Push code to GitHub
2. Connect to Streamlit Cloud
3. Deploy streamlit_app.py

#### VPS/Server Deployment

**Using systemd (Linux):**

1. Create service file:
\`\`\`bash
sudo nano /etc/systemd/system/finance-chatbot.service
\`\`\`

2. Add configuration:
\`\`\`ini
[Unit]
Description=Personal Finance Chatbot
After=network.target

[Service]
Type=simple
User=your-user
WorkingDirectory=/path/to/chatbot
ExecStart=/usr/bin/python3 deploy.py
Restart=always

[Install]
WantedBy=multi-user.target
\`\`\`

3. Enable and start:
\`\`\`bash
sudo systemctl enable finance-chatbot
sudo systemctl start finance-chatbot
\`\`\`

## Environment Configuration

### Required Environment Variables

\`\`\`bash
# Optional: IBM Watson NLU (for production NLU features)
WATSON_NLU_API_KEY=your_api_key
WATSON_NLU_URL=https://api.us-south.natural-language-understanding.watson.cloud.ibm.com

# Optional: IBM Watsonx (for production Watson integration)
WATSONX_API_KEY=your_api_key
WATSONX_URL=https://us-south.ml.cloud.ibm.com
WATSONX_PROJECT_ID=your_project_id
\`\`\`

### Model Configuration

\`\`\`bash
# Model settings
MODEL_DEVICE=auto  # auto, cpu, cuda
MODEL_CACHE_DIR=./model_cache
MAX_NEW_TOKENS=1024
TEMPERATURE=0.7
\`\`\`

## Health Monitoring

### Health Check Script
\`\`\`bash
python health_check.py
\`\`\`

### Integration Testing
\`\`\`bash
python test_integration.py
\`\`\`

### Continuous Monitoring
\`\`\`bash
# Wait for services and check health
python health_check.py --wait
\`\`\`

## Troubleshooting

### Common Issues

**1. Model Loading Errors:**
- Ensure sufficient RAM (8GB+ recommended)
- Check internet connection for model download
- Verify PyTorch installation

**2. Port Conflicts:**
- Change ports in configuration files
- Kill existing processes: `lsof -ti:8000 | xargs kill -9`

**3. CUDA Issues:**
- Install CUDA toolkit
- Verify GPU compatibility
- Use CPU fallback: `MODEL_DEVICE=cpu`

**4. Memory Issues:**
- Reduce model precision
- Use smaller batch sizes
- Enable model offloading

### Performance Optimization

**GPU Acceleration:**
- Install CUDA-enabled PyTorch
- Set `MODEL_DEVICE=cuda`
- Monitor GPU memory usage

**CPU Optimization:**
- Use multiple CPU cores
- Enable model quantization
- Optimize batch processing

**Memory Management:**
- Set appropriate cache limits
- Use model checkpointing
- Monitor system resources

## Security Considerations

### API Security
- Use HTTPS in production
- Implement rate limiting
- Add authentication if needed
- Validate all inputs

### Environment Security
- Keep API keys secure
- Use environment variables
- Don't commit secrets to git
- Regular security updates

## Scaling

### Horizontal Scaling
- Use load balancers
- Deploy multiple instances
- Implement session management
- Use container orchestration

### Vertical Scaling
- Increase server resources
- Optimize model loading
- Use faster storage
- Upgrade network bandwidth

## Monitoring and Logging

### Application Monitoring
- Health check endpoints
- Performance metrics
- Error tracking
- Usage analytics

### Infrastructure Monitoring
- Server resources
- Network performance
- Database connections
- Service availability

## Backup and Recovery

### Data Backup
- Model cache directory
- Configuration files
- User data (if applicable)
- Application logs

### Recovery Procedures
- Service restart procedures
- Model re-download process
- Configuration restoration
- Rollback strategies
