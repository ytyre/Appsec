from fastapi import FastAPI

app = FastAPI(title="Hardened FastAPI Reference")

@app.get("/health")
def health():
    return {"status": "ok"}
