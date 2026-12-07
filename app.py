from pathlib import Path
from typing import Optional
from fastapi import FastAPI, Query
from jobfeed.feed import load, search

app = FastAPI(title="Job Feed API")

DATA_PATH = Path(__file__).parent / "data" / "jobs.json"
JOBS_DATA = load(str(DATA_PATH))


@app.get("/")
def health_check():
    return {"status": "ok", "usage": "/jobs?city=Pune&q=analyst"}


@app.get("/jobs")
def get_jobs(
    city: Optional[str] = Query(default=None),
    q: Optional[str] = Query(default=None),
    fresher_only: bool = Query(default=True),
):
    return search(
        JOBS_DATA,
        city=city,
        role_contains=q,
        fresher_only=fresher_only,
    )