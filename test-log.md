# Test log

## A. Automated tests (run on 16 Dec 2026, Groq mocked, no API key)

Run again with: `pip install pytest` then `python -m pytest tests/test_app.py -v`

| # | Test input | Expected | Result |
|---|---|---|---|
| 1 | Sample `candidates.csv` (48 rows) | Loads successfully | Pass |
| 2 | Empty file | Clear "empty" error | Pass |
| 3 | CSV with only 2 columns | "Missing required column(s)" error | Pass |
| 4 | CSVs with `name`, `gender`, `age`, `photo`, `Full Name`, `photo_url` columns | Each file refused | Pass (6/6) |
| 5 | Minimum experience = 3 | Only rows with 3+ years | Pass |
| 6 | Degree = MCA | Only MCA rows | Pass |
| 7 | Minimum experience = 59 | Empty result detected | Pass |
| 8 | **Edge:** JD with no clear skills (mocked empty AI reply) | Empty skill lists handled | Pass |
| 9 | **Edge:** two identical profiles (C001, C048) | Same cache key, same score for same AI reply | Pass |
| 10 | Known AI ratings | Score formula gives 48 with correct matched/missing | Pass |
| 11 | Scoring request payload | Only experience, skills, projects, certifications sent | Pass |
| 12 | AI returns non-JSON | Clear "invalid output" error | Pass |
| 13 | AI returns rating 999 | Clear "invalid rating" error | Pass |
| 14 | Groq connection failure | Clear "could not connect" error | Pass |
| 15 | Justification reply | Exactly 2 lines | Pass |

These verify the app's logic. They do not measure the live model's behaviour; that is section B.

## B. Live tests with Groq (to be run with your key)

Run `python tests/live_check.py` and copy the real numbers below.

### Score stability: same candidate scored twice

| Candidate | v1 run 1 | v1 run 2 | v2 run 1 | v2 run 2 |
|---|---|---|---|---|
| C001 | _pending_ | _pending_ | _pending_ | _pending_ |
| C002 | _pending_ | _pending_ | _pending_ | _pending_ |
| C003 | _pending_ | _pending_ | _pending_ | _pending_ |
| C006 | _pending_ | _pending_ | _pending_ | _pending_ |
| C011 | _pending_ | _pending_ | _pending_ | _pending_ |

### One prompt change and re-test

- **Change:** v1 lets the model pick any 0-10 rating. v2 replaces that with fixed 0/5/10 anchors. Nothing else differs.
- **v1 average difference between runs:** _pending_
- **v2 average difference between runs:** _pending_
- **Did it help?** _pending: write what you actually observe, including "no difference"_
