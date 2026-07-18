from fastapi import FastAPI

app = FastAPI(title="ERP System", version="1.0.0")


@app.get("/")
def read_root():
    return {"message": "Fresh start", "status": "ready"}


@app.get("/health")
def health_check():
    return {"status": "ok"}
