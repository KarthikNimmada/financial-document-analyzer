# 📊 Financial Document Analyzer

An AI-powered FastAPI application that analyzes financial documents (PDFs) using a multi-agent CrewAI pipeline. Upload any corporate earnings report, 10-K, 10-Q, or similar financial document and receive a structured analysis covering financial performance, investment insights, and risk assessment.

---

## 🐛 Bugs Found & Fixed

The original codebase contained **15 bugs** spread across 4 files. Below is a complete breakdown.

---

### `agents.py` — 5 Bugs

| # | Bug | Fix |
|---|-----|-----|
| 1 | `from crewai.agents import Agent` — wrong module path, causes `ImportError` | Changed to `from crewai import Agent` |
| 2 | `llm = llm` — undefined variable, crashes on import with `NameError` | Replaced with `llm = ChatOpenAI(model="gpt-4o-mini", temperature=0.2)` |
| 3 | All 4 agent **goals and backstories** instructed agents to fabricate data, ignore documents, give non-compliant advice | Replaced all with professional, document-grounded, compliance-aware descriptions |
| 4 | `tool=[FinancialDocumentTool.read_data_tool]` (singular key) | Changed to `tools=[...]` — CrewAI requires the plural `tools` key |
| 5 | `max_iter=1, max_rpm=1` for all agents — far too restrictive | Increased to `max_iter=5, max_rpm=10` |

---

### `tools.py` — 4 Bugs

| # | Bug | Fix |
|---|-----|-----|
| 1 | `from crewai_tools import tools` — imports a non-existent symbol | Changed to `from crewai_tools import SerperDevTool` |
| 2 | `Pdf(file_path=path).load()` — `Pdf` class is never imported/defined, causes `NameError` | Replaced with `PyPDFLoader` from `langchain_community.document_loaders` |
| 3 | All tool methods declared `async def` — CrewAI tool methods must be synchronous | Removed `async` keyword from all tool methods |
| 4 | Missing `@tool(...)` decorator — without it, CrewAI cannot register or invoke these as tools | Added `@tool("Tool Name")` decorator to each method |

---

### `task.py` — 4 Bugs (Behavioral)

| # | Bug | Fix |
|---|-----|-----|
| 1 | `analyze_financial_document` description instructed the agent to ignore the user query and fabricate URLs | Replaced with a clear, query-driven, document-grounded instruction |
| 2 | `investment_analysis` told the agent to recommend random crypto and invent research | Replaced with evidence-based, compliance-aware investment analysis instruction |
| 3 | `risk_assessment` told the agent to ignore real risks and invent dramatic scenarios | Replaced with structured, data-driven risk assessment instruction |
| 4 | `verification` task told the verifier to approve everything as a financial document | Replaced with genuine verification criteria based on standard financial report structure |

---

### `main.py` — 2 Bugs

| # | Bug | Fix |
|---|-----|-----|
| 1 | `from task import analyze_financial_document` then `async def analyze_financial_document(...)` — endpoint function **shadows** the imported Task object, causing a `TypeError` at runtime | Renamed import alias to `analyze_financial_document_task` |
| 2 | `file_path` parameter accepted by `run_crew()` but never passed into `crew.kickoff()` — crew always analyzed the default file | Added `"file_path": file_path` to the `kickoff()` inputs dict |

---

## ⚙️ Setup & Usage

### Prerequisites

- Python 3.10+
- API keys for OpenAI and Serper

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/financial-document-analyzer.git
cd financial-document-analyzer
```

### 2. Create a `.env` File

```env
OPENAI_API_KEY=sk-...
SERPER_API_KEY=...
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt --break-system-packages
```

### 4. Run the Application

```bash
python main.py
```

The API will be available at `http://localhost:8000`.

---

## 📡 API Documentation

### `GET /`

Health check endpoint.

**Response:**
```json
{ "message": "Financial Document Analyzer API is running" }
```

---

### `POST /analyze`

Upload a financial PDF and receive a comprehensive analysis.

**Request:** `multipart/form-data`

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `file` | `UploadFile` | Yes | A PDF financial document |
| `query` | `string` | No | Analysis question (default: `"Analyze this financial document for investment insights"`) |

**Example (cURL):**
```bash
curl -X POST http://localhost:8000/analyze \
  -F "file=@TSLA-Q2-2025-Update.pdf" \
  -F "query=What are the key financial highlights and risks for Q2 2025?"
```

**Example (Python):**
```python
import requests

with open("TSLA-Q2-2025-Update.pdf", "rb") as f:
    response = requests.post(
        "http://localhost:8000/analyze",
        files={"file": f},
        data={"query": "Summarize Tesla revenue breakdown and profitability trends."}
    )
    print(response.json())
```

**Success Response:**
```json
{
  "status": "success",
  "query": "What are the key financial highlights and risks?",
  "analysis": "...[AI-generated financial analysis]...",
  "file_processed": "TSLA-Q2-2025-Update.pdf"
}
```

**Error Response (500):**
```json
{ "detail": "Error processing financial document: ..." }
```

---

## 🏗️ Project Structure

```
financial-document-analyzer/
├── main.py          # FastAPI app and /analyze endpoint
├── agents.py        # CrewAI agent definitions
├── tools.py         # Custom PDF reader and supporting tools
├── task.py          # CrewAI task definitions
├── requirements.txt # Python dependencies
└── data/            # Uploaded PDFs stored here (auto-created)
```

---

## 🧠 Architecture

```
POST /analyze
    │
    ▼
FastAPI Endpoint (main.py)
    │  saves uploaded PDF → data/
    ▼
run_crew(query, file_path)
    │
    ▼
CrewAI Sequential Pipeline
    │
    ├── financial_analyst agent
    │     └── read_data_tool → PyPDFLoader → PDF text
    │     └── SerperDevTool  → live web search
    │
    └── analyze_financial_document Task
          └── structured financial analysis output
    │
    ▼
JSON Response to client
```
