# Level 4 submission video: screen and narration plan

Target length: about 3 minutes 45 seconds, including short pauses for commands. Speak in your own voice and adjust wording to sound natural. Do not show your invitation email, API keys, or generated handbook file.

## 0:00–0:15 — Introduction

**Show:** Project title in the editor or README.

**Say:**

Hello. This is my AZ4C Level 4 HR handbook assistant. It answers from current policy, cites the section, and refers unsupported questions to HR. I’ll show Ollama, a refusal, and the fallback.

## 0:15–0:55 — Handbook and retrieval design

**Show:** `assistant/qa.py` around `_parse_handbook`, `Section`, and `_bm25`.

**Say:**

I split the handbook by numbered subsections so each rule stays with its heading, tables, and procedures. Superseded Appendix A is excluded. BM25 ranks sections using policy terms and abbreviation expansions. The model sees only retrieved excerpts, and the code checks its answer and citation against the evidence.

## 0:55–1:25 — Ollama answer

**Show:** With Ollama running, set the endpoint and enable logs in PowerShell:

**Command:** Configures this PowerShell window to use Ollama, then asks one handbook question and prints the answer and logs.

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

Ollama answered from the retrieved handbook section. The log shows an accepted model response and the result includes its citation. The 30-question run passed using both model answers and fallbacks, so it is not a pure LLM score.

## 1:25–1:50 — Unsupported question

**Show:** Run:

**Command:** Asks about a gym benefit and prints the assistant's HR referral when the handbook has no answer.

```powershell
@'
from assistant import answer
print(answer("Does the company pay for a gym membership?"))
'@ | python -
```

**Say:**

The handbook says nothing about gym membership, so the assistant refers the employee to HR instead of guessing.

## 1:50–2:25 — Fallback safeguard

**Show:** Run this question and keep the INFO/WARNING log visible:

**Command:** Asks a question that can trigger the fallback; the log shows whether the answer was rejected and replaced with handbook text.

```powershell
@'
import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s %(name)s: %(message)s')
from assistant import answer
print(answer("Can I combine casual and earned leave if a public holiday is between them?"))
'@ | python -
```

**Say:**

The handbook says casual and earned leave cannot be combined; a holiday or weekly off does not change that. If Ollama reverses the rule, the safeguard rejects its answer and uses handbook text.

## 2:25–3:00 — Tests and limitations

**Show:** Disable the model for the fallback suite, then run the tests:

**Command:** Clears model settings in this PowerShell window, then runs the full test suite without Ollama so the fallback path is checked.

```powershell
Remove-Item Env:LLM_BASE_URL,Env:LLM_MODEL,Env:LLM_API_KEY -ErrorAction SilentlyContinue
python -m pytest -q
```

**Say:**

The LLM-disabled suite passes 38 tests through the fallback. The 30-question set covers lookups, paraphrases, exceptions, outdated rules, and unsupported topics. I used it during development, so it is not an independent holdout. Next, I would test new questions on another handbook.

## 3:00–3:45 — Design choice and AI use

**Show:** `RESEARCH.md`, then the README AI-use note.

**Say:**

I started with BM25 because exact numbers and section labels matter, and its ranking is easy to inspect. I can compare it with hybrid search on a separate test set. ChatGPT helped me analyze the handbook, compare design options, and review the code. My focus was to keep answers checkable against the source. Thank you for watching.

## Recording checklist

- Keep the recording under five minutes; trim long waits and pauses.
- Capture the screen and your own narration in the same recording.
- Show one Ollama-accepted answer with its section, one HR referral, and the fallback safeguard.
- Do not show `.env` contents, API keys, the personalized handbook file, or invitation details.
- Review the final video and confirm every spoken claim matches the code and output.
