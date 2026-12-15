# AARA – Agentic AI Research Assistant

AARA is a small research assistant with a web interface. You type a topic, it searches the web, and it shows the key findings in a short report.

It is built to be **safe by design**: it needs no API key, every web request has a time limit, and research loops have a fixed maximum, so the assistant can never run on its own without stopping.

> **Status: early prototype.** AARA currently gathers web snippets for a topic. AI summarisation, multi-agent research (CrewAI) and long-term memory (FAISS) are planned; see the [Roadmap](#roadmap).

---

## Features

- **Simple web interface** built with Streamlit
- **Web search with no API key**, using the DuckDuckGo Instant Answer API
- **Safety limits:**
  - research loops stop after a fixed number of rounds (`MAX_ITERATIONS`)
  - each web request gives up after 10 seconds
  - the number of results is capped
- **Never crashes on a failed search:** you get an empty result instead of an error page

---

## Project structure

```
AARA/
├── app.py                  # Streamlit web interface (entry point)
├── aara_core/
│   ├── research_agent.py   # Runs the research loop and builds the report
│   └── web_search.py       # Safe, limited web search
├── utils/
│   └── config.py           # Central settings (paths, limits, API settings)
├── data/                   # Files the app creates: cache, reports, vector store
├── requirements.txt        # Python dependencies
├── .env                    # Secrets and local settings (not shared)
└── README.md
```

---

## How it works

```
 User enters a topic in the browser (app.py)
                │
                ▼
     run_research(topic)            ← aara_core/research_agent.py
     loops at most MAX_ITERATIONS times
                │
                ▼
     safe_web_search(topic)         ← aara_core/web_search.py
     DuckDuckGo Instant Answer API, 10-second time limit, results capped
                │
                ▼
     Report shown in the browser: topic, key findings, safety notes
```

---

## Getting started

### Requirements
- Python 3.11 or newer
- An internet connection, for web search

### Installation

```bash
# 1. Open the project folder
cd AARA

# 2. Create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux

# 3. Install dependencies
pip install -r requirements.txt
```

### Configuration

Create a `.env` file in the project root. It is optional for now, because every setting has a default.

```env
AARA_DEBUG=false
AARA_MAX_ITERATIONS=1
AARA_SEARCH_MAX_RESULTS=3

# For later, when an AI model is added:
# AARA_LLM_PROVIDER=
# AARA_LLM_MODEL=
# AARA_LLM_API_KEY=
```

Never commit `.env` to version control; it will hold your API keys.

### Run the app

```bash
streamlit run app.py
```

Then open the address shown in the terminal (usually http://localhost:8501), enter a topic and click **Run Research**.

---

## Example output

```
AARA – Agentic AI Research Assistant

Research Topic:
machine learning

Key Web Findings:
1. Machine learning is a field of study in artificial intelligence ...
2. ...
3. ...

Safety Notes:
- Max iterations enforced
- Controlled web access
- No autonomous looping
```

---

## Tech stack

| Purpose | Library |
|---|---|
| Web interface | [Streamlit](https://streamlit.io) |
| HTTP requests | [requests](https://requests.readthedocs.io) |
| Settings / secrets | [python-dotenv](https://pypi.org/project/python-dotenv/) |
| Multi-agent research *(planned)* | [CrewAI](https://www.crewai.com) |
| Memory / vector search *(planned)* | [FAISS](https://github.com/facebookresearch/faiss) |

---

## Roadmap

- [x] Streamlit interface
- [x] Safe web search with a time limit and capped results
- [x] Fixed limit on research loops
- [ ] Central configuration in `utils/config.py`
- [ ] Wikipedia fallback when DuckDuckGo returns few results
- [ ] Cache search results in `data/cache/`
- [ ] AI-generated summary of the findings
- [ ] Multi-agent workflow with CrewAI (researcher → analyst → writer)
- [ ] Long-term memory with FAISS in `data/vector_store/`
- [ ] Save and download reports (Markdown / PDF)
- [ ] Show sources and citations for each finding

---

## Known limitations

- The DuckDuckGo Instant Answer API mainly covers well-known topics, much like Wikipedia entries, so some topics return few or no results.
- No AI summarisation yet: the report lists raw search snippets.
- Results are not cached, so every run contacts the web again.

---

## License

No license has been chosen yet.
