
# CivicLens
### AI-Powered City Service Request Analytics & Knowledge Assistant

CivicLens is a beginner-friendly Data Engineering and Generative AI capstone project that analyzes NYC 311 service requests and provides an intelligent assistant for exploring civic-service information.

## 1. Project Overview

City service departments receive thousands of complaints and service requests. Understanding these requests helps identify common problems, analyze service patterns, and support better decisions.

CivicLens combines Python, Pandas, SQLite, and Generative AI techniques to build a data analytics and knowledge assistant.

## 2. Project Objectives

- Collect and process public NYC 311 service request data.
- Clean and transform raw datasets using Pandas.
- Store curated data in SQLite.
- Generate analytics reports and insights.
- Build a natural-language-to-SQL assistant with safety validation.
- Implement Retrieval-Augmented Generation (RAG).
- Test and document the complete workflow.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming |
| Pandas | Data cleaning and analysis |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| SQLite | Database storage |
| Requests | Data retrieval and API communication |
| Pytest | Automated testing |
| Git | Version control |
| GitHub | Project repository |
| Generative AI | Natural-language assistance |
| RAG | Knowledge retrieval and grounded responses |

## 4. Dataset

Source: NYC Open Data ΓÇô 311 Service Requests

https://data.cityofnewyork.us/Social-Services/311-Service-Requests-from-2020-to-Present/erm2-nwe9

The project uses a sample of 10,000 records.

- Source format: CSV
- Sample size: 10,000 records
- Original columns: 44
- Retrieval period: December 2026

The sample represents a limited recent extract, not the complete history of NYC service requests.

## 5. Project Architecture

The project follows this general workflow:

1. Data ingestion
2. Data profiling
3. Data cleaning
4. Data transformation
5. SQLite storage
6. Analytics generation
7. LLM prompt construction
8. Natural-language SQL validation
9. RAG document retrieval
10. Testing and reporting

## 6. Main Features

### A. Data Engineering

- Raw dataset ingestion
- Missing-value handling
- Data cleaning
- Structured data storage
- SQLite database integration

### B. Analytics

The analytics module generates:

- Total service requests
- Unique complaint categories
- Borough distribution
- Top complaints
- Monthly request summaries
- Request status distribution

### C. Natural Language to SQL

The SQL assistant:

- Accepts analytical questions.
- Creates SQL query drafts.
- Validates generated SQL.
- Restricts execution to approved tables.
- Uses read-only database access.
- Requires human approval before execution.

### D. Generative AI Insights

The insight-generation workflow creates prompts using verified analytics reports.

Numeric validation checks whether generated numbers appear in the supplied report. This is a basic consistency check, not a complete semantic fact-check.

### E. Retrieval-Augmented Generation

The RAG module:

- Loads knowledge-base documents.
- Splits documents into chunks.
- Retrieves relevant information.
- Builds context.
- Constructs grounded prompts.
- Returns answers with source references.

The current retriever uses basic keyword overlap rather than vector embeddings.

## 7. Project Structure

```text
civiclens/
Γöé
Γö£ΓöÇΓöÇ config/
Γö£ΓöÇΓöÇ data/
Γöé   Γö£ΓöÇΓöÇ raw/
Γöé   Γö£ΓöÇΓöÇ processed/
Γöé   ΓööΓöÇΓöÇ curated/
Γöé
Γö£ΓöÇΓöÇ knowledge_base/
Γö£ΓöÇΓöÇ notebooks/
Γöé
Γö£ΓöÇΓöÇ src/
Γöé   Γö£ΓöÇΓöÇ ingestion/
Γöé   Γö£ΓöÇΓöÇ cleaning/
Γöé   Γö£ΓöÇΓöÇ analytics/
Γöé   Γö£ΓöÇΓöÇ database/
Γöé   Γö£ΓöÇΓöÇ llm/
Γöé   Γö£ΓöÇΓöÇ rag/
Γöé   ΓööΓöÇΓöÇ app/
Γöé
Γö£ΓöÇΓöÇ prompts/
Γö£ΓöÇΓöÇ tests/
Γö£ΓöÇΓöÇ logs/
Γö£ΓöÇΓöÇ reports/
Γö£ΓöÇΓöÇ charts/
Γö£ΓöÇΓöÇ evidence/
Γöé
Γö£ΓöÇΓöÇ docs/
Γöé   Γö£ΓöÇΓöÇ architecture/
Γöé   Γö£ΓöÇΓöÇ data_dictionary/
Γöé   ΓööΓöÇΓöÇ decisions/
Γöé
Γö£ΓöÇΓöÇ .env.example
Γö£ΓöÇΓöÇ .gitignore
Γö£ΓöÇΓöÇ requirements.txt
ΓööΓöÇΓöÇ README.md
```

## 8. Installation

### Step 1: Clone the repository

```bash
git clone https://github.com/shaikjoshni-bot/CivicLens.git
cd CivicLens
```

### Step 2: Create a virtual environment

```bash
python -m venv .venv
```

### Step 3: Activate the environment

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### Step 4: Install dependencies

```bash
python -m pip install -r requirements.txt
```

## 9. Running the Project

Run the relevant modules from the project root.

Generate analytics:

```bash
python -m src.analytics.genai_insights
```

Inspect the RAG document processor:

```bash
python -m src.rag.document_processor
```

Preview the RAG prompt:

```bash
python -m src.rag.rag_prompt_builder
```

Run automated tests:

```bash
python -m pytest -v tests/
```

Note: Live LLM functionality requires a supported provider configuration. Automated tests use mocked responses and do not require a live API connection.

## 10. Testing

The complete automated test suite was executed on January 1, 2027.

Test results:

- Tests collected: 68
- Tests passed: 68
- Tests failed: 0

Command:

```bash
python -m pytest -v tests/
```

## 11. Security and Responsible AI

- API keys must not be committed to GitHub.
- Public, non-sensitive data is used.
- SQL execution is restricted to approved read-only operations.
- Human approval is required before SQL execution.
- LLM-generated information must be checked against source data.
- RAG answers should identify their retrieved sources.
- Demonstration knowledge-base content must not be treated as official municipal policy.

## 12. Current Limitations

- The project currently uses a limited 10,000-record dataset sample.
- A live LLM provider has not yet been configured.
- RAG retrieval currently uses keyword matching.
- The knowledge base contains demonstration content.
- Numeric validation does not guarantee semantic correctness.
- The current implementation is an educational prototype, not a production municipal service.

## 13. Future Enhancements

- Add a Streamlit user interface.
- Implement semantic retrieval using embeddings.
- Expand the knowledge base with verified official documents.
- Add stronger RAG answer evaluation.
- Add more analytics visualizations.
- Configure a supported live LLM provider.
- Improve monitoring and error reporting.

## 14. Author and Repository

Project: CivicLens

Repository:
https://github.com/shaikjoshni-bot/CivicLens

Project type: Data Engineering and Generative AI Capstone

---

**CivicLens ΓÇô Turning Civic Service Data into Meaningful Insights.**
