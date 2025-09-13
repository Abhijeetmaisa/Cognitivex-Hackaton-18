# Personal Finance Chatbot

An intelligent conversational AI system that leverages IBM's Granite AI model to provide personalized financial guidance for savings, taxes, and investments.

## Features

- **Personalized Financial Guidance** - Customized advice for students and professionals
- **AI-Generated Budget Summaries** - Detailed budget analysis and recommendations
- **Spending Insights** - Behavioral analysis and optimization suggestions
- **Spending Forecasts** - Trend analysis and future predictions
- **Natural Language Q&A** - Conversational financial assistance

## Technology Stack

- **AI Model**: IBM Granite 3.3-2B Instruct
- **Backend**: FastAPI with Python
- **Frontend**: Streamlit + Next.js/React
- **Libraries**: Transformers, PyTorch, Plotly, Pandas

## Installation

1. **Install Dependencies**:
\`\`\`bash
pip install -r requirements.txt
\`\`\`

2. **Install PyTorch** (if not already installed):
\`\`\`bash
pip install torch torchvision torchaudio
pip install accelerate
pip install transformers
\`\`\`

## Running the Application

### Option 1: Streamlit Frontend (Original Design)

1. **Start the FastAPI Backend**:
\`\`\`bash
python main.py
# or
uvicorn main:app --host 0.0.0.0 --port 8000 --reload
\`\`\`

2. **Start the Streamlit Frontend**:
\`\`\`bash
streamlit run streamlit_app.py
# or
python run_streamlit.py
\`\`\`

3. **Access the Application**:
   - Streamlit UI: http://localhost:8501
   - FastAPI Docs: http://localhost:8000/docs

### Option 2: Next.js Frontend (Modern Alternative)

1. **Start the FastAPI Backend** (same as above)

2. **Start the Next.js Frontend**:
\`\`\`bash
npm run dev
\`\`\`

3. **Access the Application**:
   - Next.js UI: http://localhost:3000
   - FastAPI Docs: http://localhost:8000/docs

## API Endpoints

- `POST /api/chat` - General financial Q&A
- `POST /api/budget-analysis` - Budget analysis and recommendations
- `POST /api/spending-insights` - Detailed spending behavior analysis
- `POST /api/spending-forecast` - Trend analysis and forecasting
- `GET /api/health` - Health check for AI model

## Usage Examples

### Financial Q&A
Ask questions like:
- "How can I save money while paying off student loans?"
- "What's the best investment strategy for a beginner?"
- "How much should I save for an emergency fund?"

### Budget Analysis
Enter your monthly income, expenses, and savings goals to get:
- Detailed budget breakdown
- Spending category analysis
- Savings recommendations
- Goal feasibility assessment

### Spending Insights
Provide detailed expense data and financial goals to receive:
- Behavioral spending analysis
- Optimization recommendations
- Goal achievement strategies
- Risk assessments

### Spending Forecast
Input 3 months of historical spending data for:
- Trend analysis
- Future spending predictions
- Early warning indicators
- Seasonal adjustment strategies

## Model Information

This application uses the IBM Granite 3.3-2B Instruct model, which provides:
- High-quality financial advice generation
- Persona-aware responses (student vs professional)
- Context-aware recommendations
- Structured analysis capabilities

## Project Structure

\`\`\`
├── main.py                 # FastAPI application entry point
├── streamlit_app.py        # Streamlit frontend application
├── run_streamlit.py        # Helper script to run Streamlit
├── lib/
│   └── granite-model.py    # IBM Granite model integration
├── api/
│   └── chat.py            # FastAPI routes and endpoints
├── app/                   # Next.js frontend (alternative)
│   └── page.tsx          # React components
├── requirements.txt       # Python dependencies
└── README.md             # This file
\`\`\`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is licensed under the MIT License.
