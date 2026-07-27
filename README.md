# 🤖 AI Portfolio Agent

An **Agentic AI-powered Personal Portfolio & Resume Assistant** built using **LangChain**, **FastAPI**, **MongoDB**, and **RAG (Retrieval-Augmented Generation)**.

Instead of a traditional portfolio website, this project enables recruiters, hiring managers, and visitors to interact with an AI assistant that can answer questions about my resume, projects, skills, experience, certifications, and GitHub repositories.

---

## ✨ Features

* 📄 AI-powered Resume Assistant
* 💼 Project Explorer
* 🛠️ Skills & Technology Assistant
* 🎓 Education & Experience Assistant
* 🏆 Certifications & Achievements
* 🔗 GitHub Repository Assistant
* 📞 Contact Information Assistant
* 🧠 Retrieval-Augmented Generation (RAG)
* 🤖 Multi-Agent Architecture
* ⚡ FastAPI Backend
* 🍃 MongoDB Integration

---

## 🏗️ Architecture

```text
                 User
                   │
                   ▼
            FastAPI Backend
                   │
                   ▼
           Supervisor Agent
                   │
      ┌────────────┼────────────┐
      │            │            │
 Resume Agent  Project Agent  GitHub Agent
      │            │            │
 Resume Tool   Project Tool  GitHub Tool
      │            │            │
      └────────────┼────────────┘
                   │
          MongoDB + RAG Layer
                   │
      Resume • Projects • Skills
      Experience • Certificates
```

---

## 📂 Project Structure

```text
AI-Portfolio-Agent/
│
├── backend/
│   ├── agents/
│   ├── tools/
│   ├── database/
│   ├── rag/
│   ├── prompts/
│   ├── models/
│   ├── data/
│   ├── app.py
│   ├── config.py
│   └── supervisor.py
│
├── frontend/
│
├── .env
├── README.md
└── pyproject.toml
```

---

## 🛠️ Tech Stack

### Backend

* Python
* FastAPI
* LangChain
* MongoDB
* ChromaDB
* Sentence Transformers

### AI

* Agentic AI
* RAG (Retrieval-Augmented Generation)
* Tool Calling
* Multi-Agent System

### Frontend

* React
* Vite
* Tailwind CSS

---

## 🤖 Agents

### Resume Agent

Handles questions related to:

* Resume
* Skills
* Education
* Experience
* Achievements

### Project Agent

Provides detailed information about:

* Personal Projects
* Architecture
* Tech Stack
* Features
* Challenges
* Future Improvements

### GitHub Agent

Answers questions about:

* Repositories
* Open Source Projects
* Source Code Links

### Contact Agent

Provides:

* Email
* LinkedIn
* GitHub
* Portfolio Links

### Supervisor Agent

Routes each user query to the appropriate specialised agent.

---

## 🧰 Tools

* Resume Tool
* Project Tool
* GitHub Tool
* Contact Tool
* Search Tool

---

## 🗄️ Database

MongoDB stores structured information such as:

* Projects
* Skills
* Education
* Experience
* Certifications
* Contact Information
* Social Links

---

## 📚 RAG Pipeline

The RAG pipeline processes:

* Resume PDF
* Project Documentation
* Skills
* Experience
* Certificates

Pipeline:

```text
Documents
    │
    ▼
Document Loader
    │
    ▼
Text Splitter
    │
    ▼
Embeddings
    │
    ▼
Chroma Vector Database
    │
    ▼
Retriever
    │
    ▼
LLM Response
```

---

## 🚀 Getting Started

### Clone the Repository

```bash
git clone https://github.com/<your-username>/AI-Portfolio-Agent.git
cd AI-Portfolio-Agent
```

### Create a Virtual Environment

```bash
uv venv
source .venv/bin/activate
```

### Install Dependencies

```bash
uv sync
```

### Configure Environment Variables

Create a `.env` file:

```env
MONGODB_URI=mongodb://localhost:27017
DATABASE_NAME=portfolio_ai

OPENAI_API_KEY=your_api_key
```

### Start the Backend

```bash
uv run uvicorn backend.app:app --reload
```

---

## 📌 Example Questions

* Tell me about yourself.
* What projects have you built?
* Explain your AI Catering Assistant.
* What technologies do you know?
* Show your GitHub repositories.
* What is your educational background?
* What are your strongest skills?
* How can I contact you?

---

## 🎯 Future Enhancements

* Resume ATS Analysis
* Voice Assistant
* Live GitHub Integration
* Interview Preparation Agent
* Career Recommendation Agent
* Resume Upload & Review
* Admin Dashboard
* Deployment on Cloud

---

## 👩‍💻 Author

**Archita Garg**

Computer Science Student | AI & Backend Developer

* GitHub: https://github.com/archita-garg02
* LinkedIn: *(Add your LinkedIn profile)*
* Email: *(Add your email address)*

---

## 📄 License

This project is licensed under the MIT License.

Feel free to fork, explore, and contribute.
