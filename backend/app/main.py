from fastapi import FastAPI

app = FastAPI(
    title="Insurance Chat RAG API",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {"status": "ok"}
