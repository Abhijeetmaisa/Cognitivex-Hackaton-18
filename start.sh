#!/bin/bash

echo "🤖 Personal Finance Chatbot - Quick Start"
echo "=========================================="

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is required but not installed."
    exit 1
fi

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "❌ pip3 is required but not installed."
    exit 1
fi

# Install dependencies
echo "📦 Installing dependencies..."
pip3 install -r requirements.txt

# Check if user wants to install PyTorch with CUDA
read -p "Do you have CUDA GPU support? (y/n): " cuda_support
if [[ $cuda_support == "y" || $cuda_support == "Y" ]]; then
    echo "🔥 Installing PyTorch with CUDA support..."
    pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu118
else
    echo "💻 Installing PyTorch for CPU..."
    pip3 install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
fi

# Start the application
echo "🚀 Starting Personal Finance Chatbot..."
python3 deploy.py
