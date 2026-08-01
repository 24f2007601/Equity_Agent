# 🇮🇳 Indian Equity Research Agent

An AI-powered production web application that automates equity research for Indian stocks listed on the National Stock Exchange (NSE) and Bombay Stock Exchange (BSE). The agent fetches real-time market data, searches for and processes corporate Annual Reports, and generates institutional-grade research reports using an **LLM Router (Gemini 1.5 Flash with local Ollama qwen2.5:3b fallback)**.

---

## 🚀 Key Features

- **Live Market Data Telemetry**: Fetches core financial metrics (Current Price, Market Cap, Trailing P/E, ROE, Debt/Equity, 52-Week High/Low) automatically via `yfinance`.
- **Automated Corporate Document Retrieval**: Searches web sources (Screener.in, BSE, NSE) to discover and stream Annual Report PDFs or fallback text insights.
- **Resilient LLM Router**: Attempts primary report generation via **Google Gemini 1.5 Flash**. If cloud API calls fail or lack API keys, automatically falls back to local **Ollama (`qwen2.5:3b`)**.
- **Centralized Configuration**: All system settings (`OLLAMA_MODEL`, `TEMPERATURE`, `MAX_OUTPUT_TOKENS`, `TIMEOUT`) are configured via `config.py`.
- **Production Logging & Observability**: Standardized Python logging (`utils/logger.py`) tracking request lifecycles, fallback triggers, PDF downloads, and cleanup events without `print` statements.
- **Resource Lifecycle Governance**: Automatically cleans up local temporary files in `temp/` and remote cloud resources after report generation.

---

## 📂 Production Project Structure

```text
Equity_Agent/
├── app.py                      # Main Streamlit web application & UI orchestrator
├── config.py                   # Centralized configuration & environment settings
├── llm_router.py               # Extensible LLM Router (Gemini -> Ollama fallback)
├── ollama_provider.py          # Root wrapper for local Ollama provider
├── providers/                  # LLM Provider Implementations
│   ├── __init__.py
│   ├── gemini_provider.py      # Google Gemini API provider (google-genai SDK)
│   ├── ollama_provider.py      # Local Ollama provider (ollama SDK, qwen2.5:3b)
│   └── llm_router.py           # Provider-scoped router module
├── services/                   # Business Logic & External Data Services
│   ├── __init__.py
│   ├── data_fetcher.py         # Live NSE telemetry retriever (.NS ticker lookup)
│   └── scraper.py              # Annual Report downloader & web fallback scraper
├── prompts/                    # Analyst System Instructions & Templates
│   ├── __init__.py
│   └── prompts.py              # Structured 4-section analyst prompt templates
├── utils/                      # Production Utilities
│   ├── __init__.py
│   └── logger.py               # Centralized Python logging system
├── temp/                       # Isolated storage directory for temporary PDFs
│   └── .gitkeep
├── .antigravity/               # Project Architecture & Design System Documentation
│   ├── project_summary.md
│   ├── phase_by_phase_development.md
│   └── ui_rules.md
├── requirements.txt            # Detailed production package dependencies
├── .env.local                  # Environment variable local configuration file
├── .gitignore                  # Git ignore rules for virtualenvs, secrets, & temp files
└── README.md                   # Project documentation

```

---

## ⚙️ Environment Configuration

Configuration variables are managed in `.env.local`:

```bash
# Google AI Studio API Key (Optional: set here or enter in Streamlit sidebar)
GEMINI_API_KEY=


# Provider Configuration
PRIMARY_PROVIDER=gemini
FALLBACK_PROVIDER=ollama

# Ollama Local Model Configuration
OLLAMA_MODEL=qwen2.5:3b

# Model Hyperparameters
TEMPERATURE=0.2
MAX_OUTPUT_TOKENS=2048
TIMEOUT=30
```

---

## 📦 Installation & Setup

1. **Clone the Repository & Navigate to Workspace**:
   ```bash
   cd Equity_Agent
   ```

2. **Create and Activate a Virtual Environment**:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Production Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **(Optional) Pull Local Ollama Model for Fallback**:
   ```bash
   ollama pull qwen2.5:3b
   ```

---

## 💻 How to Run

Launch the Streamlit web application:

```bash
streamlit run app.py
```

Open your browser at `http://localhost:8501`, enter your stock query (e.g., `Reliance`, `Tata Motors`, `ITC`), and click **Generate Research Report**.

---

## 📊 Structured Report Output

The generated report contains four institutional-grade sections:
1. **Executive Summary & Investment Thesis**
2. **Key Financial Metrics & Valuation**
3. **Business Segments & Growth Catalysts**
4. **Key Risks & Red Flags** (Promoter pledging, debt levels, regulatory headwinds)

---

## 📄 License

MIT License
