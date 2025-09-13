@echo off
REM Added Windows batch script for deployment

echo 🤖 Personal Finance Chatbot - Quick Start
echo ==========================================

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Python is required but not installed.
    pause
    exit /b 1
)

REM Install dependencies
echo 📦 Installing dependencies...
pip install -r requirements.txt

REM Check for CUDA support
set /p cuda_support="Do you have CUDA GPU support? (y/n): "
if /i "%cuda_support%"=="y" (
    echo 🔥 Installing PyTorch with CUDA support...
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
) else (
    echo 💻 Installing PyTorch for CPU...
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
)

REM Start the application
echo 🚀 Starting Personal Finance Chatbot...
python deploy.py

pause
