# CivicLens - AI and Copilot Usage Log

## Project
CivicLens - AI-Powered City Service Request Analytics & Knowledge Assistant

## Purpose
This log records AI-assisted development activities, human review, testing, and learning.

## Usage Log

| No. | Date | Module / File | Task | Prompt Summary | AI Suggestion | Decision | Verification | Learning |
|---|---|---|---|---|---|---|---|---|
| 1 | 2027-01-01 | Project structure | Plan project modules | Organize a data engineering and GenAI capstone | Modular Python project structure | Reviewed and accepted | Checked folder structure | Importance of modular design |
| 2 | 2027-01-01 | Data ingestion | Load NYC 311 dataset | Read and inspect CSV data | Use Pandas for ingestion and profiling | Reviewed and accepted | Checked dataset shape and sample records | Data ingestion and profiling |
| 3 | 2027-01-01 | Data cleaning | Clean service request data | Handle missing and inconsistent values | Apply Pandas transformations | Reviewed and modified | Checked validation reports | Data quality and cleaning |
| 4 | 2027-01-01 | SQLite database | Store curated data | Create database tables and summary views | Use SQLite schema and SQL queries | Reviewed and accepted | Verified table and view outputs | Relational database design |
| 5 | 2027-01-01 | SQL assistant | Validate generated SQL | Restrict SQL to safe read-only queries | Add query validation and approval | Reviewed and modified | Ran SQL safety tests | SQL security and human approval |
| 6 | 2027-01-01 | Analytics | Generate analytical reports | Summarize complaints and borough counts | Use Pandas aggregations | Reviewed and accepted | Compared report metrics with database results | Analytical aggregation |
| 7 | 2027-01-01 | GenAI insights | Build insight prompts | Generate explanations from verified metrics | Use structured prompts and validation | Reviewed and modified | Checked generated insight values against reports | Grounded GenAI insights |
| 8 | 2027-01-01 | RAG pipeline | Retrieve relevant documents | Load, chunk, and retrieve knowledge-base content | Build a retrieval and context pipeline | Reviewed and accepted | Ran RAG pipeline and tests | Document retrieval and grounding |
| 9 | 2027-01-01 | Automated testing | Test project modules | Create tests for core workflows | Use pytest for automated verification | Reviewed and modified | Full test suite: 69 passed | Test-driven debugging |
| 10 | 2027-01-01 | Documentation | Prepare project documentation | Document architecture and project setup | Create README and architecture documentation | Reviewed and modified | Inspected generated files | Reproducible documentation |

Note: Entries summarize development activities. The date is the project log date; exact interaction timestamps were not separately recorded.

## Human Verification

- Commands and scripts were executed locally.
- Automated tests were run using pytest.
- SQL execution uses validation and human approval.
- Analytics outputs were checked against generated reports.
- RAG retrieval output was inspected.
- AI-generated suggestions were reviewed before use.

## Responsible AI

AI assistance was used as a development aid. Final implementation decisions and verification remain the responsibility of the developer.

## Limitations

- The live LLM provider is not configured.
- Mocked tests do not establish live API connectivity.
- Current RAG retrieval uses a keyword-based baseline.
- Official knowledge-base source coverage and answer-quality evaluation require further work.
- AI-generated code and explanations require independent verification.
