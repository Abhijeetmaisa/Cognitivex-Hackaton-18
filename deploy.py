import subprocess
import sys
import os
import time
import threading
from pathlib import Path

def install_dependencies():
    """Install required Python dependencies"""
    print("📦 Installing Python dependencies...")
    try:
        subprocess.run([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"], check=True)
        print("✅ Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error installing dependencies: {e}")
        return False
    return True

def check_model_availability():
    """Check if the Granite model can be loaded"""
    print("🧠 Checking IBM Granite model availability...")
    try:
        from transformers import AutoTokenizer
        model_path = "ibm-granite/granite-3.3-2b-instruct"
        tokenizer = AutoTokenizer.from_pretrained(model_path)
        print("✅ Granite model is accessible!")
        return True
    except Exception as e:
        print(f"⚠️  Warning: Granite model check failed: {e}")
        print("   The model will be downloaded on first use.")
        return True  # Continue anyway

def start_fastapi_server():
    """Start the FastAPI backend server"""
    print("🚀 Starting FastAPI backend server...")
    try:
        # Change to the project directory
        os.chdir(Path(__file__).parent)
        
        # Start FastAPI server
        subprocess.run([
            sys.executable, "-m", "uvicorn", 
            "main:app", 
            "--host", "0.0.0.0", 
            "--port", "8000", 
            "--reload"
        ], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting FastAPI server: {e}")
    except KeyboardInterrupt:
        print("\n🛑 FastAPI server stopped.")

def start_streamlit_app():
    """Start the Streamlit frontend"""
    print("🎨 Starting Streamlit frontend...")
    try:
        # Wait a moment for FastAPI to start
        time.sleep(3)
        
        # Change to the project directory
        os.chdir(Path(__file__).parent)
        
        # Start Streamlit
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", 
            "streamlit_app.py", 
            "--server.port", "8501",
            "--server.address", "0.0.0.0"
        ], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting Streamlit: {e}")
    except KeyboardInterrupt:
        print("\n🛑 Streamlit app stopped.")

def start_nextjs_dev():
    """Start the Next.js development server"""
    print("⚛️  Starting Next.js development server...")
    try:
        # Wait a moment for FastAPI to start
        time.sleep(3)
        
        # Start Next.js dev server
        subprocess.run(["npm", "run", "dev"], check=True)
    except subprocess.CalledProcessError as e:
        print(f"❌ Error starting Next.js server: {e}")
    except KeyboardInterrupt:
        print("\n🛑 Next.js server stopped.")

def main():
    """Main deployment function"""
    print("🤖 Personal Finance Chatbot Deployment")
    print("=" * 50)
    
    # Install dependencies
    if not install_dependencies():
        return
    
    # Check model availability
    check_model_availability()
    
    # Ask user which frontend to use
    print("\nChoose your frontend:")
    print("1. Streamlit (Original design)")
    print("2. Next.js (Modern React interface)")
    print("3. Both (FastAPI + Streamlit + Next.js)")
    
    choice = input("\nEnter your choice (1/2/3): ").strip()
    
    if choice == "1":
        # Start FastAPI in background thread
        fastapi_thread = threading.Thread(target=start_fastapi_server, daemon=True)
        fastapi_thread.start()
        
        # Start Streamlit in main thread
        start_streamlit_app()
        
    elif choice == "2":
        # Start FastAPI in background thread
        fastapi_thread = threading.Thread(target=start_fastapi_server, daemon=True)
        fastapi_thread.start()
        
        # Start Next.js in main thread
        start_nextjs_dev()
        
    elif choice == "3":
        print("\n🚀 Starting all services...")
        print("📍 Access points:")
        print("   - FastAPI Backend: http://localhost:8000")
        print("   - FastAPI Docs: http://localhost:8000/docs")
        print("   - Streamlit UI: http://localhost:8501")
        print("   - Next.js UI: http://localhost:3000")
        print("\nPress Ctrl+C to stop all services.")
        
        # Start FastAPI in background
        fastapi_thread = threading.Thread(target=start_fastapi_server, daemon=True)
        fastapi_thread.start()
        
        # Start Streamlit in background
        streamlit_thread = threading.Thread(target=start_streamlit_app, daemon=True)
        streamlit_thread.start()
        
        # Start Next.js in main thread
        start_nextjs_dev()
    else:
        print("❌ Invalid choice. Please run the script again.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n🛑 Deployment stopped by user.")
    except Exception as e:
        print(f"\n❌ Deployment error: {e}")
