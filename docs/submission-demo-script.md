# Level 4 submission video: screen and narration plan

Target length: about 4 minutes 25 seconds at a steady pace, leaving room under the five-minute limit. Speak this in your own voice and adjust any wording that does not sound like you. Do not show your invitation email, API keys, or generated handbook file in the editor.

## 0:00–0:25 — Introduction

**Show:** Project title in the editor or README.

**Say:**

Hello. This is my AZ4C Level 4 HR handbook assistant. It answers employee questions from the current handbook, shows the source section, and asks HR when the handbook does not give enough evidence. I’ll show Ollama answering, a refusal, and how the fallback protects against a bad model answer.

## 0:25–1:15 — Handbook and retrieval design

**Show:** `assistant/qa.py` around `_parse_handbook`, `Section`, and `_bm25`.

**Say:**

I split the handbook by its numbered subsections rather than by an arbitrary character count. That keeps each heading, policy paragraph, table, and procedure connected to its section number. The parser excludes Appendix A because those policies are superseded, and it loads the handbook dynamically so the code does not depend on my personal numbers.

For retrieval I chose BM25 with abbreviation and synonym expansion. It works well for exact policy terms, section numbers, and handbook abbreviations. The retriever selects a few likely sections. When a model is configured, the model receives only those excerpts and must return an answer and a section. The code checks that the cited section was retrieved and that numeric claims appear in the evidence.

## 1:15–1:50 — Ollama answer

**Show:** With Ollama running, set the endpoint and enable logs in this PowerShell session:

```powershell
$env:LLM_BASE_URL = 'http://localhost:11434/v1'
$env:LLM_MODEL = 'llama3.2'
@'
import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s %(name)s: %(message)s')
from assistant import answer
print(answer("What is the current earned leave carry-forward limit?"))
'@ | python -
```

**Say:**

This question is answered by Ollama using the retrieved handbook section. The log shows that the model response was accepted, and the result includes a section citation. The 30-question Ollama run also passed, but it uses both model answers and extractive fallbacks, so I do not describe it as pure LLM accuracy.

## 1:50–2:20 — Unsupported question

**Show:** Run:

```powershell
@'
import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s %(name)s: %(message)s')
from assistant import answer
print(answer("Does the company pay for a gym membership?"))
'@ | python -
```

**Say:**

This asks about a gym membership. The handbook does not provide that benefit, so the assistant directs the employee to HR and returns no section. It avoids inventing a policy.

## 2:20–2:55 — Fallback safeguard

**Show:** Run this question and keep the INFO/WARNING log visible:

```powershell
@'
import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s %(name)s: %(message)s')
from assistant import answer
print(answer("Can I combine casual and earned leave if a public holiday is between them?"))
'@ | python -
```

**Say:**

Here the handbook says casual and earned leave cannot be combined, even when a public holiday or weekly off falls between them. If Ollama reverses that rule, the safeguard rejects its response and returns the relevant handbook text. This is why I use evidence checks and a fallback instead of trusting the model by itself.

## 2:55–3:40 — Tests and limitations

**Show:** Disable the model for the fast fallback suite, then run the tests:

```powershell
Remove-Item Env:LLM_BASE_URL,Env:LLM_MODEL,Env:LLM_API_KEY -ErrorAction SilentlyContinue
python -m pytest -q
```

**Say:**

This LLM-disabled run passes 38 tests through the fallback path. My own set has thirty questions covering direct lookups, paraphrases, tables, procedures, exceptions, old-policy traps, ambiguous requests, and unsupported topics. I used these questions while refining the assistant, so both results are development checks, not independent holdout results. A next step is to test separately written questions against another generated handbook.

## 3:40–4:25 — Design choice and AI use

**Show:** `RESEARCH.md`, then the README AI-use note.

**Say:**

One design choice I made was to start with BM25 instead of adding embeddings immediately. The handbook contains exact numbers, section identifiers, and abbreviations, so lexical retrieval gives a simple baseline that is easy to inspect. A future comparison with hybrid retrieval should use a separate test set so I can measure whether it improves results.

I used ChatGPT to help analyze the handbook, discuss design options, and review implementation choices. I tested the code and will explain the retrieval, evidence checks, and fallback behavior in my own words.

## Recording checklist

- Keep the recording under five minutes; trim long model waits and pauses.
- Capture the screen and your own narration in the same recording.
- Show one supported answer with its section and one unsupported question that asks HR.
- Do not show `.env` contents, API keys, the personalized handbook file, or invitation details.
- Review the final video once and confirm that every spoken claim matches the code and test output.
