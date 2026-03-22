# Use official Python lightweight image optimally mapped natively
FROM python:3.12-slim

# Enforce working directory internally bounding states securely
WORKDIR /app

# Upgrade system dependencies cleanly parsing structural binaries
RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Map Python environments efficiently resolving boundaries
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# NLTK specific downloading mapping matrices correctly natively internally
RUN python -m nltk.downloader punkt punkt_tab stopwords wordnet

# Map source configurations flawlessly across containers
COPY . .

# Expose native runtime API endpoints tracking variables correctly
EXPOSE 8001

# Run the native entrypoint executing logic cleanly bounding Fast API limits
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "8001"]
