# Level 4 submission video: screen and narration plan

Target length: about 4 minutes 30 seconds at a steady pace, leaving room for pauses. Speak this in your own voice and adjust any wording that does not sound like you. Do not show your invitation email, API keys, or generated handbook file in the editor.

## 0:00–0:30 — Introduction

**Show:** Project title in the editor or README.

**Say:**

Hello. This is my AZ4C Level 4 HR handbook assistant. The goal is to answer employee questions using the current handbook, show the section behind each answer, and ask HR instead of guessing when the handbook does not cover something. I’ll show the retrieval design, one supported question, one refusal, and the tests.

## 0:30–1:25 — Handbook and retrieval design

**Show:** `assistant/qa.py` around `_parse_handbook`, `Section`, and `_bm25`.

**Say:**

I split the handbook by its numbered subsections rather than by an arbitrary character count. That keeps each heading, policy paragraph, table, and procedure connected to its section number. The parser excludes Appendix A because those policies are superseded, and it loads the handbook dynamically so the code does not depend on my personal numbers.

For retrieval I chose BM25 with abbreviation and synonym expansion. It works well for exact policy terms, section numbers, and handbook abbreviations. The retriever selects a few likely sections. When a model is configured, the model receives only those excerpts and must return an answer and a section. The code checks that the cited section was retrieved and that numeric claims appear in the evidence.

## 1:25–2:10 — Supported question

**Show:** Run this in PowerShell from the project folder with Ollama configured:

```powershell
@'
from assistant import answer
print(answer("What is the current earned leave carry-forward limit?"))
'@ | python -
```

**Say:**

Here I’m asking about the current earned leave carry-forward limit. The result includes the answer and the handbook section, so the employee can verify the policy. The system can use Ollama to phrase an answer, but it keeps an extractive fallback. If a response is only a fragment, reverses a rule, omits a required policy detail, or cites the wrong section, the fallback returns relevant handbook text instead.

## 2:10–2:50 — Unsupported question

**Show:** Run:

```powershell
@'
from assistant import answer
print(answer("Does the company pay for a gym membership?"))
'@ | python -
```

**Say:**

This question asks about a gym membership. The handbook does not give that benefit, so the assistant says to ask HR and returns no section. That refusal behavior matters because a confident but invented HR policy could mislead an employee.

## 2:50–3:35 — Tests and limitations

**Show:** Run `python -m pytest -q` and show the final summary.

**Say:**

The full local suite passes. My own set has thirty questions covering direct lookups, paraphrases, tables, procedures, exceptions, old-policy traps, ambiguous requests, and topics the handbook does not cover. The Ollama run uses a mix of model answers and extractive fallbacks, so I do not present that result as pure model accuracy. These questions also helped me refine the assistant, which means they are a development check, not an independent holdout. A next step would be testing on a separately written question set and another generated handbook.

## 3:35–4:15 — Design choice and AI use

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
