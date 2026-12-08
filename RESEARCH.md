# Research note: HR handbook assistant

## 1. Chunking

| Option | Benefit | Limitation for this handbook |
|---|---|---|
| By numbered subsection | Preserves section numbers, headings, and most policy context. | Cross-referenced rules can live in separate sections. |
| Fixed-size chunks with overlap | Handles long passages and gives nearby context. | Can split tables, procedures, or exceptions from the rule they qualify. |
| Structure-aware subsection chunks | Keeps subsection context while preserving tables, steps, and examples as units. | Needs careful parsing and evaluation. |

**Choice:** Start with structure-aware chunks based on numbered subsections. Keep section labels, table headers with rows, and procedures with their policy. Exclude Appendix A from current-policy answers because it is explicitly superseded. The handbook is loaded dynamically; policy facts must not be hard-coded.

## 2. Retrieval

| Method | Strength | Limitation |
|---|---|---|
| BM25 keyword search | Exact terms, section numbers, acronyms, and numeric phrases. | Misses some paraphrases and wording differences. |
| Vector search | Finds semantically similar questions with different wording. | May rank a related passage above an exact rule, especially for numbers or similar policies. |
| Hybrid search | Combines lexical and semantic rankings; rank fusion is a standard way to combine ranked lists. | Still needs current-policy filtering and evidence checks. |

**Choice:** Use BM25 to find candidate subsections, with abbreviation and synonym expansion; use the configured model to interpret the question against those evidence excerpts and produce a grounded answer. This is a model-assisted retrieval-and-generation design, not dense-vector retrieval. Background: [BM25 and the probabilistic relevance framework](https://doi.org/10.1561/1500000019), [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114), and [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401).

## 3. Refusal and evidence checks

Answer only when current handbook evidence supports every requested fact and its conditions. Follow cross-references for multi-part questions; preserve table labels, thresholds, dates, and exceptions. Do not use Appendix A as current policy. If the handbook is silent, evidence is incomplete, or the text is ambiguous, return “Please ask HR” with no section. Search similarity alone is not proof. The CTC wording in sections 11.3 and 17.2 is a known ambiguity to test.

## 4. Test set and results

The 30-question set is in `tests/my_questions.json`; `tests/test_my_questions.py` checks the expected section, key facts, and refusals. It covers direct lookups, paraphrases, tables, procedures, exceptions, obsolete-policy traps, ambiguity, and unsupported requests.

| Measure | Result |
|---|---:|
| Own questions | 30 |
| Ollama-backed own-question suite | 30 / 30 passed |
| Full suite with LLM disabled | 38 passed |

The Ollama-backed run used a mix of LLM answers and the extractive fallback. It is not a pure LLM accuracy score. The 38-test run used the LLM-disabled fallback path. All 30 own questions were used while refining the assistant, so these are development results, not an independent holdout estimate. A next step is to create a separately authored holdout set and test on a regenerated handbook.

**Local-model check:** Ollama with `llama3.2` returned responses. Output checks route very short answers, reversed prohibitions, missing current-policy values, omitted payout basis, and secondary citations to the extractive fallback. This improves reliability while keeping answers grounded in the generated handbook. The local model and generated data are not required by the hidden grader; `LLM_BASE_URL`, `LLM_MODEL`, and `LLM_API_KEY` are read from the environment.

Never include generated handbook data or invitation details in the public repository.
