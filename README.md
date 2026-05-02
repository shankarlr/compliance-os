# 🛡️ AUDIT-READY SENTINEL

**Board-Ready Security Compliance Gap Analysis Platform**

## Overview

AUDIT-READY SENTINEL is an AI-powered compliance analysis tool that helps companies achieve certification readiness for SOC2, HIPAA, and ISO 27001 standards. It ingests company documents, identifies compliance gaps, and provides copy-paste remediation policies.

## Features

- 📄 **Document Ingestion** - Upload PDFs, DOCX, TXT, MD files
- 🔍 **AI-Powered Gap Detection** - Compare documents against compliance standards  
- 🎯 **Executive Score** - 0-100% readiness rating
- 🛠️ **Remediation Toolkit** - Copy-paste policy text for missing controls
- 📊 **Board-Ready Reports** - Export Markdown/JSON reports
- 🌐 **REST API** - Integrate into existing workflows

## Quick Start

### 1. Install Dependencies
```bash
cd compliance_os
pip install -r requirements.txt
```

### 2. Configure API Key
```bash
cp .env.example .env
# Edit .env and add your Groq API key
# Get free key at: https://console.groq.com
```

### 3. Run Streamlit UI
```bash
streamlit run app/app.py
```

### 4. Run API Server (Optional)
```bash
python backend/api.py
```

## Usage

1. Enter your Groq API key in sidebar
2. Select compliance standard (SOC2, HIPAA, ISO27001)
3. Enter company name
4. Upload compliance documents
5. Click "Run Compliance Analysis"
6. Review gaps and download remediation policies

## Tech Stack

| Component | Technology |
|-----------|------------|
| UI | Streamlit |
| Database | ChromaDB |
| AI | Groq (Llama 3) |
| Embeddings | Sentence Transformers |

## Project Structure

```
compliance_os/
├── app/
│   └── app.py          # Streamlit dashboard
├── backend/
│   └── api.py          # FastAPI backend
├── core/
│   ├── rag_engine.py  # RAG pipeline
│   └── gap_analyzer.py # AI analysis engine
├── data/
│   ├── standards/      # Compliance frameworks
│   ├── uploads/        # User documents
│   └── exports/        # Generated reports
├── tests/
│   └── test_analyzer.py
├── requirements.txt
└── .env.example
```

## Revenue Model

| Tier | Price | Features |
|------|-------|----------|
| Starter | $99/mo | 5 analyses, basic reports |
| Professional | $499/mo | Unlimited, API access |
| Enterprise | Custom | Custom integration, support |

## License

MIT License