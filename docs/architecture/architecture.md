
# CivicLens – System Architecture

```mermaid
flowchart TD
    A[NYC Open Data - 311 Dataset] --> B[Data Ingestion]
    B --> C[Raw CSV Data]
    C --> D[Data Cleaning - Pandas]
    D --> E[Processed Dataset]
    E --> F[SQLite Database]
    E --> G[Analytics Engine]
    G --> H[Analytics Report - JSON]
    H --> I[GenAI Insight Prompt]

    F --> J[Natural Language to SQL]
    J --> K[SQL Validation]
    K --> L[Human Approval]
    L --> M[Read-only SQL Execution]

    N[Knowledge Base Documents] --> O[Document Loader]
    O --> P[Text Chunking]
    P --> Q[Retriever]
    Q --> R[Context Builder]
    R --> S[RAG Prompt]
    I --> T[LLM Integration]
    S --> T
    T --> U[CivicLens Assistant]
```

## Architecture Explanation

1. **Data Ingestion:** Collects NYC 311 service request records.
2. **Data Cleaning:** Uses Pandas to clean and transform data.
3. **SQLite:** Stores structured service request records.
4. **Analytics:** Generates reports using cleaned data.
5. **SQL Assistant:** Converts approved analytical questions into SQL drafts and validates them.
6. **RAG:** Retrieves relevant information from knowledge-base documents.
7. **LLM Integration:** Provides the configured AI response layer.
8. **CivicLens Assistant:** Brings the analytical and knowledge workflows together.

## Important Note

The LLM provider is not configured yet. The diagram represents the intended architecture; live LLM responses are not currently verified.
