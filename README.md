# Aira – AI-Powered Course Advisor & Lead Intelligence Platform

<p align="left">

<img src="https://img.shields.io/badge/FastAPI-0.115-green?style=for-the-badge&logo=fastapi" />
<img src="https://img.shields.io/badge/Python-3.12-blue?style=for-the-badge&logo=python" />
<img src="https://img.shields.io/badge/SQLite-Database-lightgrey?style=for-the-badge&logo=sqlite" />
<img src="https://img.shields.io/badge/Ollama-Local_LLM-black?style=for-the-badge" />
<img src="https://img.shields.io/badge/FAISS-Vector_Search-purple?style=for-the-badge" />
<img src="https://img.shields.io/badge/Status-Active_Development-orange?style=for-the-badge" />
<img src="https://img.shields.io/badge/License-Apache_2.0-blue?style=for-the-badge" />

</p>

Aira is an AI-powered conversational platform designed for educational institutes to streamline student guidance, lead qualification, course recommendations, and admission workflows.

The platform combines conversational AI, intelligent lead extraction, recommendation systems, and automation workflows into a unified admission assistance solution.

---

# Current Features

- AI-powered conversational course advisor
- Human-like assistant interactions
- Intelligent lead collection and qualification
- Adaptive questioning flow
- Intent-aware conversation handling
- AI-assisted course recommendation engine
- Lead tracking and management
- Admin dashboard for monitoring leads
- Background scheduler for follow-up workflows
- Modular FastAPI backend architecture
- Experimental vector-memory integration
- Local LLM inference using Ollama

---

# Tech Stack

## Backend
- FastAPI
- Python
- SQLite

## AI & NLP
- Ollama
- Local Open-Source LLMs
- Sentence Transformers
- FAISS Vector Search

## Frontend
- HTML
- Jinja2 Templates

## Automation
- SMTP Email Automation
- Background Scheduler

---

# Supported Local Models

The platform is currently being tested with locally running models through Ollama, including:

- Qwen
- Llama 3
- Mistral
- Gemma

---

# Project Structure

```bash
project/
│
├── main.py
├── db.py
├── extract.py
├── ai.py
├── recommend.py
├── followup.py
├── scheduler.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── start.sh
├── .env
│
├── templates/
│   ├── index.html
│   ├── admin.html
│   └── login.html
```

---

# Installation

## Clone Repository

```bash
git clone https://github.com/your-username/aira.git
cd aira
```

---

## Create Virtual Environment

```bash
python -m venv venv
```

---

## Activate Environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / Mac

```bash
source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Ollama Setup

Install Ollama:

- https://ollama.com

Run a model locally:

```bash
ollama run qwen2.5:7b
```

or

```bash
ollama run llama3
```

---

# Run Application

```bash
uvicorn main:app --reload
```

Open:

```text
http://127.0.0.1:8000
```

---

# Run Scheduler

Open another terminal:

```bash
python scheduler.py
```

---

# Admin Dashboard

```text
/admin
```

---

# Development Status

| Module | Status |
|---|---|
| AI Conversational Assistant | Working Prototype |
| Lead Management System | Working Prototype |
| Course Recommendation Engine | In Development |
| Email Follow-up Automation | In Progress |
| WhatsApp Automation | Planned |
| Admin Dashboard | In Development |
| Vector Memory System | Experimental |
| Docker Setup | Pending Optimization |
| Cloud Deployment | Planned |
| SaaS Architecture | Planned |

---

# Planned Improvements

The project is currently under active development. Upcoming improvements include:

- WhatsApp automation workflows
- Advanced email follow-up sequences
- Improved AI memory and contextual understanding
- Dockerized deployment workflow
- Cloud deployment pipeline
- Enhanced analytics dashboard
- Multi-user SaaS architecture
- Role-based authentication
- PostgreSQL migration
- Production-grade background workers
- Real-time communication workflows

---

# Vision

Aira is being developed as a scalable AI-powered admission assistance platform capable of helping educational institutes automate student engagement, improve lead conversion workflows, and provide intelligent course guidance.

---

# Author

### Vyshnav

Exploring:
- AI Systems
- Conversational AI
- Intelligent Automation
- AI Product Engineering
- Applied Generative AI

---

# Disclaimer

This project is currently under active development and intended for learning, experimentation, and portfolio demonstration purposes.
