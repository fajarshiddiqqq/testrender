from fastapi import FastAPI


app = FastAPI(
    title="Simple FastAPI",
    description="A minimal FastAPI starter application.",
    version="1.0.0",
)


@app.get("/")
async def read_root():
    return {"message": "Hello, FastAPI!"}


@app.get("/health")
async def health_check():
    return {"status": "ok"}
