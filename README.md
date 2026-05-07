# Medical Report Summarization Agent

## Overview
This project is an AI-based system designed to simplify complex medical reports into easy-to-understand insights.

The system extracts key medical entities and generates structured outputs to improve readability and accessibility for users.

---

## Features

- Simplifies medical reports into plain language
- Extracts key entities:
  - Symptoms
  - Diagnosis
  - Treatment
- Generates:
  - Summary
  - Key Findings
  - Suggested Follow-ups
- Interactive UI using Streamlit
- Download output as JSON
- Maintains session history

---

## Tech Stack

- Python 3.11
- FastAPI – Backend API
- Streamlit – Frontend UI
- LangGraph – Agent workflow orchestration
- Groq API (LLaMA 3.1) – LLM for processing
- Pandas – Data handling

---

## Setup Instructions

### 1. Download / Extract Project
Download the zip file and extract it.

---

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

Windows:
```bash
venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Setup Environment Variables

Create a `.env` file in the root directory and add:

```
GROQ_API_KEY=your_groq_api_key_here
```

---

### 5. Run Backend (FastAPI)

```bash
uvicorn app.api:app --reload
```

Backend will run at:
```
http://127.0.0.1:8000
```

---

### 6. Run Frontend (Streamlit)

Open a new terminal and run:

```bash
streamlit run app/ui.py
```

---

## How It Works

1. User inputs a medical report  
2. The system extracts entities (Symptoms, Diagnosis, Treatment)  
3. Extracted data is passed to the summarization module  
4. The LLM generates structured output:
   - Summary
   - Key Findings
   - Suggested Follow-ups  
5. Results are displayed in the UI  

---

## Project Structure

```
Medical_AI_Project/
│
├── app/
│   ├── services/
│   │   ├── entity_extractor.py
│   │   ├── summarizer.py
│   │
│   ├── utils/
│   │   ├── parser.py
│   │   ├── prompts.py
│   │
│   ├── agent.py
│   ├── api.py
│   ├── config.py
│   ├── main.py
│   ├── ui.py
│
├── data/
│   └── medical_data.csv
│
├── output/
│   └── results.csv
│
├── requirements.txt
├── README.md
├── .env.example
└── Report.pdf / docx
```

---

## 📊 Dataset

- Source: Medical Transcriptions Dataset (Kaggle)
- Contains ~5000 real-world medical reports
- Used for testing and evaluation (not for training)

---

## ⚠️ Notes

- Requires internet connection (uses Groq API)
- API key is required to run the project
- Do not share your `.env` file

---

## 🚀 Future Enhancements

- RAG (Retrieval-Augmented Generation)
- Medical knowledge base integration
- Fine-tuned domain-specific models
- Advanced evaluation metrics (ROUGE, BLEU)
- Deployment as a web application

---

## 👨‍💻 Author

Battula Karthikeya