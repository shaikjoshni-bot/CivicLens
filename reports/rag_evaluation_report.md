# CivicLens - RAG Evaluation Report

## 1. Overview

The CivicLens RAG module uses keyword-based document retrieval.
It loads knowledge-base text files, splits them into chunks, scores
matching keywords, and returns the top relevant chunks.

## 2. Evaluation Configuration

- Retrieval method: Keyword-based matching
- Chunk size: 500 characters
- Chunk overlap: 100 characters
- Top K: 3
- Minimum match ratio: 0.3
- Knowledge-base documents: 5
- Evaluation date: 2027-01-01

## 3. Answerable Question Evaluation

| No. | Test question | Relevant source | Result |
|---|---|---|---|
| 1 | Who handles an NYC 311 service request after submission? | nyc311_workflow.txt | Retrieved, but ranked second |
| 2 | How can residents receive updates about a service request? | nyc311_service_requests.txt | Relevant result retrieved |
| 3 | What information does the NYC 311 dataset contain? | nyc_open_data_311.txt | Relevant result retrieved |
| 4 | How frequently is the NYC 311 dataset updated? | nyc_open_data_311.txt | Retrieved; daily update statement found in second chunk |
| 5 | What geographic levels are available in NYC 311 reports? | nyc_311_reporting.txt | Relevant result retrieved |

Answerable questions with relevant documents retrieved: 5/5.

## 4. Unsupported Question Evaluation

| No. | Unsupported question | Result |
|---|---|---|
| 1 | Explain quantum entanglement in superconducting qubits. | No documents retrieved |
| 2 | Describe the life cycle of a distant exoplanet. | No documents retrieved |
| 3 | What are the chemical properties of fictional dragon scales? | No documents retrieved |

Unsupported questions correctly rejected: 3/3.

## 5. Test Summary

- Answerable questions evaluated: 5
- Answerable questions with relevant retrieval: 5
- Unsupported questions evaluated: 3
- Unsupported questions rejected: 3
- Existing retriever unit tests: 5 passed

## 6. Observations and Limitations

1. The retriever uses keyword overlap rather than semantic embeddings.
2. Relevant documents are retrieved, but ranking is not always optimal.
3. Some answers may be split across multiple chunks.
4. The system should use retrieved source content when generating answers.
5. Retrieval success does not independently prove answer correctness.
6. Knowledge-base files contain source-attributed summaries; they should not be treated as verbatim copies of official webpages.

## 7. Future Improvements

- Add semantic or vector-based retrieval.
- Improve chunk ranking and query expansion.
- Evaluate answer correctness and source attribution.
- Add additional unsupported-question and prompt-injection tests.

## 8. Conclusion

The baseline RAG retrieval evaluation successfully retrieved relevant
knowledge-base content for all five answerable questions and returned
no results for all three unsupported questions.

The evaluation also identified ranking and chunk-boundary limitations
that should be considered when interpreting generated answers.
