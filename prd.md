PRODUCT REQUIREMENTS DOCUMENT (PRD)

Project Title: Conversational AI Chatbot  
Domain: Signal Processing / Natural Language Processing  

--------------------------------------------------

1. PRODUCT OVERVIEW

1.1 Objective  
The objective of this project is to design and develop an intelligent conversational AI chatbot capable of:
- Understanding natural language queries  
- Identifying user intent  
- Maintaining conversational context  
- Generating meaningful and relevant responses  

The system will function as a domain-specific chatbot for academic and informational use cases.

--------------------------------------------------

1.2 Problem Statement  

Traditional systems:
- Cannot understand natural language effectively  
- Require structured input  
- Do not support conversational interaction  

This project addresses these limitations by implementing a chatbot using NLP and machine learning techniques.

--------------------------------------------------

1.3 Scope  

Included:
- Text-based chatbot interface  
- Intent classification using machine learning  
- Retrieval-based response generation  
- Basic context handling  

Not Included:
- Voice interaction  
- Cloud APIs (OpenAI, Gemini, etc.)  
- External paid services  

IMPORTANT CONSTRAINT:
All AI/ML models must run locally. No external API usage is allowed.

--------------------------------------------------

2. PRODUCT GOALS  

2.1 Primary Goals  
- Build a functional chatbot system  
- Achieve intent classification accuracy of ~85–92%  
- Provide response time < 1 second  

2.2 Secondary Goals  
- Ensure low memory usage  
- Maintain modular architecture  
- Enable future upgrades to advanced models  

--------------------------------------------------

3. TARGET USERS  

- Students (college-related queries)  
- Faculty (information assistance)  
- General users interacting with FAQ systems  

--------------------------------------------------

4. KEY FEATURES  

4.1 Natural Language Understanding (NLU)  
- Processes raw user input  
- Converts text into structured format  

4.2 Intent Classification  
- TF-IDF Vectorization  
- Logistic Regression classifier  

Example intents:
- Greeting  
- Goodbye  
- Course details  
- College enquiry  

4.3 Entity Recognition (Basic)  
- Extract key terms from user input  

4.4 Dialogue Management  
- Basic context tracking  
- Multi-turn conversation support  

4.5 Response Generation  

Implemented:
- Retrieval-based model using predefined dataset  

Future Scope:
- Generative models (LSTM / Transformer-based) using local models only  

4.6 User Interface  
- Web-based chat interface  
- Displays user input and chatbot response  

--------------------------------------------------

5. SYSTEM ARCHITECTURE  

Flow:

User Input  
→ Text Preprocessing  
→ Intent Classification  
→ Entity Extraction  
→ Context Tracking  
→ Response Selection  
→ Output to User  

--------------------------------------------------

6. TECHNICAL STACK  

Backend:
- Python  
- FastAPI (preferred) or Flask  

Libraries:
- NLTK / SpaCy  
- Scikit-learn  

Frontend:
- HTML, CSS, JavaScript  

--------------------------------------------------

7. DATA REQUIREMENTS  

Data Sources:
- Custom FAQ dataset  
- Open conversational datasets  

Preprocessing:
- Tokenization  
- Lowercasing  
- Stop-word removal  
- Lemmatization  
- TF-IDF vectorization  

Dataset Split:
- Training: 70%  
- Validation: 15%  
- Testing: 15%  

--------------------------------------------------

8. MODEL DESIGN  

Algorithm:
- Logistic Regression  

Training:
- Cross-Entropy Loss  
- Standard ML pipeline  

Evaluation Metrics:
- Accuracy  
- Precision  
- Recall  
- F1 Score  

--------------------------------------------------

9. EXPECTED RESULTS  

- Training Accuracy: 90–95%  
- Testing Accuracy: 85–92%  
- Response time < 1 second  
- Stable performance  

--------------------------------------------------

10. LIMITATIONS  

- Limited to predefined responses  
- No dynamic knowledge generation  
- Domain-specific performance  
- Limited context understanding  

--------------------------------------------------

11. FUTURE ENHANCEMENTS  

- Transformer-based local models (BERT, GPT-like)  
- Multi-language support  
- Voice interface  
- Integration with messaging platforms  

--------------------------------------------------

12. DEVELOPMENT PLAN  

Week 7–8:
- Model development and integration  

Week 9–10:
- Interface development and testing  

Week 11–12:
- Documentation and final review  

--------------------------------------------------