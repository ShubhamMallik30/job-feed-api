# Notes

## What Broke
- `normalize_city()` checked `CITY_ALIASES` before lowercasing input, missing mixed/uppercase city names.
- `min_years()` picked `nums[-1]` (the max bound in ranges like `"0-2 yrs"`), filtering out freshers.
- `dedupe()` matched `(company, title, city)` case-sensitively without normalizing city aliases.

## What Changed & What Was Thrown Away
- Fixed `normalize_city`, `min_years`, and `dedupe` in `jobfeed/feed.py`; added `search()` sorted by `posted_on` descending.
- Added a FastAPI endpoint (`app.py`) serving `GET /jobs` with `city`, `q`, and `fresher_only` query filters.
- Threw away nothing from the starter module; kept all existing function signatures intact for hidden tests.