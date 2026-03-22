# ConvoAI Chatbot

A production-ready NLP-based chatbot implementing intent classification via TF-IDF vectorization and Logistic Regression locally. Designed with an aesthetic, modern UI and a clean FastAPI backend. Meets all constraints (No external APIs, modular architecture, correct fallback logic).

## Architecture
- **NLP Pipeline**: Tokenization, Stopwords Removal, and Lemmatization (NLTK)
- **Model**: TF-IDF + Logistic Regression (Scikit-Learn)
- **Backend Framework**: FastAPI
- **Frontend App**: Vanilla HTML/CSS/JS with an aesthetic Glassmorphism visual

## Setup Instructions

### 0. Ollama Requirements Setup
For the local **Hybrid Generative feature** to function securely without external APIs, you must execute a local Ollama server running a capable LLM (`mistral` by default).

1. Download Ollama natively for Mac/Apple Silicon from [ollama.com](https://ollama.com/download)
2. Run the background server natively on your terminal:
```bash
ollama run mistral
```
Leave it running! This maps to the `http://localhost:11434` API endpoint the backend resolves against for low-confidence predictive inputs.

### 1. Requirements & Model Training
First, install the Python libraries and map textual representations into a trained NLP model locally.

```bash
# Setup virtual environment
python3 -m venv venv
source venv/bin/activate

# Install Dependencies
pip install -r requirements.txt

# Train the intent model & download textual metrics
python backend/train_model.py
```

### 2. Launch FastAPI Logic

Start the backend environment allowing access to the frontend:
```bash
uvicorn backend.main:app --reload
```
The server interface will instantiate locally at `http://localhost:8000`.

### 3. Open UI

The web app requires no build process or framework setup to interact.
Run an HTTP server in the frontend directory:

```bash
cd frontend
python -m http.server 3000
```
Visit `http://localhost:3000` or double-click to open `frontend/index.html` via any web browser. You can visualize the generative state mappings via the top-right **Debug Toggle**.
