FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy pycore and requirements first (for caching)
COPY pycore/ /app/pycore/
COPY backend/requirements.txt /app/requirements.txt

# Install Python dependencies
RUN pip install --no-cache-dir -r /app/requirements.txt

# Copy backend source
COPY backend/ /app/

# pycore is a local package, already in /app/pycore
# Set PYTHONPATH so `from pycore.core import ...` resolves correctly
ENV PYTHONPATH=/app

# Expose port
EXPOSE 8000

# Run the backend
CMD ["python", "-m", "uvicorn", "src.main:app", "--host", "0.0.0.0", "--port", "8000"]
