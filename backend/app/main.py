from fastapi import FastAPI

app = FastAPI(title="CodeInsight AI")

@app.get("/api/health")
def health():
    return {"status": "healthy", "application": "CodeInsight AI"}