from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.chat import router as chat_router

app = FastAPI(
    title="Personal Finance Chatbot API",
    description="AI-powered financial guidance using IBM Granite model",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(chat_router, tags=["chat"])

@app.get("/")
async def root():
    return {"message": "Personal Finance Chatbot API is running!"}

@app.on_event("startup")
async def startup_event():
    print("🚀 Personal Finance Chatbot API starting up...")
    try:
        from lib.granite_model import get_granite_model
        model = get_granite_model()
        print(f"✅ IBM Granite model loaded successfully on {model.device}")
        print(f"✅ NLU analyzer available: {model.nlu_analyzer is not None}")
    except Exception as e:
        print(f"⚠️  Warning: Model loading failed: {e}")
        print("   The API will still run but AI features may not work properly.")
    
    print("🌟 API is ready! Visit http://localhost:8000/docs for API documentation")

if __name__ == "__main__":
    import uvicorn
    print("Starting Personal Finance Chatbot API...")
    print("Make sure to also run the Next.js frontend with: npm run dev")
    uvicorn.run(app, host="0.0.0.0", port=8000)
