# 🚀 All Things Agentic Hackathon — Intelligence Platform & Architecture Matrix

<div align="center">

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/downloads/)
[![Gemini 2.0](https://img.shields.io/badge/Gemini-2.0%20Flash%20%7C%20Pro-4285F4?logo=google&logoColor=white)](https://deepmind.google/technologies/gemini/)
[![Google ADK](https://img.shields.io/badge/Google-ADK%20%2F%20GenAI-34A853?logo=google)](https://github.com/google-gemini)
[![Architecture: Multi-Agent](https://img.shields.io/badge/Architecture-Multi--Agent%20Swarm%20%26%20DAG-8A2BE2)](docs/SYSTEM_ARCHITECTURE.md)
[![Status: Production Ready](https://img.shields.io/badge/Status-Hackathon%20Ready-success.svg)]()

**A comprehensive intelligence platform, architectural taxonomy classifier, interactive aggregator matrix, and offline documentation engine built for the Agentic AI Hackathon.**

[Explore Dashboard](#-quickstart--live-demo) • [System Architecture](#-system-architecture) • [Features](#-key-features) • [Simulated Data](#-simulated-dummy-data--offline-mode) • [Documentation Hub](#-offline-documentation-suite)

</div>

---

## 📸 Screenshots & Visual Tour

<div align="center">

| ⚡ Interactive Repository Matrix | 🧠 Architectural Taxonomy & Modal Viewer |
| :---: | :---: |
| ![Dashboard Overview](docs/screenshots/dashboard_overview.png) <br> *(Filter by Architecture, Framework, Model & Capabilities)* | ![Modal Viewer](docs/screenshots/modal_readme_viewer.png) <br> *(Live Markdown rendering & inspection)* |

| 📚 Complete Offline Hackathon Hub | 📊 Metrics & Export Engine |
| :---: | :---: |
| ![Documentation Hub](docs/screenshots/docs_hub.png) <br> *(Official Rules, Tracks, Scoring & Checklist)* | ![Export CSV/JSON](docs/screenshots/export_metrics.png) <br> *(Instant CSV & JSON comparative analysis export)* |

> 💡 *Note: To update screenshots, place your images in `docs/screenshots/` with the filenames listed above.*

</div>

---

## 🌟 Executive Summary & Motivation

The **All Things Agentic Hackathon Platform** solves the challenge of discovering, analyzing, categorizing, and evaluating hundreds of autonomous multi-agent systems and hackathon repositories. 

By combining an **automated semantic classification pipeline** with a **high-speed glassmorphic dashboard**, this platform provides:
- **Instant Architectural Profiling**: Categorizes repos into Topologies (Swarm, DAG/Graph, Hierarchical, RAG, SRE Daemons, HITL).
- **Multi-Framework Ingestion**: Detects Google ADK, LangGraph, CrewAI, AutoGen, LlamaIndex, and native Gemini SDKs.
- **Complete Offline Documentation**: Ships with self-contained, fully searchable official rules, tracks, scoring rubrics, and submission checklists.
- **Dual Pipeline (Real + Simulated)**: Works out of the box with either real crawled datasets or instant simulated dummy datasets.

---

## 🏗️ System Architecture

```
┌──────────────────────────────────────────────────────────────────────────────────┐
│                      AGENTIC HACKATHON PLATFORM ARCHITECTURE                     │
└──────────────────────────────────────────────────────────────────────────────────┘

   [ Data Sources ]
   ├── 📁 Sample Excel Dataset (data/Agentic_Hackathon_Repos_Sample.xlsx)
   ├── 🌐 Live GitHub API / Raw Content Crawlers
   └── 🧪 Simulated Dummy Data Generator (src/dummy_generator.py)
                                  │
                                  ▼
   [ Data Ingestion & Extraction Engine ] (src/fetch_and_analyze.py)
   ├── Multi-threaded asynchronous worker pool
   ├── GitHub Raw branch discovery (main, master, develop)
   └── Local README caching & hashing in data/readmes/
                                  │
                                  ▼
   [ Multi-Dimensional Semantic Classifier ]
   ├── 1. Architectural Topology Classifier (Swarm, DAG, RAG, HITL, SRE)
   ├── 2. Domain Category Mapper (DevTools, Healthcare, FinTech, SRE, etc.)
   ├── 3. SDK & Framework Matcher (Google ADK, LangGraph, CrewAI, AutoGen)
   ├── 4. Model Version Detector (Gemini 2.0 Flash/Pro, 1.5, Gemma 2)
   └── 5. Capabilities & Tool Extraction (Search, Sandbox, Code Exec, SQL)
                                  │
                                  ▼
   [ Structured In-Memory / File Store ] (data/repos_data.json)
                                  │
                                  ▼
   [ Presentation & Interaction Layer ]
   ├── ⚡ Interactive Single-Page Dashboard (dashboard/index.html)
   │   ├── Real-time search with debounced index
   │   ├── Multi-tag facet filtering & sorting
   │   ├── Sanitized Markdown modal viewer (marked.js + DOMPurify)
   │   └── Instant CSV & JSON matrix export
   │
   └── 📚 Offline Documentation & Hackathon Hub (dashboard/docs/)
       ├── Overview, Tracks, Prizes, Rules & Judging Matrix
       └── All-in-One Offline Reference Manual
```

### Cognitive Topologies & Agent Classification

```mermaid
graph TD
    Root[Autonomous Multi-Agent Systems] --> Swarm[Hierarchical Swarm / Supervisor]
    Root --> DAG[Graph / DAG Multi-Agent (LangGraph)]
    Root --> Orchestrator[Multi-Agent Orchestrator (CrewAI/AutoGen)]
    Root --> RAG[RAG & Memory-Augmented Agent]
    Root --> SRE[Autonomous SRE & Monitor Daemon]
    Root --> HITL[Human-in-the-Loop Collaborative]

    Swarm -->|Decomposes Tasks| WorkerSwarm[Worker Fleet: Triage, Search, Code, Audit]
    DAG -->|Cyclic State Flow| StateGraph[Conditional Branches & Checkpoints]
    RAG -->|Vector Grounding| VectorDB[(Pinecone / Chroma / Qdrant)]
    HITL -->|Approval Gate| HumanReview[Human Approval & Debate Consensus]
```

For full technical specifications, see [`docs/SYSTEM_ARCHITECTURE.md`](docs/SYSTEM_ARCHITECTURE.md).

---

## ✨ Key Features

- **⚡ Zero-Config Interactive Matrix**: Single-file glassmorphic dashboard with instant filtering across 106+ repositories.
- **🔍 Multi-Facet Search & Filter**: Filter by Architecture, Domain, Framework, Model, Capabilities, and Stars.
- **📖 In-App README Modal Inspector**: View formatted Markdown documentation, code blocks, and diagrams directly inside the dashboard without leaving the page.
- **🧪 Real & Simulated Dual Mode**: Comes with a realistic simulated dummy dataset generator (`src/dummy_generator.py`) for offline demos and CI/CD testing.
- **📚 Complete Offline Hackathon Manual**: 9 standalone HTML pages and Markdown guides covering Official Rules, Prizes, Judging Rubrics, and Submission Checklists.
- **📊 One-Click Export**: Export filtered repository comparison matrix into CSV or JSON format for further evaluation.
- **🔒 Privacy & Offline First**: Zero tracking, self-contained dependencies, no required external server runtime.

---

## 🚀 Quickstart & How to Run

### Method 1: One-Click Local Server (Recommended)
Clone the repository and run the built-in server runner:

```bash
# 1. Clone the repository
git clone https://github.com/your-username/agentic-hackathon-platform.git
cd agentic-hackathon-platform

# 2. Install lightweight dependencies (optional, for pipeline)
pip install -r requirements.txt

# 3. Launch local server (automatically opens in your default browser)
python run_server.py
```
- **Dashboard URL**: `http://localhost:8080/dashboard/index.html`
- **Docs Hub URL**: `http://localhost:8080/dashboard/docs/all_in_one.html`

---

### Method 2: Direct Offline Browser Open
Simply double-click or open `dashboard/index.html` in any modern web browser (Chrome, Edge, Firefox, Safari). **No server required!**

---

### Method 3: Running the Python Analysis Pipeline

To re-analyze repositories or run the pipeline on your own dataset:

```bash
# Run with sample Excel dataset:
python src/fetch_and_analyze.py --excel data/Agentic_Hackathon_Repos_Sample.xlsx --workers 8

# Or run in simulated dummy mode:
python src/fetch_and_analyze.py --dummy

# Rebuild dashboard HTML:
python src/generate_dashboard.py
```

---

## 🧪 Simulated Dummy Data & Offline Mode

This repository includes a standalone dummy generator (`src/dummy_generator.py`) that creates realistic multi-agent repositories (Swarm, SRE Daemon, RAG Guardian, Code Auditor, FinOps Jury) with complete mock README files.

To generate or refresh simulated data:
```bash
python src/dummy_generator.py
```

This populates:
- `data/sample_dummy_repos.json`
- `data/readmes/*.md`

---

## 📂 Repository Directory Layout

```
agentic-hackathon-platform/
├── README.md                      # Primary documentation & showcase
├── requirements.txt               # Python package dependencies
├── run_server.py                  # One-click local HTTP server
├── .gitignore                     # Git ignore rules
│
├── dashboard/                     # Web Application & Visual Suite
│   ├── index.html                 # Main interactive dashboard
│   └── docs/                      # Offline Documentation Suite (HTML)
│       ├── all_in_one.html        # Comprehensive all-in-one manual
│       ├── overview.html          # Challenge overview & goals
│       ├── tracks.html            # Hackathon tracks & categories
│       ├── prizes.html            # Prize tiers & awards
│       ├── judging.html           # Judging criteria & scoring rubric
│       ├── resources.html         # Google Cloud & Gemini credits guide
│       ├── rules.html             # Official rules & eligibility
│       ├── checklist.html         # Submission checklist
│       └── updates.html           # Announcements & FAQs
│
├── src/                           # Pipeline & Generator Source Code
│   ├── __init__.py
│   ├── fetch_and_analyze.py       # Ingestion & taxonomy classification pipeline
│   ├── generate_dashboard.py      # Standalone HTML dashboard builder
│   ├── dummy_generator.py         # Mock dataset & simulated repo generator
│   └── build_docs_suite.py        # Documentation validator & builder
│
├── data/                          # Datasets & Cached Readmes
│   ├── repos_data.json            # 106 categorized repositories
│   ├── sample_dummy_repos.json    # Simulated dummy dataset
│   ├── Agentic_Hackathon_Repos_Sample.xlsx # Raw sample input spreadsheet
│   └── readmes/                   # Cached markdown README files
│
└── docs/                          # Detailed Markdown Documentation
    ├── SYSTEM_ARCHITECTURE.md     # Deep-dive system architecture specification
    ├── 01_OVERVIEW_AND_CHALLENGE.md
    ├── 02_TRACKS_AND_CATEGORIES.md
    ├── 03_PRIZES_AND_AWARDS.md
    ├── 04_JUDGING_CRITERIA_AND_SCORING.md
    ├── 05_RESOURCES_CREDITS_AND_GUIDES.md
    ├── 06_OFFICIAL_RULES_AND_ELIGIBILITY.md
    ├── 07_SUBMISSION_CHECKLIST.md
    ├── 08_UPDATES_AND_ANNOUNCEMENTS.md
    └── ALL_IN_ONE_FULL_MANUAL.md
```

---

## 🎯 Architectural Taxonomy Reference

| Architecture | Description | Example Technologies |
| :--- | :--- | :--- |
| **Hierarchical / Multi-Agent Swarm** | Supervisor/coordinator delegating to specialized sub-agents | Google ADK, CrewAI, Gemini 2.0 |
| **Graph / DAG Multi-Agent** | Cyclic or directed state machine with conditional branching | LangGraph, LangChain, StateGraph |
| **Multi-Agent Orchestrator** | Sequential and parallel multi-role agent collaboration | AutoGen, CrewAI, Custom Protocols |
| **RAG & Memory-Augmented** | Grounded retrieval with vector embeddings and long-term memory | LlamaIndex, Chroma, Pinecone, Qdrant |
| **Autonomous SRE & Monitor Daemon** | Persistent watchers with automated incident triage & remediation | Docker, K8s API, Prometheus, Bash |
| **Human-in-the-Loop Collaborative** | Multi-agent debate with human approval checkpoints | HITL Gates, Slack/Web Webhooks |
| **Single Agent (Tool Calling)** | Autonomous tool and function-calling agent | Gemini Function Calling, Python SDK |

---

## 🛠️ Technology Stack

- **Frontend**: HTML5, Vanilla JavaScript (ES6+), CSS3 Variables, Glassmorphic UI Design
- **Typography & Icons**: Plus Jakarta Sans, JetBrains Mono, Lucide Icons
- **Markdown & Security**: Marked.js, DOMPurify
- **Backend / Pipeline**: Python 3.10+, Pandas, OpenPyXL, BeautifulSoup4, ThreadPoolExecutor
- **Models Supported**: Gemini 2.0 Flash, Gemini 2.0 Pro, Gemini 1.5 Pro, Gemma 2

---

## 📋 Hackathon Submission Checklist

- [x] Functional interactive dashboard with real-time search and filtering.
- [x] Multi-agent architectural classification pipeline.
- [x] Simulated dummy data support for immediate offline testing.
- [x] Comprehensive system architecture documentation with diagrams.
- [x] Complete offline rules, judging rubrics, and guide suite.
- [x] Zero-config local runner (`run_server.py`).

---

## 📄 License & Attribution

This project is licensed under the [MIT License](LICENSE). Built for the **All Things Agentic Hackathon** using Google Gemini 2.0, Google ADK, and modern open-source agent frameworks.
