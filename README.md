# 📊 Agentic Business Intelligence System

> **Autonomous Business Intelligence using Agentic AI** — A multi-agent system that processes natural language queries, generates insights, and creates business reports using AI agents.

[![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python&logoColor=white)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104+-green?logo=fastapi&logoColor=white)](https://fastapi.tiangolo.com/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Ready-blue?logo=docker&logoColor=white)](deployment/docker/Dockerfile)
[![Kubernetes](https://img.shields.io/badge/K8s-Ready-blue?logo=kubernetes&logoColor=white)](deployment/k8s/deployment.yaml)

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Architecture](#-architecture)
- [Core Features](#-core-features)
- [Project Structure](#-project-structure)
- [Prerequisites](#-prerequisites)
- [Installation](#-installation)
- [Quick Start](#-quick-start)
- [API Documentation](#-api-documentation)
- [Agent System](#-agent-system)
- [Deployment](#-deployment)
- [Monitoring](#-monitoring)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🚀 Overview

The **Agentic Business Intelligence System** is a cutting-edge AI-powered platform that transforms how businesses interact with their data. Instead of traditional dashboards and complex SQL queries, users can simply ask questions in natural language and receive intelligent insights, reports, and visualizations.

### Key Capabilities

- **🤖 Multi-Agent Architecture** — Planner, Executor, Analyzer, Validator, and Memory agents working together
- **💬 Natural Language Queries** — Ask business questions in plain English
- **📈 Automated Insights** — Automatically discover trends, anomalies, correlations, and predictions
- **📄 Smart Reports** — Generate formatted business reports (PDF, DOCX, HTML)
- **🔍 Vector Search** — Semantic search across business documents and data
- **📊 Interactive Dashboard** — Streamlit-based UI for easy interaction
- **📦 Containerized** — Docker and Kubernetes ready for production deployment

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                    FastAPI Application                       │
│                                                              │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
│  │   /query/   │  │ /insights/  │  │    /reports/        │  │
│  └──────┬──────┘  └──────┬──────┘  └──────────┬──────────┘  │
│         │                │                     │             │
│  ┌─────────────────────────────────────────────────────┐    │
│  │                 Orchestrator Agent                   │    │
│  │  ┌──────────┐ ┌──────────┐ ┌──────────┐ ┌────────┐ │    │
│  │  │ Planner  │ │ Executor │ │ Analyzer │ │Memory  │ │    │
│  │  └──────────┘ └──────────┘ └──────────┘ └────────┘ │    │
│  └─────────────────────────────────────────────────────┘    │
│                    │           │           │                 │
│  ┌─────────────────┼───────────┼───────────┼─────────────┐  │
│  │       SQL       │  Vector   │    LLM    │  Analytics  │  │
│  │     Service     │  Service  │  Service  │   Service   │  │
│  └─────────────────┴───────────┴───────────┴─────────────┘  │
└─────────────────────────────────────────────────────────────┘
```

### Component Flow

1. **User Query** → FastAPI endpoint receives the request
2. **Orchestrator** → Coordinates the multi-agent pipeline
3. **Planner Agent** → Analyzes the query and creates an execution plan
4. **Executor Agent** → Executes the plan (SQL queries, data analysis, LLM calls)
5. **Analyzer Agent** → Validates results and extracts insights
6. **Response** → Returns processed results with confidence scores

---

## ✨ Core Features

### 🔍 Natural Language Query Processing
```json
POST /query/
{
  "query": "What are the sales trends for the last quarter?",
  "context": {"department": "sales"}
}
```

### 💡 Automated Insight Generation
- **Trend Analysis** — Detect upward/downward patterns
- **Anomaly Detection** — Identify outliers and unusual patterns
- **Correlation Analysis** — Discover relationships between metrics
- **Predictive Insights** — Forecast future trends

### 📄 Report Generation
- Executive summaries
- Detailed data analysis
- Performance dashboards
- Multiple export formats (PDF, DOCX, HTML)

### 🧠 Agent Capabilities
| Agent | Responsibility |
|-------|---------------|
| **Planner** | Query classification, step generation, risk assessment |
| **Executor** | SQL execution, data analysis, insight extraction |
| **Analyzer** | Quality validation, relevance scoring, recommendations |
| **Validator** | Completeness checks, accuracy verification |
| **Memory** | Short-term and long-term context retention |

---

## 📁 Project Structure

```
agentic-bi-system/
├── 📂 app/
│   ├── 📂 agents/            # AI Agent implementations
│   │   ├── planner.py        # Query planning & decomposition
│   │   ├── executor.py       # Task execution & data processing
│   │   ├── analyzer.py       # Result analysis & validation
│   │   ├── orchestrator.py   # Agent coordination hub
│   │   ├── memory_agent.py   # Context & memory management
│   │   └── validator_agent.py # Quality assurance
│   ├── 📂 api/               # FastAPI route handlers
│   │   ├── query.py          # Query processing endpoints
│   │   ├── insights.py       # Insight generation endpoints
│   │   ├── reports.py        # Report generation endpoints
│   │   └── dashboard.py      # Dashboard support
│   ├── 📂 memory/            # Memory management
│   ├── 📂 models/            # Pydantic data models
│   │   ├── query_model.py    # Query request/response models
│   │   ├── insight_model.py  # Insight models
│   │   ├── report_model.py   # Report models
│   │   └── agent_state.py    # Agent state models
│   ├── 📂 prompts/           # LLM prompt templates
│   ├── 📂 services/          # Core business services
│   │   ├── llm_service.py    # LLM integration (OpenAI, mock)
│   │   ├── sql_service.py    # Database query service
│   │   ├── vector_service.py # Vector search & embeddings
│   │   └── analytics_service.py # Analytics engine
│   ├── 📂 tools/             # Utility tools
│   │   ├── sql_tool.py       # SQL execution tool
│   │   ├── python_tool.py    # Python execution tool
│   │   └── visualization_tool.py # Chart generation
│   ├── 📂 utils/             # Configuration & logging
│   │   ├── config.py         # Settings management
│   │   └── logger.py         # Logging configuration
│   └── main.py               # FastAPI entry point
├── 📂 config/
│   └── env.yaml              # Environment configuration
├── 📂 dashboards/
│   └── 📂 streamlit/         # Streamlit UI dashboard
├── 📂 deployment/
│   ├── 📂 docker/            # Docker & Docker Compose
│   ├── 📂 k8s/               # Kubernetes manifests
│   └── 📂 terraform/         # Infrastructure as Code
├── 📂 monitoring/
│   ├── agent_logs.py         # Agent activity logging
│   ├── alerts.py             # Alert management
│   └── performance_metrics.py # Performance tracking
├── 📂 orchestration/
│   ├── airflow_dag.py        # Airflow DAG definitions
│   └── scheduler.py          # Task scheduling
├── 📂 pipelines/
│   ├── ingestion.py          # Data ingestion pipeline
│   ├── transformation.py     # Data transformation
│   └── embedding_pipeline.py # Vector embedding generation
├── 📂 scripts/
│   └── run_demo.py           # Demo script
├── .env.example              # Environment variables template
├── .gitignore                # Git ignore rules
├── requirements.txt          # Python dependencies
├── pyproject.toml            # Project metadata
├── Makefile                  # Automation commands
└── README.md                 # This file
```

---

## 📦 Prerequisites

- **Python** 3.10 or higher
- **pip** (Python package manager)
- **Optional:** Docker & Docker Compose for containerized deployment
- **Optional:** Kubernetes cluster for orchestrated deployment

---

## 🔧 Installation

### Method 1: Local Installation

```bash
# 1. Clone the repository
git clone https://github.com/yourusername/agentic-bi-system.git
cd agentic-bi-system

# 2. Create virtual environment (recommended)
python -m venv venv

# On Windows:
venv\Scripts\activate

# On Linux/Mac:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment variables
cp .env.example .env
# Edit .env with your settings (optional - defaults work out-of-box)
```

### Method 2: Docker Deployment

```bash
# Build and run with Docker Compose
docker-compose -f deployment/docker/docker-compose.yml up -d
```

### Method 3: Quick Install with Make

```bash
make install    # All platforms
```

---

## 🚀 Quick Start

### 1. Start the API Server

```bash
# Using uvicorn directly
uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload

# OR using Make
make run
```

### 2. Verify it's Running

```bash
# Health check
curl http://localhost:8002/health

# Expected response:
{"status": "healthy"}
```

### 3. Run the Demo

```bash
# Using Python
python scripts/run_demo.py

# OR using Make
make demo
```

### 4. Open API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8002/docs
- **ReDoc**: http://localhost:8002/redoc

### 5. Launch Streamlit Dashboard

```bash
cd dashboards/streamlit
pip install -r requirements.txt
streamlit run app.py
```

---

## 📡 API Documentation

### Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Welcome message |
| `GET` | `/health` | Health check |
| `GET` | `/status` | System status & metrics |
| `POST` | `/query/` | Process natural language query |
| `POST` | `/query/batch` | Process multiple queries |
| `GET` | `/query/history` | Query processing history |
| `GET` | `/query/types` | Supported query types |
| `POST` | `/insights/` | Generate business insights |
| `GET` | `/insights/` | List available insights |
| `GET` | `/insights/{id}` | Get specific insight |
| `POST` | `/insights/validate` | Validate insights |
| `POST` | `/reports/` | Generate business report |
| `GET` | `/reports/` | List available reports |
| `GET` | `/reports/{id}` | Get specific report |
| `POST` | `/reports/export/{id}` | Export report |
| `GET` | `/reports/templates` | Report templates |

### Example Requests

#### Process a Query
```bash
curl -X POST "http://localhost:8002/query/" \
  -H "Content-Type: application/json" \
  -d '{"query": "What are the sales trends for Q4?"}'
```

#### Generate Insights
```bash
curl -X POST "http://localhost:8002/insights/" \
  -H "Content-Type: application/json" \
  -d '{"data_source": "sales_database", "insight_type": "trend"}'
```

#### Generate a Report
```bash
curl -X POST "http://localhost:8002/reports/" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Q4 Analysis",
    "sections": ["executive_summary", "sales_trends"],
    "data_sources": ["sales_db"],
    "format": "pdf"
  }'
```

---

## 🤖 Agent System

The system uses a **multi-agent architecture** where different specialized agents collaborate:

### Orchestrator Agent
- Coordinates all agents in the pipeline
- Manages execution flow and error handling
- Calculates confidence scores

### Planner Agent
- Classifies query types (trend, comparison, anomaly, data analysis)
- Generates step-by-step execution plans
- Identifies data sources
- Estimates complexity and risks

### Executor Agent
- Executes SQL queries via SQL service
- Performs data analysis operations
- Generates visualizations
- Extracts actionable insights

### Analyzer Agent
- Validates result quality
- Scores insight relevance
- Generates recommendations
- Assesses data completeness

### Memory Agent
- Short-term context retention
- Long-term knowledge storage
- Query history tracking

---

## 📊 Dashboards

### Streamlit Dashboard
An interactive web dashboard for non-technical users:

```bash
cd dashboards/streamlit
streamlit run app.py
```

Features:
- 🔍 **Query Interface** — Ask business questions
- 💡 **Insights Viewer** — Browse generated insights
- 📄 **Report Generator** — Create formatted reports
- 🔧 **System Monitor** — Check health & metrics

### Power BI Integration
The system can export data for Power BI dashboards (connection details in `dashboards/powerbi/`).

---

## 🐳 Deployment

### Docker Deployment

```bash
# Build the image
docker build -f deployment/docker/Dockerfile -t agentic-bi-system .

# Run the container
docker run -d -p 8002:8002 agentic-bi-system

# OR use Docker Compose
cd deployment/docker
docker-compose up -d
```

### Kubernetes Deployment

```bash
# Apply the deployment
kubectl apply -f deployment/k8s/deployment.yaml

# Check status
kubectl get pods -l app=agentic-bi-system
kubectl get services agentic-bi-service
```

### Production Considerations

1. **Set up SSL/TLS** for secure communication
2. **Configure proper authentication** (JWT, OAuth)
3. **Use a production database** (PostgreSQL instead of SQLite)
4. **Set up monitoring** with Prometheus
5. **Configure proper logging** and alerting

---

## 📈 Monitoring

### Built-in Monitoring
- **Agent Logs** — Track agent activities in `monitoring/agent_logs.py`
- **Performance Metrics** — Monitor system performance in `monitoring/performance_metrics.py`
- **Alerts** — Configure alerts in `monitoring/alerts.py`

### Logs
Logs are stored in the `logs/` directory:
```
logs/
├── agentic_bi.log          # Main application log
└── agentic_bi.log.1        # Rotated logs
```

---

## 🧪 Running Tests

```bash
# Run all tests
pytest tests/

# Run with coverage
pytest --cov=app tests/
```

---

## 🔧 Configuration

All configuration is managed through environment variables (see `.env.example`):

| Variable | Default | Description |
|----------|---------|-------------|
| `API_HOST` | `0.0.0.0` | API server host |
| `API_PORT` | `8002` | API server port |
| `DATABASE_URL` | `sqlite:///business_intelligence.db` | Database connection |
| `LLM_PROVIDER` | `mock` | LLM provider (mock/openai) |
| `OPENAI_API_KEY` | `` | OpenAI API key |
| `LOG_LEVEL` | `INFO` | Logging level |
| `MAX_AGENT_ITERATIONS` | `5` | Max agent processing steps |
| `CONFIDENCE_THRESHOLD` | `0.7` | Minimum confidence for results |

---

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/my-feature`
3. Commit changes: `git commit -m 'Add my feature'`
4. Push: `git push origin feature/my-feature`
5. Open a Pull Request

### Development Guidelines
- Follow PEP 8 style guidelines
- Write unit tests for new features
- Update documentation as needed
- Use type hints for all functions
- Add docstrings for public APIs

---

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

---

## 🙏 Acknowledgments

- Built with [FastAPI](https://fastapi.tiangolo.com/)
- LLM integration via [OpenAI](https://openai.com/)
- Vector operations with [Sentence-Transformers](https://www.sbert.net/)
- Dashboard powered by [Streamlit](https://streamlit.io/)
- Orchestration support for [Apache Airflow](https://airflow.apache.org/)

---

<div align="center">
  <strong>⭐ Star this repo if you find it useful! ⭐</strong>
</div>