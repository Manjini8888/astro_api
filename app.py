# app.py

from fastapi import FastAPI
import swisseph as swe

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello, FastAPI!"}

@app.get("/test-swe")
async def test_swe():
    try:
        version = swe.swe_version()
        return {"swisseph_version": version}
    except Exception as e:
        return {"error": str(e)}
