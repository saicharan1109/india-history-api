# India History API

A small [FastAPI](https://fastapi.tiangolo.com/) service that returns a single narrative paragraph summarising major themes in Indian history—from the Indus Valley through independence and the modern republic.

## Requirements

- Python 3.10+ (3.14 used locally is fine)

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run

```bash
uvicorn main:app --reload
```

- **API root:** [http://127.0.0.1:8000/](http://127.0.0.1:8000/) — JSON with `title` and `paragraph`
- **Alias:** [http://127.0.0.1:8000/history](http://127.0.0.1:8000/history) — JSON with `paragraph` only
- **OpenAPI docs:** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Project layout

| File | Purpose |
|------|---------|
| `main.py` | FastAPI app and history text |
| `requirements.txt` | `fastapi`, `uvicorn` |

## Licence

Add a licence file if you publish this beyond a personal demo.
