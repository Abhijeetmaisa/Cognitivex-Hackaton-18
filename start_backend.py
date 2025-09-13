#!/usr/bin/env python3
"""
Startup script for the Personal Finance Chatbot backend
"""
import os
import sys
import subprocess
import time

def check_dependencies():
    """Check if required packages are installed"""
    required_packages = [
        'fastapi', 'uvicorn', 'transformers', 'torch', 'pydantic'
    ]
    
    missing_packages = []
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print(f"❌ Missing required packages: {', '.join(missing_packages)}")
        print("Please install them with: pip install -r requirements.txt")
        return False
    
    return True

def check_model_files():
    """Check if model files are accessible"""
    try:
        from lib.granite_model import get_granite_model
        print("🔍 Checking IBM Granite model...")
        model = get_granite_model()
        print(f"✅ Model loaded successfully on {model.device}")
        return True
    except Exception as e:
        print(f"⚠️  Model check failed: {e}")
        print("   The API will still start but AI features may not work.")
        return False

def main():
    print("🚀 Starting Personal Finance Chatbot Backend")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check model
    check_model_files()
    
    print("\n📡 Starting FastAPI server...")
    print("   Backend API: http://localhost:8000")
    print("   API Docs: http://localhost:8000/docs")
    print("   Health Check: http://localhost:8000/health")
    print("\n💡 Don't forget to start the frontend with: npm run dev")
    print("   Frontend: http://localhost:3000")
    print("\n" + "=" * 50)
    
    # Start the server
    try:
        import uvicorn
        uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    except KeyboardInterrupt:
        print("\n👋 Shutting down backend server...")
    except Exception as e:
        print(f"❌ Server error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
