# HR Handbook Assistant

A retrieval-based assistant for answering employee questions from the current HR handbook. It returns the handbook section used for a supported answer and asks the employee to contact HR when the handbook does not provide enough evidence.

## How it works

1. `load_handbook()` loads the generated handbook. The parser splits it into numbered subsections and keeps each section's text, tables, and procedures together. Appendix A is excluded because it contains superseded policies.
2. BM25 ranks sections using the question's terms. Synonym and abbreviation expansion helps match terms such as `WFH`, `CTC`, and `comp off` to handbook language.
3. When an OpenAI-compatible model is configured, the assistant sends only the best matching excerpts and asks for a JSON answer with a section citation.
4. The response checks reject invalid output, unsupported numbers, and citations outside the top-ranked evidence. Short or selected incomplete or contradictory answers use an extractive fallback. Unsupported or ambiguous questions receive an HR referral.

The assistant uses lexical BM25 retrieval; it does not currently use embeddings or hybrid search. See [RESEARCH.md](RESEARCH.md) for the design comparison and evaluation caveats.

## Setup

Use the invitation email address to generate your personalized handbook. Do not commit the generated files.

```powershell
python data/generate.py --me <your-invitation-email>
python -m pip install -r requirements.txt
```

Run the assistant from the project root:

```powershell
@'
from assistant import answer
print(answer("How many earned leave days can be carried forward?"))
print(answer("Does the company pay for a gym membership?"))
'@ | python -
```

The result has this shape:

```python
{"answer": "...", "section": "..."}
```

When evidence is insufficient, `section` is `None` and the answer asks the employee to contact HR.

## Optional local model

The answer path works without a model by using the extractive fallback. To use Ollama, install it and download a model such as `llama3.2`:

```powershell
ollama run llama3.2
```

Keep Ollama running. In another PowerShell window, set the OpenAI-compatible endpoint and model before running the assistant:

```powershell
$env:LLM_BASE_URL = 'http://localhost:11434/v1'
$env:LLM_MODEL = 'llama3.2'
```

Ollama does not require `LLM_API_KEY`. For other providers, configure `LLM_BASE_URL`, `LLM_MODEL`, and `LLM_API_KEY` in the environment. Never put API keys in source code or commit them.

## Tests and current evaluation

```powershell
python -m pytest -q
```

The latest LLM-disabled full run passed **38 tests**. The 30-question set in `tests/my_questions.json` also passed with Ollama `llama3.2`; that run used both model-generated answers and the extractive fallback. It is not a pure model accuracy score. These questions were used during development, so their results are not an independent holdout estimate. See [RESEARCH.md](RESEARCH.md) for more detail.

## Repository contents

- `assistant/`: handbook parsing, BM25 retrieval, answer generation, and fallback behavior.
- `data/generate.py`: assignment-provided personalized data generator.
- `tests/`: starter checks and the development question set.
- `RESEARCH.md`: chunking and retrieval choices, refusal strategy, and evaluation notes.
- [`docs/submission-demo-script.md`](docs/submission-demo-script.md): timed outline for the screen-and-voice submission video.

Generated handbook data, generated sample answers, local environment files, and the starter ZIP are excluded by `.gitignore`.

## AI-use note

ChatGPT was used to help analyze the handbook, compare design options, and implement and review parts of the assistant. The implementation and test behavior should be reviewed and understood before submission.
