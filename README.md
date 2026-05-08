# Aira — AI-Powered Enrollment Assistant

<p align="left">
  <img src="https://img.shields.io/badge/FastAPI-0.115-green?style=for-the-badge&logo=fastapi" />
  <img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python" />
  <img src="https://img.shields.io/badge/SQLite-Database-lightgrey?style=for-the-badge&logo=sqlite" />
  <img src="https://img.shields.io/badge/Ollama-Local_LLM-black?style=for-the-badge" />
  <img src="https://img.shields.io/badge/FAISS-Vector_Search-purple?style=for-the-badge" />
  <img src="https://img.shields.io/badge/License-Apache_2.0-blue?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Status-Active_Development-orange?style=for-the-badge" />
</p>

---

## Overview

**Aira** is an AI-powered enrollment assistant designed for educational institutes, training centers, and colleges. It automates student engagement through conversational AI — qualifying leads, recommending courses, and managing follow-up workflows without manual intervention.

The project is currently in active prototype development, combining a modular FastAPI backend, local LLM inference via Ollama, and a vector memory layer to deliver intelligent, context-aware enrollment conversations at scale.

---

## Why Aira?

Enrollment teams at educational institutes face a common challenge: high inquiry volume, inconsistent follow-ups, and limited capacity to personally engage every prospective student. Aira addresses this by acting as an always-available AI enrollment assistant — one that understands student intent, collects and qualifies leads intelligently, and guides prospective students toward the right course.

Built with privacy and cost efficiency in mind, Aira uses locally hosted LLMs through Ollama — avoiding third-party API dependencies while keeping inference costs near zero.

---

## Features

### AI Conversation Engine
- Human-like, intent-aware enrollment conversations
- Adaptive questioning to understand student goals and background
- AI-assisted course recommendations based on student profile

### Lead Intelligence
- Automated lead collection and qualification
- Lead tracking and status management
- Follow-up workflow automation via email

### System & Infrastructure
- Modular FastAPI backend architecture
- Admin dashboard for lead monitoring
- Background scheduler for automated tasks
- Experimental vector memory integration (FAISS + Sentence Transformers)
- Local LLM inference — no external API required

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | FastAPI, Python 3.12 |
| Database | SQLite |
| AI / NLP | Ollama, Sentence Transformers, FAISS |
| Frontend | HTML, CSS, Jinja2 |
| Automation | SMTP Email, Background Scheduler |

---

## Supported Local Models

Aira is tested with the following models via [Ollama](https://ollama.com):

- `qwen2.5:7b`
- `llama3`
- `mistral`
- `gemma`

Using locally hosted models ensures full data privacy and eliminates per-token API costs — making Aira suitable for cost-sensitive deployments.

---

## Project Structure

```
aira/
│
├── main.py              # Application entry point
├── db.py                # Database layer
├── extract.py           # Data extraction utilities
├── ai.py                # AI conversation engine
├── recommend.py         # Course recommendation logic
├── followup.py          # Follow-up automation
├── scheduler.py         # Background task scheduler
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── start.sh
├── .env
│
└── templates/
    ├── index.html       # Chatbot interface
    ├── admin.html       # Admin dashboard
    └── login.html       # Authentication page
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/aira.git
cd aira
```

### 2. Create and Activate a Virtual Environment

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Set Up Ollama

Install Ollama from [https://ollama.com](https://ollama.com), then pull and run a supported model:

```bash
ollama run qwen2.5:7b
# or
ollama run llama3
```

### 5. Run the Application

```bash
uvicorn main:app --reload
```

Open in your browser: [http://127.0.0.1:8000](http://127.0.0.1:8000)

### 6. Run the Background Scheduler

In a separate terminal:

```bash
python scheduler.py
```

---

## API Reference

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Main chatbot interface |
| `/chat` | POST | AI conversation endpoint |
| `/recommend` | POST | Course recommendation |
| `/admin` | GET | Admin dashboard |
| `/leads` | GET | Lead management view |

---

## Development Status

| Module | Status |
|---|---|
| Conversational AI Assistant | ✅ Prototype Ready |
| Lead Management System | ✅ Functional |
| Course Recommendation Engine | 🔧 In Development |
| Email Follow-up Automation | 🔧 In Progress |
| Admin Dashboard | 🔧 In Development |
| Vector Memory System | 🧪 Experimental |
| WhatsApp Automation | 📋 Planned |
| SaaS Multi-tenant Architecture | 📋 Planned |
| Cloud Deployment | 📋 Planned |

---

## Roadmap

- [ ] WhatsApp automation workflows
- [ ] Retrieval-Augmented Generation (RAG) for institute-specific knowledge
- [ ] Improved contextual memory across sessions
- [ ] PostgreSQL migration for production readiness
- [ ] Dockerized deployment workflow
- [ ] Role-based authentication
- [ ] Multi-user SaaS architecture
- [ ] Enhanced analytics dashboard
- [ ] Advanced follow-up sequences with scheduling logic
- [ ] Real-time communication workflows

---

## Contributing

Contributions are welcome. If you'd like to report a bug, suggest a feature, or submit a pull request, please open an issue first to discuss the proposed change.

---

## Author

**Vyshnav**

Just someone who finds AI genuinely fascinating — and builds things to figure out how far it can go. Aira is one of those experiments: part learning project, part real product, entirely driven by curiosity about what conversational AI can do in the real world.

- GitHub: [@vyshhnv](https://github.com/vyshhnv)
- LinkedIn: [in/vyshnavt](https://www.linkedin.com/in/vyshnavt/)
- X: [@vsy936](https://x.com/vsy936)

---

## License

Licensed under the **Apache License 2.0**.

```
Copyright 2026 Vyshnav

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

    http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
```
