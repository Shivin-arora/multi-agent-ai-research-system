<div align="center">

# 🤖 Autonomous Sequential Multi-Agent AI Research System

### An AI-powered multi-agent system for autonomous web research, information synthesis, report generation, and quality evaluation.

<br/>

![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-Multi--Agent-green)
![Gemini](https://img.shields.io/badge/LLM-Google%20Gemini-4285F4?logo=google)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![Tavily](https://img.shields.io/badge/Search-Tavily-orange)
![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup-Web%20Scraping-59666C)
![Semantic Scholar](https://img.shields.io/badge/Semantic%20Scholar-Academic%20Research-1857B6)
![World Bank](https://img.shields.io/badge/World%20Bank-Statistics-0071BC)

</div>

---

## 📌 Overview

**Autonomous Sequential Multi-Agent AI Research System** is an intelligent research automation platform that leverages multiple specialized AI agents to perform end-to-end research with minimal human intervention.

The system takes a research topic as input and autonomously performs web searches, extracts relevant information, identifies research gaps, conducts additional domain-specific research, generates comprehensive reports, and evaluates the quality of the generated content.

Built using **Python, LangChain, Google Gemini, Tavily, and Streamlit**, the system follows a sequential multi-agent architecture in which each agent is responsible for a specialized research task.

Instead of relying on a single LLM call, the system distributes research responsibilities across multiple agents to achieve a more structured and comprehensive research workflow.

---

## ✨ Key Features

- 🤖 **Multi-Agent Architecture:** Specialized AI agents collaborate to complete different stages of the research process.
- 🔍 **Automated Web Search:** Discovers relevant and recent information using Tavily Search API.
- 🌐 **Web Content Extraction:** Scrapes and extracts detailed content from relevant web pages.
- 🧠 **Autonomous Research Coordination:** Dynamically determines whether additional research is required.
- 📚 **Academic Research:** Retrieves scientific papers and research publications using Semantic Scholar API.
- 📰 **News Research:** Retrieves recent news, announcements, and industry developments.
- 📊 **Statistical Research:** Fetches economic and development indicators using the World Bank API.
- ✍️ **Automated Report Generation:** Generates structured and comprehensive research reports using Google Gemini.
- 🧐 **AI-Powered Critic:** Evaluates reports, identifies unsupported claims, and provides improvement feedback.
- 📈 **Progress Tracking:** Tracks execution progress across different research stages.
- ⚙️ **Error Handling:** Captures errors at individual stages of the research pipeline.
- 🖥️ **Interactive Dashboard:** Provides a Streamlit-based interface for conducting research.

---

## 🏗️ System Architecture

The system consists of five specialized AI agents coordinated through a sequential research pipeline.

### Agent Workflow

```mermaid
flowchart TD
    A["User Research Topic"] --> P["Pipeline Orchestrator"]

    P --> B["Web Search Agent"]
    B --> C["Web Reader Agent"]
    B --> D["Research Coordinator"]

    P -.-> C
    P -.-> D

    D --> E["Academic Search"]
    D --> F["News Research"]
    D --> G["Statistical Research"]

    C --> H["Writer Agent"]
    D --> H

    E --> H
    F --> H
    G --> H

    H --> I["Research Report"]
    I --> J["Critic Agent"]
    J --> K["Quality Score & Feedback"]
```

### 🔹 1. Web Search Agent

- Searches the web for recent and relevant information about the given research topic.
- Retrieves article titles, URLs, and content snippets.
- Uses Tavily Search API to discover relevant information sources.

### 🔹 2. Web Reader Agent

- Selects relevant URLs from the initial search results.
- Scrapes web pages to obtain detailed information.
- Extracts clean textual content using BeautifulSoup.
- Provides deeper context for subsequent research stages.

### 🔹 3. Autonomous Research Coordinator

Acts as the decision-making component of the research workflow.

- Analyzes the initial search results.
- Determines whether additional research is necessary.
- Autonomously selects relevant research tools.
- Can select multiple tools depending on the research topic.
- Avoids unnecessary repetition of general web searches.

**Available Research Capabilities:**

| Research Tool | API / Technology | Purpose |
|:---|:---|:---|
| Academic Search | Semantic Scholar API | Retrieves academic papers and scientific studies. |
| News Research | Tavily API | Retrieves recent news and industry developments. |
| Statistical Research | World Bank API | Retrieves economic and development statistics. |

### 🔹 4. Writer Agent

- Synthesizes information collected from all research stages.
- Generates detailed and structured research reports.
- Organizes reports into introduction, key findings, conclusion, and sources.
- Includes relevant source URLs.
- Avoids inventing facts, statistics, or citations.

### 🔹 5. Critic Agent

- Evaluates the generated research report against the collected research.
- Identifies unsupported claims and statistics.
- Detects missing citations.
- Checks whether important research findings have been omitted.
- Provides a quality score, strengths, and areas for improvement.

---

## 🔄 Research Pipeline

The entire research process is orchestrated through a sequential pipeline.

| Stage | Component | Progress |
|:---:|:---|:---:|
| 1 | Web Search Agent | 15% |
| 2 | Web Reader Agent | 35% |
| 3 | Research Coordinator | 55% |
| 4 | Writer Agent | 80% |
| 5 | Critic Agent | 100% |

Each stage receives the relevant information from previous stages and contributes to the final research output.

---

## 🛠️ Technology Stack

| Technology | Purpose |
|:---|:---|
| Python | Core programming language |
| LangChain | Agent creation and orchestration |
| Google Gemini | Large Language Model |
| Tavily API | Web search and news research |
| Semantic Scholar API | Academic research |
| World Bank API | Statistical data retrieval |
| BeautifulSoup | Web scraping and HTML parsing |
| Requests | HTTP requests and API integration |
| Streamlit | Interactive web application |
| Python Dotenv | Environment variable management |

---

## 📁 Project Structure

```text
autonomous-multi-agent-ai-research-system/
│
├── agents.py
│
├── tools.py
│
├── pipeline.py
│
├── app.py
│
├── requirements.txt
│
├── .env.example
│
├── .gitignore
│
├── README.md
│
└── screenshots/
    ├── dashboard.png
    ├── research_output.png
    └── critic_feedback.png
```

### File Descriptions

| File | Description |
|:---|:---|
| `agents.py` | Defines the Search Agent, Reader Agent, Research Coordinator, Writer Chain, and Critic Chain. |
| `tools.py` | Implements web search, web scraping, academic search, news research, and statistical research tools. |
| `pipeline.py` | Orchestrates sequential agent execution and manages research state, progress, and errors. |
| `app.py` | Implements the Streamlit user interface. |
| `requirements.txt` | Contains the project dependencies. |
| `.env.example` | Provides a template for required environment variables. |
| `.gitignore` | Excludes sensitive and unnecessary files from version control. |

---

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Shivin-arora/multi-agent-ai-research-system.git

cd multi-agent-ai-research-system
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the root directory.

Add the following API credentials:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

**Note:** Semantic Scholar and World Bank integrations currently use public API endpoints and do not require API keys in this implementation.

### 5. Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

---

## 🔑 API Resources

The project integrates multiple external services for information retrieval.

| Service | Resource |
|:---|:---|
| Google Gemini | [Google AI Studio](https://aistudio.google.com/) |
| Tavily Search | [Tavily](https://tavily.com/) |
| Semantic Scholar | [Semantic Scholar API](https://www.semanticscholar.org/product/api) |
| World Bank | [World Bank API Documentation](https://datahelpdesk.worldbank.org/knowledgebase/topics/125589-developer-information) |

---

## 📸 Application Screenshots

### Research Dashboard

Add a screenshot of the Streamlit application.

![Research Dashboard](screenshots/dashboard.png)

### Generated Research Report

Add a screenshot showing the generated research report.

![Research Output](screenshots/research_output.png)

### Critic Evaluation

Add a screenshot showing the critic's evaluation, quality score, and feedback.

![Critic Feedback](screenshots/critic_feedback.png)

---

## 🚀 Future Enhancements


- [ ] Implement LangGraph for advanced stateful multi-agent orchestration.
- [ ] Introduce iterative Writer-Critic feedback loops for automatic report refinement.
- [ ] Enable parallel execution of independent research tasks to improve efficiency.
- [ ] Implement source credibility verification and automated citation validation.

---

## 🧠 Learning Outcomes

Through this project, I explored and implemented:

- **Multi-Agent AI Architecture:** Designing specialized LLM-powered agents using LangChain, implementing tool calling, and enabling autonomous tool selection.

- **Workflow Orchestration:** Building sequential multi-agent pipelines and managing information flow between agents.

- **Research Automation & LLM Integration:** Integrating multiple external research APIs, applying prompt engineering, and generating structured research reports.

- **AI Evaluation & Application Development:** Implementing AI-based report evaluation and feedback mechanisms, and developing interactive AI applications using Streamlit.

---

## 🔒 Security

- API credentials are stored in environment variables.
- The `.env` file is excluded from version control.
- Never commit API keys, credentials, or other sensitive information.
- Use `.env.example` as a template for configuring the application.

---

## 👨‍💻 Author

**SHIVIN ARORA**

- GitHub: @Shivin-arora
- LinkedIn: www.linkedin.com/in/shivin-arora

---

<div align="center">

### ⭐ If you find this project interesting, consider giving it a star!

**Built with Python, LangChain, Google Gemini, and Agentic AI.**

</div>
