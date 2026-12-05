
from fastapi import FastAPI

app = FastAPI(
    title="Webhook Integration Engine",
    description="A reliable and secure webhook delivery platform.",
    version="0.1.0",
)


@app.get("/")
async def root():
    return {
        "service": "Webhook Integration Engine",
        "version": "0.1.0",
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {"status": "healthy"}
