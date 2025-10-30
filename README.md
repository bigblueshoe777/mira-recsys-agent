# MIRA — Movie Recommendation Agent (Skeleton)

Minimal agent-like recommendation loop with retrieval + simple ranking.
Focus: clean structure, tests, and a path to expand.

## Quickstart
```bash
python -m venv .venv && . .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
pytest -q
```

## Structure
- `src/mira/retrieval.py` — naive metadata retrieval
- `src/mira/ranking.py` — simple scoring
- `src/mira/agent.py` — pipeline glue
