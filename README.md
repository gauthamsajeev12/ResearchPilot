🔬 ResearchPilot – Multi-Agent AI Research Assistant

ResearchPilot is an AI-powered web research assistant built using Python, FastAPI, and LangGraph. It automates the research process through a multi-agent workflow, transforming a user query into a structured research report supported by web sources and citations.

Instead of relying on a single LLM to perform the entire task, ResearchPilot coordinates specialized agents responsible for planning, researching, summarizing, writing, and verifying information.

✨ Key Features

* Multi-Agent Architecture: Specialized AI agents collaborate to complete research tasks.
* Intelligent Planning: Converts research questions into focused web search queries.
* Automated Web Research: Retrieves relevant information from multiple web sources using DuckDuckGo.
* Evidence-Based Summarization: Extracts key findings from retrieved sources.
* Cited Report Generation: Generates structured research reports with source references.
* AI-Powered Verification: Checks generated reports against retrieved source evidence.
* LangGraph Orchestration: Manages agent execution and shared workflow state.
* REST API: Provides research functionality through a FastAPI backend.
* Interactive Web Interface: Allows users to submit research questions and view generated reports.

🏗️ System Architecture

ResearchPilot follows a multi-agent workflow orchestrated using LangGraph.

             USER QUERY
                  |
                  ▼
           PLANNING AGENT
                  |
          Generate Search Queries
                  |
                  ▼
          RESEARCH AGENT
                  |
          DuckDuckGo Search
                  |
          Retrieve Web Sources
                  |
                  ▼
        SUMMARIZATION AGENT
                  |
          Extract Key Findings
                  |
                  ▼
           WRITING AGENT
                  |
          Generate Cited Report
                  |
                  ▼
          VERIFICATION AGENT
                  |
          Check Against Sources
                  |
                  ▼
             FINAL REPORT

Agent Responsibilities

Agent	Responsibility
Planning Agent	Breaks the research question into focused search queries.
Research Agent	Searches the web and collects relevant source snippets.
Summarization Agent	Extracts important findings from retrieved evidence.
Writing Agent	Generates a structured research report with citations.
Verification Agent	Reviews the report against retrieved source material.

🛠️ Technology Stack

Category	Technologies
Language	Python
Agent Orchestration	LangGraph
LLM Integration	OpenAI-compatible Chat Completions API
Web Search	DuckDuckGo
Backend	FastAPI
API Server	Uvicorn
Configuration	Python-dotenv
Frontend	HTML, CSS, JavaScript

⚙️ Workflow Details

1. Query Processing: The user submits a research question through the web interface.
2. Planning: The planning agent generates up to four targeted search queries.
3. Research: The research agent retrieves up to twelve distinct web sources.
4. Summarization: The summarization agent extracts evidence-linked findings.
5. Report Generation: The writing agent produces a structured report with citations.
6. Verification: The verification agent checks the generated report against the retrieved source snippets.
7. Output: The final research report is returned to the user.

📁 Project Structure

ResearchPilot/
│
├── agents/
│   ├── planner.py
│   ├── researcher.py
│   ├── summarizer.py
│   ├── writer.py
│   └── verifier.py
│
├── backend/
│   └── main.py
│
├── graph/
│   ├── state.py
│   └── workflow.py
│
├── tools/
│   └── web_search.py
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md

Note: The structure above represents the intended organization; adjust filenames to match the actual repository.

🚀 Getting Started

Prerequisites

* Python 3.10+
* API key for an OpenAI-compatible LLM provider
* Internet connection

1. Clone the Repository

git clone <YOUR_GITHUB_REPOSITORY_URL>
cd ResearchPilot

2. Create a Virtual Environment

python -m venv .venv

Activate it:

macOS / Linux

source .venv/bin/activate

Windows

.venv\Scripts\activate

3. Install Dependencies

pip install -r requirements.txt

4. Configure Environment Variables

Create a .env file in the project root:

OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=https://api.openai.com/v1
OPENAI_MODEL=gpt-4o-mini

You can configure another provider that supports the OpenAI chat-completions API by changing the base URL and model.

Security: Never commit your API key or .env file to GitHub.

5. Run the Application

From the project root:

uvicorn backend.main:app --reload

Open your browser:

http://127.0.0.1:8000

🔌 API Endpoints

Method	Endpoint	Description
GET	/api/health	Checks application health.
POST	/api/research	Executes the multi-agent research workflow.

Research Request

Endpoint:

POST /api/research

Request Body:

{
  "query": "Recent developments in Small Language Models and Edge AI"
}

The API processes the research question through the LangGraph workflow and returns the generated research output.

🧠 Core Concepts Demonstrated

This project explores practical AI engineering concepts:

* Multi-agent system design
* LLM orchestration using LangGraph
* Prompt engineering
* Tool integration and web search
* Shared state management
* Evidence-based generation
* AI-assisted verification
* REST API development
* Modular Python application architecture

⚠️ Limitations

* Search quality depends on DuckDuckGo results and internet availability.
* Report quality depends on the configured language model.
* AI-assisted verification does not guarantee factual accuracy.
* Generated citations should always be checked against their original sources.
* Important decisions should never rely solely on AI-generated research.

🔮 Future Improvements

* Add persistent LangGraph checkpoints.
* Implement automatic retries and failure recovery.
* Add source credibility scoring.
* Support multiple search providers.
* Implement streaming agent execution logs.
* Add research history and conversation memory.
* Introduce human-in-the-loop report approval.
* Add downloadable PDF research reports.
* Deploy the application using Docker.

👨‍💻 Author

Gautham Sajeev

Computer Science and Engineering Student | AI/ML Enthusiast

Interested in Generative AI, Large Language Models, AI Agents, and Edge AI.

⸻

⭐ If you find this project interesting, consider giving the repository a star!

ResearchPilot – From Questions to Evidence-Based Research.
