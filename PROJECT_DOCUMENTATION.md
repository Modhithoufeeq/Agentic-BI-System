# 📊 Agentic Business Intelligence System — Complete Project Documentation

> **Version:** 1.0.0  
> **Author:** Modhithoufeeq  
> **GitHub:** https://github.com/Modhithoufeeq/Agentic-BI-System  
> **License:** MIT  

---

## 📑 Table of Contents

1. [What is This Project?](#1-what-is-this-project)
2. [Core Features Explained](#2-core-features-explained)
3. [How the System Works](#3-how-the-system-works)
4. [Project Structure](#4-project-structure)
5. [Technology Stack](#5-technology-stack)
6. [Every File Explained](#6-every-file-explained)
7. [How to Run](#7-how-to-run)
8. [API Endpoints](#8-api-endpoints)
9. [Agent System Deep Dive](#9-agent-system-deep-dive)
10. [Services Behind the Scenes](#10-services-behind-the-scenes)
11. [Deployment Options](#11-deployment-options)
12. [Configuration Guide](#12-configuration-guide)
13. [Use Cases](#13-use-cases)
14. [Future Enhancements](#14-future-enhancements)
15. [Troubleshooting](#15-troubleshooting)

---

## 1. What is This Project?

The **Agentic Business Intelligence System** is an **AI-powered platform** that lets you ask business questions in natural language (plain English) and get intelligent answers, insights, and reports automatically.

### The Problem It Solves

Traditional Business Intelligence (BI) systems like PowerBI, Tableau, or Excel require:
- Technical knowledge of SQL or query languages
- Manual dashboard creation
- Time-consuming data analysis
- Expensive data analysts

### The Solution

This system replaces all that complexity with a simple interface:
- **Speak naturally** — Ask questions in plain English
- **Get instant answers** — AI agents work together to understand and respond
- **Automated insights** — The system finds patterns you might miss
- **Smart reports** — Generate professional reports automatically

### Simple Example

```
You type: "What are the sales trends for the last quarter?"

System internally:
1. Planner Agent classifies this as a "trend_analysis" query
2. Creates steps: parse_query → identify_data → execute_analysis → time_series → forecasting → format_results → validate_output
3. Executor runs the analysis (queries database or uses services)
4. Analyzer checks the quality and extracts insights
5. Returns: {"trend": "increasing", "percentage": 15.5, "insights": ["Sales are trending upward"]}
```

---

## 2. Core Features Explained

### Feature 1: Natural Language Query Processing
- Ask questions in any way you want
- The system automatically classifies your query type
- Supports: data analysis, trend analysis, comparisons, anomaly detection

### Feature 2: Automated Insight Generation
The system can automatically discover:
- **Trends** — Is revenue going up or down? By how much?
- **Anomalies** — Any unusual patterns or outliers in your data?
- **Correlations** — Do two metrics move together?
- **Predictions** — What might happen next based on historical data?

### Feature 3: Smart Report Generation
Generate professional reports with:
- Multiple sections (executive summary, detailed analysis, recommendations)
- Charts and visualizations
- Multiple export formats (PDF, DOCX, HTML)
- Reusable templates

### Feature 4: Multi-Agent Architecture
Five specialized AI agents work together:
- **Planner Agent** — Planning and strategy
- **Executor Agent** — Execution and data processing
- **Analyzer Agent** — Quality control and validation
- **Validator Agent** — Verification and testing
- **Memory Agent** — Context and history retention

### Feature 5: Vector Search
- Semantic search across documents (finds meaning, not just keywords)
- Embedding-based similarity matching
- Useful for searching through business documents, reports, and notes

### Feature 6: Interactive Dashboard
- Streamlit-based web interface
- No coding required to use
- Visual interface for queries, insights, and reports

---

## 3. How the System Works

### High-Level Architecture

```
User Request (via API or Dashboard)
         │
         ▼
┌─────────────────────────────────────────────┐
│            FastAPI Web Server                 │
│  Handles HTTP requests, routing, security    │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│           Orchestrator Agent                 │
│  🧠 The "brain" that coordinates everything │
└──┬──────────┬──────────┬──────────┬────────┘
   │          │          │          │
   ▼          ▼          ▼          ▼
┌──────┐ ┌────────┐ ┌────────┐ ┌────────┐
│Plan  │ │Execute │ │Analyze │ │Memory  │
│Agent │ │ Agent  │ │ Agent  │ │ Agent  │
└──┬───┘ └───┬────┘ └───┬────┘ └───┬────┘
   │         │          │          │
   └─────────┴──────────┴──────────┘
             │
             ▼
┌─────────────────────────────────────────────┐
│           Core Services Layer                │
│                                              │
│  ┌──────────┐ ┌──────────┐ ┌─────────────┐  │
│  │   SQL    │ │  Vector  │ │    LLM      │  │
│  │ Service  │ │ Service  │ │   Service   │  │
│  └──────────┘ └──────────┘ └─────────────┘  │
│  ┌──────────┐ ┌──────────┐ ┌─────────────┐  │
│  │Analytics │ │  Tools   │ │  Dashboard  │  │
│  │ Service  │ │  Layer   │ │  Service    │  │
│  └──────────┘ └──────────┘ └─────────────┘  │
└─────────────────────────────────────────────┘
```

### Step-by-Step Request Flow

**Step 1: User sends a request**
- Via REST API (`POST /query/`)
- Or via Streamlit Dashboard (web UI)

**Step 2: FastAPI receives the request**
- Validates the input
- Routes to the correct handler (query, insights, or reports)
- Passes to Orchestrator Agent

**Step 3: Orchestrator coordinates agents**

```
Orchestrator.process_query("Sales trends Q4"):
  1. Call Planner → creates execution plan
  2. Call Executor → executes the plan
  3. Call Analyzer → validates and refines results
  4. Calculate confidence score
  5. Return combined result
```

**Step 4: Planner Agent creates a plan**

```
Planner.create_plan("Sales trends Q4"):
  1. Classify query: "trend_analysis"
  2. Generate steps: [parse, identify_data, time_series, forecasting, format, validate]
  3. Identify data sources: ["sales_database"]
  4. Estimate complexity: "medium"
  5. Estimate time: 15 seconds
  6. Identify risks: []
  7. Return plan
```

**Step 5: Executor Agent runs the plan**

```
Executor.execute_plan(plan):
  For each step in plan:
    - parse_query → understand the question
    - identify_data → find relevant data
    - query_database → run SQL or use services
    - analyze → perform analysis
    - generate_insights → extract meaningful insights
  Return results
```

**Step 6: Analyzer Agent validates results**

```
Analyzer.analyze_results(results, query):
  1. Assess query relevance (how well does answer match question?)
  2. Assess data quality (is data complete, accurate, timely?)
  3. Extract insights (find key findings)
  4. Generate recommendations (what to do next)
  5. Calculate confidence score
```

**Step 7: Response returned to user**
- With query results, confidence score, processing time
- Available as JSON via API or visualized in Dashboard

---

## 4. Project Structure

```
Agentic-BI-System/
│
├── 📂 app/                          # Main application code
│   ├── 📂 agents/                   # AI Agent implementations
│   │   ├── planner.py               # Query planning & decomposition
│   │   ├── executor.py              # Task execution & data processing
│   │   ├── analyzer.py              # Result analysis & validation
│   │   ├── orchestrator.py          # Agent coordination hub
│   │   ├── memory_agent.py          # Context & memory management
│   │   ├── validator_agent.py       # Quality assurance
│   │   ├── planner_agent.py         # Alternative planner implementation
│   │   └── executor_agent.py        # Alternative executor implementation
│   ├── 📂 api/                      # FastAPI route handlers
│   │   ├── query.py                 # Query processing endpoints
│   │   ├── insights.py              # Insight generation endpoints
│   │   ├── reports.py               # Report generation endpoints
│   │   └── dashboard.py             # Dashboard support
│   ├── 📂 memory/                   # Memory management
│   │   ├── short_term.py            # Short-term memory (current session)
│   │   └── long_term.py             # Long-term memory (persistent)
│   ├── 📂 models/                   # Pydantic data models
│   │   ├── agent_state.py           # Agent state tracking
│   │   ├── insight_model.py         # Insight request/response models
│   │   ├── query_model.py           # Query request/response models
│   │   └── report_model.py          # Report models
│   ├── 📂 prompts/                  # LLM prompt templates
│   │   ├── planner_prompt.txt       # Prompt for planner agent
│   │   ├── executor_prompt.txt      # Prompt for executor agent
│   │   └── validator_prompt.txt     # Prompt for validator agent
│   ├── 📂 services/                 # Core business services
│   │   ├── llm_service.py           # LLM integration (OpenAI, mock)
│   │   ├── sql_service.py           # Database query service
│   │   ├── vector_service.py        # Vector search & embeddings
│   │   ├── vector_db_service.py     # Vector database service
│   │   └── analytics_service.py     # Analytics engine
│   ├── 📂 tools/                    # Utility tools
│   │   ├── sql_tool.py              # SQL execution tool
│   │   ├── python_tool.py           # Python execution tool
│   │   └── visualization_tool.py    # Chart generation tool
│   ├── 📂 utils/                    # Configuration & logging
│   │   ├── config.py                # Settings management
│   │   └── logger.py                # Logging configuration
│   └── main.py                      # FastAPI entry point
│
├── 📂 config/                       # Configuration files
│   └── env.yaml                     # Environment configuration
│
├── 📂 dashboards/                   # Dashboard applications
│   └── 📂 streamlit/                # Streamlit UI dashboard
│       ├── app.py                   # Dashboard application
│       └── requirements.txt         # Dashboard dependencies
│
├── 📂 deployment/                   # Deployment configurations
│   ├── 📂 docker/                   # Docker deployment
│   │   ├── Dockerfile               # Docker image definition
│   │   └── docker-compose.yml       # Multi-container setup
│   ├── 📂 k8s/                      # Kubernetes deployment
│   │   └── deployment.yaml          # K8s manifest
│   └── 📂 terraform/                # Infrastructure as Code
│
├── 📂 monitoring/                   # Monitoring tools
│   ├── agent_logs.py                # Agent activity logging
│   ├── alerts.py                    # Alert management
│   └── performance_metrics.py       # Performance tracking
│
├── 📂 orchestration/                # Task orchestration
│   ├── airflow_dag.py               # Apache Airflow DAGs
│   └── scheduler.py                 # Task scheduling
│
├── 📂 pipelines/                    # Data pipelines
│   ├── ingestion.py                 # Data ingestion pipeline
│   ├── transformation.py            # Data transformation
│   └── embedding_pipeline.py        # Vector embedding generation
│
├── 📂 scripts/                      # Utility scripts
│   └── run_demo.py                  # Demo script
│
├── .env.example                     # Environment variables template
├── .gitignore                       # Git ignore rules
├── Makefile                         # Automation commands
├── pyproject.toml                   # Python project metadata
├── requirements.txt                 # Python dependencies
├── README.md                        # Quick-start guide
└── PROJECT_DOCUMENTATION.md         # This document
```

---

## 5. Technology Stack

### Backend Framework
| Technology | Version | Purpose |
|------------|---------|---------|
| Python | 3.10+ | Core programming language |
| FastAPI | 0.104+ | Web framework for APIs |
| Uvicorn | 0.24+ | ASGI server |
| Pydantic | 2.0+ | Data validation & settings |

### AI & Machine Learning
| Technology | Purpose |
|------------|---------|
| OpenAI API | LLM integration for intelligent responses |
| Sentence-Transformers | Text embeddings for vector search |
| LangChain | LLM application framework |

### Data & Storage
| Technology | Purpose |
|------------|---------|
| SQLAlchemy | Database ORM |
| SQLite | Development database |
| NumPy | Numerical computing |
| Pandas | Data manipulation & analysis |

### Visualization
| Technology | Purpose |
|------------|---------|
| Matplotlib | Static chart generation |
| Plotly | Interactive charts |
| Streamlit | Web dashboard UI |

### Deployment
| Technology | Purpose |
|------------|---------|
| Docker | Containerization |
| Kubernetes | Container orchestration |
| Docker Compose | Multi-container management |

### Monitoring & Orchestration
| Technology | Purpose |
|------------|---------|
| Apache Airflow | Workflow orchestration |
| Prometheus | Metrics collection |
| Python JSON Logger | Structured logging |

---

## 6. Every File Explained

### Main Application (app/)

| File | What It Does | Key Classes/Functions |
|------|-------------|----------------------|
| `main.py` | Starts the FastAPI server, registers routes, handles startup/shutdown | `FastAPI app`, `startup_event()`, `health_check()` |
| `agents/orchestrator.py` | The brain of the system - coordinates all agents | `OrchestratorAgent`, `process_query()`, `generate_insights()` |
| `agents/planner.py` | Creates execution plans for queries | `PlannerAgent`, `create_plan()`, `_classify_query()` |
| `agents/executor.py` | Executes plans using services and tools | `ExecutorAgent`, `execute_plan()`, `_query_database()` |
| `agents/analyzer.py` | Validates results and extracts insights | `AnalyzerAgent`, `analyze_results()`, `_assess_data_quality()` |
| `agents/validator_agent.py` | Quality assurance checks | `ValidatorAgent`, `validate()`, `_check_completeness()` |
| `agents/memory_agent.py` | Stores and retrieves context | `MemoryAgent`, `store()` |
| `api/query.py` | Handles query requests | `process_query()`, `process_batch_queries()` |
| `api/insights.py` | Handles insight generation | `generate_insights()`, `list_insights()` |
| `api/reports.py` | Handles report generation | `generate_report()`, `export_report()` |
| `models/query_model.py` | Defines query data structures | `QueryRequest`, `QueryResponse`, `QueryHistory` |
| `models/insight_model.py` | Defines insight data structures | `InsightRequest`, `Insight`, `InsightResponse` |
| `models/report_model.py` | Defines report data structures | `ReportRequest`, `ReportSection`, `ReportResponse` |
| `services/llm_service.py` | Connects to OpenAI or uses mock | `LLMService`, `generate()` |
| `services/sql_service.py` | Executes database queries | `SQLService`, `execute_query()`, `validate_query()` |
| `services/vector_service.py` | Manages vector embeddings | `VectorService`, `similarity_search()` |
| `services/analytics_service.py` | Performs data analytics | `AnalyticsService`, `fetch_insights()`, `calculate_kpis()` |
| `tools/visualization_tool.py` | Creates charts | `VisualizationTool`, `generate_chart()`, `create_dashboard()` |
| `utils/config.py` | Manages application settings | `Settings`, `validate_settings()` |
| `utils/logger.py` | Logging configuration | `setup_logger()`, `log_query_processing()` |

### Configuration & Deployment

| File | What It Does |
|------|-------------|
| `config/env.yaml` | Environment settings (dev/prod) |
| `.env.example` | Template for environment variables |
| `deployment/docker/Dockerfile` | How to build the Docker image |
| `deployment/docker/docker-compose.yml` | Run with Docker (single command) |
| `deployment/k8s/deployment.yaml` | Deploy to Kubernetes cluster |

### Monitoring & Orchestration

| File | What It Does |
|------|-------------|
| `monitoring/agent_logs.py` | Track what agents are doing |
| `monitoring/alerts.py` | Send alerts for issues |
| `monitoring/performance_metrics.py` | Track system performance |
| `orchestration/airflow_dag.py` | Schedule complex workflows |
| `orchestration/scheduler.py` | Simple task scheduling |

### Pipelines

| File | What It Does |
|------|-------------|
| `pipelines/ingestion.py` | Bring data into the system |
| `pipelines/transformation.py` | Transform/clean data |
| `pipelines/embedding_pipeline.py` | Create vector embeddings |

---

## 7. How to Run

### Method 1: Direct Python (Simplest)

```bash
# Step 1: Install Python 3.10+ if not already installed
# Step 2: Open terminal/command prompt
# Step 3: Navigate to project folder
cd Agentic-BI-System

# Step 4: Create virtual environment (recommended)
python -m venv venv

# Step 5: Activate virtual environment
# On Windows:
venv\Scripts\activate
# On Mac/Linux:
source venv/bin/activate

# Step 6: Install dependencies
pip install -r requirements.txt

# Step 7: Run the server
uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload

# Step 8: Open in browser
# http://localhost:8002      → Welcome message
# http://localhost:8002/docs → API documentation (Swagger UI)
# http://localhost:8002/health → Health check
```

### Method 2: Using Make (Easy)

```bash
make install    # Install dependencies
make run        # Start the server
make demo       # Run demo script
make clean      # Clean up files
```

### Method 3: Using Docker

```bash
# Build and run
docker-compose -f deployment/docker/docker-compose.yml up -d

# Stop
docker-compose -f deployment/docker/docker-compose.yml down
```

### Method 4: Using Streamlit Dashboard

```bash
# In a new terminal:
cd dashboards/streamlit
pip install -r requirements.txt
streamlit run app.py
```

### Test It's Working

Open a new terminal and run:
```bash
# Check health
curl http://localhost:8002/health

# Should return: {"status": "healthy"}

# Check system status
curl http://localhost:8002/status

# Should return something like:
# {"status": "operational", "active_agents": 3, ...}
```

---

## 8. API Endpoints

### Complete API Reference

| Method | URL | Description | Example Call |
|--------|-----|-------------|--------------|
| GET | `/` | Welcome page | `curl http://localhost:8002/` |
| GET | `/health` | Health check | `curl http://localhost:8002/health` |
| GET | `/status` | System status | `curl http://localhost:8002/status` |
| POST | `/query/` | Ask a question | See below |
| POST | `/query/batch` | Ask multiple questions | See below |
| GET | `/query/history` | See past queries | `curl http://localhost:8002/query/history` |
| GET | `/query/types` | See supported query types | `curl http://localhost:8002/query/types` |
| POST | `/insights/` | Generate insights | See below |
| GET | `/insights/` | List all insights | `curl http://localhost:8002/insights/` |
| POST | `/insights/validate` | Check insight quality | See below |
| POST | `/reports/` | Create a report | See below |
| GET | `/reports/` | List all reports | `curl http://localhost:8002/reports/` |
| GET | `/reports/templates` | See report templates | `curl http://localhost:8002/reports/templates` |
| POST | `/reports/export/{id}` | Export a report | See below |

### Example API Calls

**Ask a Business Question:**
```bash
curl -X POST "http://localhost:8002/query/" \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the sales trends for Q4?"}'
```

**Generate Insights from Data:**
```bash
curl -X POST "http://localhost:8002/insights/" \
  -H "Content-Type: application/json" \
  -d '{"data_source": "sales_database", "insight_type": "trend"}'
```

**Generate a Business Report:**
```bash
curl -X POST "http://localhost:8002/reports/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Q4 Sales Performance Report",
    "sections": ["executive_summary", "sales_trends", "recommendations"],
    "data_sources": ["sales_db"],
    "format": "pdf"
  }'
```

**Process Multiple Queries at Once:**
```bash
curl -X POST "http://localhost:8002/query/batch" \
  -H "Content-Type: application/json" \
  -d '[
    {"query": "What are the sales trends for Q4?"},
    {"query": "Analyze customer churn rate"}
  ]'
```

---

## 9. Agent System Deep Dive

### Planner Agent (`app/agents/planner.py`)

The Planner is like a **project manager**. It decides HOW to answer a question.

**What it does:**
1. **Classifies the query** — Determines what type of question it is
2. **Generates steps** — Creates a step-by-step plan
3. **Identifies data sources** — Figures out where to find the data
4. **Estimates complexity** — Is this simple, medium, or complex?
5. **Identifies risks** — Are there any potential problems?

**Query Classification Logic:**
```
"trend" or "growth" or "decline" → trend_analysis
"compare" or "vs" or "versus"   → comparison
"anomaly" or "outlier"           → anomaly_detection
Anything else                    → data_analysis
```

**Example Plan Output:**
```python
{
    "query": "What are the sales trends for Q4?",
    "query_type": "trend_analysis",
    "steps": [
        "parse_query", "identify_data", "execute_analysis",
        "time_series", "forecasting", "format_results", "validate_output"
    ],
    "data_sources": ["sales_database"],
    "complexity": "medium",
    "estimated_time": 15.0,
    "risks": []
}
```

### Executor Agent (`app/agents/executor.py`)

The Executor is like a **worker**. It does the actual work.

**What it does:**
1. **Parses the query** — Understands what to do
2. **Identifies data** — Finds the right data sources
3. **Queries database** — Runs SQL queries
4. **Analyzes data** — Performs calculations
5. **Generates insights** — Extracts meaningful information

**Step Execution:**
```
For each step in the plan:
  If step == "parse_query":     → Understand the question
  If step == "identify_data":   → Find data sources
  If step == "query_database":  → Run SQL query
  If step == "analyze":         → Perform analysis
  If step == "generate_insights": → Extract insights
  Else:                         → Execute generic step
```

### Analyzer Agent (`app/agents/analyzer.py`)

The Analyzer is like a **quality inspector**. It checks if the results are good.

**What it does:**
1. **Assesses relevance** — Does the answer actually answer the question?
2. **Checks data quality** — Is the data complete, accurate, recent?
3. **Extracts insights** — Finds key findings
4. **Generates recommendations** — Suggests actions to take
5. **Calculates confidence** — How sure is the system about this answer?

**Quality Score Calculation:**
- Data found? → +0.8 to confidence
- Analysis performed? → +0.9 to confidence
- Insights generated? → +0.85 to confidence
- Average = final confidence score

### Memory Agent (`app/agents/memory_agent.py`)

The Memory Agent is like a **notebook**. It remembers things.

- Stores key-value pairs
- Can retrieve stored information
- Supports both short-term (session) and long-term (persistent) memory

### Validator Agent (`app/agents/validator_agent.py`)

The Validator is like a **tester**. It verifies everything works.

- Checks completeness (is the result fully formed?)
- Checks accuracy (is the result correct?)
- Checks timeliness (was it completed on time?)

---

## 10. Services Behind the Scenes

### SQL Service (`app/services/sql_service.py`)

**Purpose:** Interact with databases

**Capabilities:**
- Execute SELECT queries
- Execute INSERT/UPDATE/DELETE queries
- Validate query safety (prevents dangerous operations)
- Get table schemas
- List available tables
- Mock data generation for testing

**Safety Checks:**
- Blocks DROP, DELETE (without SELECT), ALTER statements
- Validates basic SQL syntax
- Checks for dangerous keywords

### Vector Service (`app/services/vector_service.py`)

**Purpose:** Find similar documents using AI

**Capabilities:**
- Generate vector embeddings from text
- Search for similar documents (semantic search)
- Add documents to index
- Batch embedding generation
- Cosine similarity calculations

**How it works:**
1. Convert text to numbers (embeddings)
2. Compare embeddings using cosine similarity
3. Return most similar documents

### LLM Service (`app/services/llm_service.py`)

**Purpose:** Connect to Large Language Models

**Capabilities:**
- Text generation using OpenAI API
- Mock generation for testing (no API key needed)
- Batch text generation

**Providers:**
- `mock` — Built-in, no API key needed (default)
- `openai` — Uses OpenAI API (requires API key)

### Analytics Service (`app/services/analytics_service.py`)

**Purpose:** Business analytics and KPIs

**Capabilities:**
- Generate business insights
- Calculate Key Performance Indicators (KPIs)
- Forecast future trends

**Sample KPIs:**
- Revenue: $225,000
- Customers: 1,950
- Churn Rate: 8%
- Lifetime Value (LTV): $5,000
- Customer Acquisition Cost (CAC): $150

### Visualization Tool (`app/services/visualization_tool.py`)

**Purpose:** Create charts and dashboards

**Supported Chart Types:**
- Bar charts (vertical/horizontal)
- Line charts
- Pie charts
- Scatter plots
- Histograms
- Heatmaps
- Box plots

---

## 11. Deployment Options

### Option 1: Local Development (easiest)

```bash
uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload
```
Best for: Testing, development, personal use

### Option 2: Docker (recommended for production)

```bash
# Build the Docker image
docker build -f deployment/docker/Dockerfile -t agentic-bi-system .

# Run the container
docker run -d -p 8002:8002 agentic-bi-system

# Or use Docker Compose
docker-compose -f deployment/docker/docker-compose.yml up -d
```
Best for: Consistent deployment across environments

### Option 3: Kubernetes (for scaling)

```bash
# Apply Kubernetes deployment
kubectl apply -f deployment/k8s/deployment.yaml

# Check status
kubectl get pods -l app=agentic-bi-system
kubectl get services agentic-bi-service
```
Best for: Production with high traffic, auto-scaling needs

### Option 4: Cloud Deployment

**To deploy on cloud (AWS, GCP, Azure):**
1. Build Docker image and push to container registry
2. Use Kubernetes service (EKS, GKE, AKS)
3. Set up load balancer and domain
4. Configure SSL/TLS certificate
5. Set up monitoring and logging

---

## 12. Configuration Guide

### Environment Variables (`.env` file)

| Variable | Default | What It Does | Example |
|----------|---------|--------------|---------|
| `API_HOST` | `0.0.0.0` | Server IP address | `127.0.0.1` |
| `API_PORT` | `8002` | Server port | `8002` |
| `DATABASE_URL` | `sqlite:///business_intelligence.db` | Database connection | `postgresql://user:pass@localhost/db` |
| `LLM_PROVIDER` | `mock` | AI model provider | `openai` |
| `OPENAI_API_KEY` | (empty) | Your OpenAI key | `sk-...` |
| `LOG_LEVEL` | `INFO` | How detailed logs are | `DEBUG` |
| `CONFIDENCE_THRESHOLD` | `0.7` | Minimum confidence (0-1) | `0.85` |
| `MAX_AGENT_ITERATIONS` | `5` | Max agent processing steps | `10` |
| `ENABLE_AUTH` | `false` | Turn on authentication | `true` |
| `JWT_SECRET` | `your-jwt-secret` | JWT signing key | (random string) |

### How to Configure

1. Copy the template: `cp .env.example .env`
2. Edit `.env` with your settings
3. Restart the server

---

## 13. Use Cases

### Business Users
- **Sales Managers:** Ask "What were our top-performing products this month?"
- **Marketing Teams:** Ask "Which marketing channels have the best ROI?"
- **Finance Teams:** Ask "Show me the revenue trend for the last 6 months"
- **Executives:** Generate weekly performance reports automatically

### Data Teams
- **Data Analysts:** Use the API to automate recurring analysis
- **Data Engineers:** Integrate with existing data pipelines
- **BI Developers:** Build custom dashboards using the API

### Developers
- **Full-stack Developers:** Integrate BI capabilities into existing apps
- **AI/ML Engineers:** Extend agent capabilities with custom models
- **DevOps Engineers:** Deploy using Docker/Kubernetes

### Sample Business Questions You Can Ask

```
"What are the sales trends for the last quarter?"
"Compare this year's performance to last year"
"Are there any anomalies in customer churn rates?"
"What is the forecast for next quarter's revenue?"
"Show me the correlation between marketing spend and sales"
"Generate a report on customer segmentation"
"What are our top 3 customer segments by revenue?"
"Analyze the trend in customer acquisition costs"
```

---

## 14. Future Enhancements

The project has a solid foundation and can be extended with:

### Short-term Improvements
- ✅ Real database integration (PostgreSQL, MySQL)
- ✅ User authentication and role-based access
- ✅ More LLM providers (Claude, Gemini, local models)
- ✅ Email and Slack notifications for insights
- ✅ Export reports as actual PDF/DOCX files

### Medium-term Features
- ✅ Natural language query to SQL generation
- ✅ Scheduled reports (daily/weekly/monthly)
- ✅ Data source connectors (CSV, Excel, APIs)
- ✅ Real-time streaming data support
- ✅ Advanced caching for faster responses

### Long-term Vision
- ✅ Full Power BI and Tableau integration
- ✅ Custom agent creation and training
- ✅ Multi-language support
- ✅ Voice interface for queries
- ✅ Mobile app for on-the-go insights

---

## 15. Troubleshooting

### Common Issues and Solutions

**Issue: Server won't start**
```
Error: ModuleNotFoundError: No module named 'fastapi'
```
→ Fix: Run `pip install -r requirements.txt`

**Issue: Import errors**
```
Error: cannot import name 'get_logger' from 'app.utils.logger'
```
→ Fix: The project has been fixed to use `setup_logger` instead

**Issue: Database connection failed**
```
Error: sqlite:///business_intelligence.db unable to open
```
→ Fix: The database is created automatically on first run

**Issue: Port 8002 already in use**
```
Error: [Errno 98] Address already in use
```
→ Fix: Change port in `.env` file: `API_PORT=8003`

**Issue: OpenAI API key not working**
```
Error: Authentication failed for OpenAI
```
→ Fix: Set `LLM_PROVIDER=mock` in `.env` to use the built-in mock

### Quick Fixes

```bash
# Reset everything
make clean
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8002

# Check Python version
python --version  # Should be 3.10+

# Check installed packages
pip list | grep fastapi
pip list | grep pydantic
```

---

## Quick Reference Commands

```bash
# Install
pip install -r requirements.txt

# Run
uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload

# API docs
# http://localhost:8002/docs

# Health check
curl http://localhost:8002/health

# Dashboard
cd dashboards/streamlit && streamlit run app.py

# Docker
docker-compose -f deployment/docker/docker-compose.yml up -d

# Clean
make clean
```

---

*Generated and maintained by the Agentic Business Intelligence System team.*  
*For questions or contributions, visit: https://github.com/Modhithoufeeq/Agentic-BI-System*