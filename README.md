# 🚀 OutreachAI Crew — AI-Powered Sales Outreach Automation

<p align="center">
  **Turn business insights into meaningful outreach.**
</p>

An AI-powered multi-agent sales intelligence platform built with **CrewAI, Google Gemini, and Streamlit**. It automates prospect research, business opportunity analysis, outreach strategy development, and personalized cold email generation.



---

## 🌟 Overview

OutreachAI crew is an intelligent sales outreach automation platform built using **CrewAI, Google Gemini, and Streamlit**.

Instead of manually researching companies and writing generic cold emails, OutreachIQ uses a collaborative team of AI agents to transform business research into relevant, evidence-based outreach.

It follows a structured workflow where each agent has a specialized responsibility, helping produce more informed and personalized sales communication.

## ✨ Key Features

- 🔍 **Intelligent Prospect Research** — Researches potential prospects and identifies documented business needs.
- 🎯 **Business Opportunity Analysis** — Connects prospect challenges with relevant business offerings.
- 🧠 **Outreach Strategy Generation** — Develops personalized outreach angles based on research findings.
- ✉️ **AI Email Generation** — Creates tailored cold emails using researched information.
- 📚 **Evidence-Based Research** — Captures supporting sources, facts, and research limitations.
- ✏️ **Editable Emails** — Review and refine generated email content before using it.
- 🖥️ **Interactive Dashboard** — A Streamlit interface for managing the outreach workflow.

## ⚙️ How It Works  

OutreachIQ uses three specialized AI agents working sequentially.

### 1. 🔍 Prospect Research Agent — ICP Scout

- Researches companies and potential prospects.
- Identifies business challenges and documented needs.
- Collects supporting evidence and source information.
- Highlights research limitations and verification status.

### 2. 🎯 Strategy Agent — Angle Strategist

- Analyzes prospect research.
- Identifies relevant business opportunities.
- Connects business needs with suitable offerings.
- Recommends a personalized outreach approach.

### 3. ✉️ Email Generation Agent — Email Writer

- Uses research and strategy outputs.
- Generates personalized cold emails.
- Creates relevant subject lines and email content.
- Produces editable outreach drafts.

### 🔄 Workflow

```text
       User Input
           │
           ▼
   Prospect Research
       (ICP Scout)
           │
           ▼
  Opportunity Analysis
    (Angle Strategist)
           │
           ▼
  Personalized Email
      (Email Writer)
           │
           ▼
     Final Output
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| CrewAI | Multi-agent orchestration |
| Google Gemini | LLM-powered reasoning and generation |
| Streamlit | Interactive web interface |
| Serper | Web search and prospect research |
| Website Scraping | Extracting website information |
| Pydantic | Structured data validation |

## 🏗️ Architecture

The platform follows a sequential multi-agent architecture.

- **Agent Layer:** Specialized agents handle research, strategy, and email generation.
- **Orchestration Layer:** CrewAI coordinates agents and task execution.
- **LLM Layer:** Google Gemini powers reasoning and content generation.
- **Research Layer:** Search and scraping tools provide external business information.
- **Presentation Layer:** Streamlit displays research, strategy, and generated emails.

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd YOUR_PROJECT_FOLDER
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key
SERPER_API_KEY=your_serper_api_key
```

Never commit your `.env` file or expose API keys publicly.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal.

## 💼 Business Use Cases

OutreachIQ can support:

- B2B sales prospecting
- Lead research and qualification
- Personalized cold email campaigns
- Business development
- Market and company research
- Sales workflow automation

## 🎯 Project Objectives

The primary objective is to demonstrate how multi-agent AI systems can automate a practical business workflow by combining research, reasoning, task orchestration, and content generation.

## 🔮 Future Enhancements

- CRM integration
- Prospect database and lead tracking
- Email campaign management
- Automated follow-up generation
- Human approval before sending emails
- Advanced lead scoring

## 👩‍💻 Author

**Prity Verma**

AI Engineer | Generative AI | Agentic AI

---

<p align="center">
  ⭐ If you find this project interesting, consider giving it a star!
</p>