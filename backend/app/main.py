from fastapi import FastAPI

app = FastAPI(
    title="JobHunter AI",
    version="0.1.0"
)

@app.get("/")
def root():
    return {
        "message": "JobHunter AI API is running 🚀"
    }