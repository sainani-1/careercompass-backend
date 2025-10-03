# CareerCompass Minimal Backend

## Setup
```bash
pip install -r requirements.txt
```

## Run FastAPI server
```bash
uvicorn app.main:app --reload
```

Visit [http://127.0.0.1:8000](http://127.0.0.1:8000) to test.

## Example Request
```bash
curl -X POST http://127.0.0.1:8000/api/recommendations \\
    -H "Content-Type: application/json" \\
    -d '{"skills": ["python", "machine learning"]}'
```
