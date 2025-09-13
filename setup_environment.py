import os
import sys
import subprocess
from pathlib import Path
import shutil

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    
    print(f"✅ Python {version.major}.{version.minor}.{version.micro} is compatible")
    return True

def check_node_version():
    """Check if Node.js is installed for Next.js frontend"""
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            version = result.stdout.strip()
            print(f"✅ Node.js {version} is available")
            return True
    except FileNotFoundError:
        pass
    
    print("⚠️  Node.js not found - Next.js frontend will not be available")
    print("   Install Node.js from https://nodejs.org/ to use the React frontend")
    return False

def check_gpu_support():
    """Check for CUDA GPU support"""
    try:
        import torch
        if torch.cuda.is_available():
            gpu_count = torch.cuda.device_count()
            gpu_name = torch.cuda.get_device_name(0) if gpu_count > 0 else "Unknown"
            print(f"🔥 CUDA GPU detected: {gpu_name} ({gpu_count} device(s))")
            return True
    except ImportError:
        pass
    
    print("💻 No CUDA GPU detected - using CPU for AI model")
    return False

def setup_environment_file():
    """Create .env file from template if it doesn't exist"""
    env_file = Path(".env")
    env_example = Path(".env.example")
    
    if not env_file.exists() and env_example.exists():
        shutil.copy(env_example, env_file)
        print("📝 Created .env file from template")
        print("   Edit .env to configure IBM Watson credentials (optional)")
    elif env_file.exists():
        print("✅ Environment file (.env) already exists")
    else:
        print("⚠️  No environment template found")

def create_model_cache_dir():
    """Create model cache directory"""
    cache_dir = Path("model_cache")
    cache_dir.mkdir(exist_ok=True)
    print(f"📁 Model cache directory: {cache_dir.absolute()}")

def install_pytorch():
    """Install PyTorch with appropriate backend"""
    print("\n🔥 PyTorch Installation")
    print("=" * 30)
    
    # Check if PyTorch is already installed
    try:
        import torch
        print(f"✅ PyTorch {torch.__version__} is already installed")
        
        if torch.cuda.is_available():
            print(f"   CUDA version: {torch.version.cuda}")
        else:
            print("   CPU-only version")
        return True
    except ImportError:
        pass
    
    # Ask user about GPU support
    gpu_choice = input("Do you have CUDA GPU support? (y/n): ").lower().strip()
    
    if gpu_choice in ['y', 'yes']:
        print("Installing PyTorch with CUDA support...")
        cmd = [
            sys.executable, "-m", "pip", "install", 
            "torch", "torchvision", "torchaudio", 
            "--index-url", "https://download.pytorch.org/whl/cu118"
        ]
    else:
        print("Installing PyTorch for CPU...")
        cmd = [
            sys.executable, "-m", "pip", "install", 
            "torch", "torchvision", "torchaudio", 
            "--index-url", "https://download.pytorch.org/whl/cpu"
        ]
    
    try:
        subprocess.run(cmd, check=True)
        print("✅ PyTorch installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install PyTorch: {e}")
        return False

def main():
    """Main setup function"""
    print("🤖 Personal Finance Chatbot - Environment Setup")
    print("=" * 55)
    
    # Check system requirements
    if not check_python_version():
        sys.exit(1)
    
    node_available = check_node_version()
    gpu_available = check_gpu_support()
    
    # Setup environment
    setup_environment_file()
    create_model_cache_dir()
    
    # Install PyTorch
    if not install_pytorch():
        sys.exit(1)
    
    print("\n🎉 Environment setup complete!")
    print("\nNext steps:")
    print("1. Edit .env file to add IBM Watson credentials (optional)")
    print("2. Run 'python deploy.py' to start the application")
    
    if node_available:
        print("3. Or run 'npm run dev' for Next.js frontend development")

if __name__ == "__main__":
    main()
