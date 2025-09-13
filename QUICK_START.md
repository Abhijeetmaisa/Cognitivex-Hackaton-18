# Personal Finance Chatbot - Quick Start Guide

## 🚀 Getting Started

This guide will help you set up and run the Personal Finance Chatbot with IBM Granite AI model.

### Prerequisites

- Python 3.8+ installed
- Node.js 18+ installed
- At least 8GB RAM (recommended for AI model)
- CUDA-compatible GPU (optional, for faster inference)

### Step 1: Install Python Dependencies

\`\`\`bash
# Install Python packages
pip install -r requirements.txt

# If you encounter issues, try:
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
pip install transformers accelerate fastapi uvicorn streamlit pydantic
\`\`\`

### Step 2: Install Node.js Dependencies

\`\`\`bash
# Install frontend dependencies
npm install
\`\`\`

### Step 3: Start the Backend (Python FastAPI)

\`\`\`bash
# Option 1: Use the startup script (recommended)
python start_backend.py

# Option 2: Start manually
python main.py

# Option 3: Use uvicorn directly
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
\`\`\`

The backend will be available at:
- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Step 4: Start the Frontend (Next.js)

\`\`\`bash
# In a new terminal window
npm run dev
\`\`\`

The frontend will be available at: http://localhost:3000

### Step 5: Test the Application

1. Open http://localhost:3000 in your browser
2. Try the "Basic Q&A" tab with a question like: "How can I save money as a student?"
3. Test the "Budget Analysis" tab with sample financial data
4. Check the health endpoint: http://localhost:8000/health

## 🔧 Troubleshooting

### Common Issues

#### 1. "Model not available" error
- **Cause**: IBM Granite model failed to load
- **Solution**: 
  \`\`\`bash
  # Check if you have enough RAM (8GB+ recommended)
  # Try CPU-only mode if GPU issues:
  export CUDA_VISIBLE_DEVICES=""
  python start_backend.py
  \`\`\`

#### 2. "Backend is not responding" error
- **Cause**: FastAPI server not running or wrong port
- **Solution**:
  \`\`\`bash
  # Make sure backend is running on port 8000
  curl http://localhost:8000/health
  
  # If not working, restart backend:
  python start_backend.py
  \`\`\`

#### 3. CORS errors in browser
- **Cause**: Frontend and backend on different origins
- **Solution**: Make sure frontend is on http://localhost:3000 and backend on http://localhost:8000

#### 4. Model loading takes too long
- **Cause**: Large model download on first run
- **Solution**: Be patient, the IBM Granite model is ~5GB and downloads automatically

#### 5. Out of memory errors
- **Cause**: Insufficient RAM for AI model
- **Solution**: 
  \`\`\`bash
  # Close other applications
  # Or use a smaller model variant (modify lib/granite-model.py)
  \`\`\`

### Performance Tips

1. **GPU Acceleration**: If you have a CUDA GPU, the model will automatically use it
2. **Memory Management**: Close unnecessary applications when running the AI model
3. **First Run**: Model download and initialization takes 5-10 minutes on first run

## 📊 Features Overview

### 1. Basic Q&A
- Ask general financial questions
- Get personalized advice based on your profile (student/professional)

### 2. Smart Q&A with NLU
- Advanced context analysis of your questions
- Emotion and sentiment-aware responses
- Keyword and concept extraction

### 3. Budget Analysis
- Input your income and expenses
- Get detailed budget breakdown and recommendations
- Savings goal feasibility analysis

### 4. Spending Insights
- Behavioral analysis of your spending patterns
- Goal tracking and achievement strategies
- Personalized optimization recommendations

### 5. Spending Forecast
- Trend analysis based on historical data
- 3-month spending predictions
- Early warning indicators for budget drift

## 🛠️ Development

### Project Structure
\`\`\`
personal-finance-chatbot/
├── app/                    # Next.js frontend
│   ├── api/               # Next.js API routes (proxy to Python)
│   └── page.tsx           # Main UI component
├── lib/                   # Python AI modules
│   ├── granite-model.py   # IBM Granite model integration
│   └── nlu_analyzer.py    # Natural Language Understanding
├── api/                   # FastAPI backend routes
│   └── chat.py           # API endpoints
├── main.py               # FastAPI server
├── start_backend.py      # Backend startup script
└── requirements.txt      # Python dependencies
\`\`\`

### Making Changes

1. **Frontend changes**: Edit files in `app/` directory, changes auto-reload
2. **Backend changes**: Edit Python files, restart with `python start_backend.py`
3. **Model changes**: Modify `lib/granite-model.py`, restart backend

### API Endpoints

- `POST /chat` - Basic financial Q&A
- `POST /chat-enhanced` - Smart Q&A with NLU analysis
- `POST /nlu-analysis` - Text analysis only
- `POST /budget-analysis` - Budget analysis and recommendations
- `POST /spending-insights` - Spending behavior analysis
- `POST /spending-forecast` - Trend analysis and forecasting
- `GET /health` - System health check

## 🎯 Usage Examples

### Basic Chat
\`\`\`json
{
  "message": "How can I save money while paying off student loans?",
  "persona": "student"
}
\`\`\`

### Budget Analysis
\`\`\`json
{
  "income": 3000,
  "expenses": {
    "rent": 1200,
    "food": 400,
    "transportation": 200,
    "entertainment": 150,
    "utilities": 100,
    "other": 200
  },
  "savings_goal": 500,
  "persona": "student"
}
\`\`\`

## 🔒 Security Notes

- This is a development setup - not production ready
- No user authentication implemented
- All data is processed locally (no external API calls for AI)
- Financial data is not stored permanently

## 📞 Support

If you encounter issues:
1. Check the troubleshooting section above
2. Verify all dependencies are installed correctly
3. Check console logs for detailed error messages
4. Ensure both frontend (port 3000) and backend (port 8000) are running

Happy budgeting! 💰
