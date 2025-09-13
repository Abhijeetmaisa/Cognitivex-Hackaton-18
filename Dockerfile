FROM python:3.11-slim

# Set working directory
WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements first for better caching
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Install PyTorch CPU version for smaller image
RUN pip install --no-cache-dir torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

# Copy application code
COPY . .

# Create model cache directory
RUN mkdir -p ./model_cache

# Expose ports
EXPOSE 8000 8501 3000

# Set environment variables
ENV PYTHONPATH=/app
ENV MODEL_CACHE_DIR=/app/model_cache
ENV MODEL_DEVICE=cpu

# Default command
CMD ["python", "deploy.py"]
