# 🎓 CampusMate AI
### An Intelligent Multi-Agent College Assistant Using RAG

## 📌 Project Overview

CampusMate AI is a Python-based intelligent college
assistant designed to help students access college
information through natural language questions.

The system uses Retrieval-Augmented Generation (RAG)
and a multi-agent architecture to retrieve information
from college documents and generate relevant answers.

CampusMate runs locally using Ollama and Streamlit.

## 🎯 Project Objectives

- Provide quick access to college information.
- Answer questions from uploaded PDF documents.
- Calculate student attendance percentages.
- Calculate CGPA using course credits and grade points.
- Display document sources for answers.
- Maintain chatbot conversation history.
- Reduce the effort required to search college documents.

## 🚀 Features

1. AI-powered college chatbot
2. Six-agent architecture
3. Retrieval-Augmented Generation
4. PDF document uploading
5. Attendance calculator
6. CGPA calculator
7. Hybrid document retrieval
8. Source citations
9. Chat history
10. Local deployment

## 🤖 Multi-Agent Architecture

CampusMate uses six agents:

### 1. Router Agent
Classifies questions into document questions,
calculations, or general conversations.

### 2. Answerer Agent
Generates answers using retrieved document content.

### 3. Calculator Agent
Performs attendance and CGPA calculations.

### 4. Verifier Agent
Checks whether generated answers are supported
by retrieved documents.

### 5. Chat Agent
Handles greetings and general conversations.

### 6. Rewrite Agent
Processes follow-up questions.

Note: Some routing is handled by deterministic
rules in the orchestrator.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| Ollama | Local LLM service |
| Llama 3.2:1b | Language model |
| ChromaDB | Vector database |
| LangChain | RAG integrations |
| HuggingFace Embeddings | Text embeddings |
| BM25 | Keyword retrieval |
| Cross-Encoder | Document reranking |
| Git and GitHub | Version control |

## 📂 Main Project Files

- `app.py`: Streamlit chatbot interface
- `agents.py`: AI agent implementations
- `orchestrator.py`: Agent coordination
- `llm.py`: Ollama model connection
- `retriever.py`: Document retrieval
- `ingest.py`: Document ingestion
- `config.py`: Project configuration
- `evaluate.py`: Evaluation script
- `college_rules.txt`: Sample attendance rules
- `requirements.txt`: Python dependencies
- `run.bat`: Local application launcher

## 💻 Installation

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd campusmate
```

Replace the repository URL with your actual GitHub URL.

### 2. Create a Virtual Environment

```powershell
python -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```powershell
python -m pip install -r requirements.txt
```

### 4. Install Ollama

Install Ollama and download the required model:

```powershell
ollama pull llama3.2:1b
```

Ensure Ollama is running.

### 5. Prepare the Document Database

Run the project's document ingestion script
after placing the required sample documents
in the expected locations.

```powershell
python ingest.py
```

The ingestion script and required document paths
must be verified before using this command.

### 6. Start CampusMate

Run:

```powershell
streamlit run app.py
```

Alternatively, use the provided `run.bat`
launcher after completing the local setup.

### 7. Open the Application

Open:

http://localhost:8501

## 🧪 Example Questions

### Attendance Rules

Question:
What is the minimum attendance requirement?

Expected answer:
75%, based on the sample college rules.

### Attendance Calculator

Question:
I attended 40 out of 50 classes.
Calculate my attendance percentage.

Expected answer:
80%.

### CGPA Calculator

Question:
Calculate my CGPA for two courses:
4 credits with grade point 9,
and 3 credits with grade point 8.

Expected answer:
8.57.

### Document Question Answering

Upload a PDF containing readable text,
select the document, and ask a question
whose answer appears in the PDF.

CampusMate should provide a relevant answer
with document source information.

## ✅ Testing

Seven core Streamlit features were manually
tested successfully:

1. College attendance rules
2. Attendance calculation
3. CGPA calculation
4. PDF uploading
5. PDF question answering
6. Source citations
7. Chat history

Automated evaluation is available through:

```powershell
python evaluate.py final
```

Evaluation metrics include:

- Retrieval hit rate
- Keyword match rate
- Response latency

Final numerical results should be added
after reviewing the evaluation output.

## 🚀 Deployment

CampusMate currently supports local deployment
on a Windows computer.

The application uses:
- Streamlit for the interface
- Ollama for local AI inference
- ChromaDB for document retrieval

A working local environment is required.

Public cloud deployment is not included
in the current project scope.

## ⚠️ Limitations

- Local model responses may be slow.
- Answer quality depends on retrieved documents.
- Scanned PDFs may require OCR.
- College rules must be verified before official use.
- The current application is intended for local demonstration.

## 🔮 Future Enhancements

- Android application
- Student login system
- Personalized attendance tracking
- Timetable integration
- College notification system
- Improved multilingual support
- Optional cloud deployment

## 👨‍💻 Developer

**Vishnu**

Project: CampusMate AI

## 📄 Project Purpose

Developed as an academic AI project
demonstrating multi-agent systems,
Retrieval-Augmented Generation,
local language models, and document-based
question answering.