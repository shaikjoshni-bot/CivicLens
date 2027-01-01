# CivicLens - Prompt Experiments



## 1. Vague Prompt



**Prompt:** Analyze NYC 311 data.



**Expected result:** A general response with limited analytical detail.



## 2. Specific Prompt



**Prompt:** Identify the top five complaint types from the verified NYC 311 analytics report. Include their request counts.



**Expected result:** A response using only verified complaint categories and counts.



## 3. Verified Summary Prompt



**Prompt:** Summarize the borough distribution using the supplied analytics report. Do not invent values.



**Expected result:** A concise summary based on verified borough statistics.



## 4. Natural Language to SQL Prompt



**Prompt:** Show the top five complaint types and their request counts.



**Expected result:** A SELECT-only SQL query using an approved table, with a LIMIT.



## 5. Structured Output Prompt



**Prompt:** Return an analytics summary with the fields total_requests, top_complaint, and borough_distribution.



**Expected result:** Structured output containing the requested fields.



## 6. Unsupported Question Prompt



**Prompt:** What is the population of Mars?



**Expected result:** The assistant should state that the available CivicLens knowledge base does not contain this information.



## 7. Experiment Limitations



These are documented prompt examples and expected behaviors. They are not evidence of successful live LLM execution. Actual outputs should be recorded when a live provider is available.


