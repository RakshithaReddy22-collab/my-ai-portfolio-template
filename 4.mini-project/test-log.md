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
| 16 | AI returns an incomplete justification | Retries once, then completes it from matched/missing skills | Pass |
| 17 | Compare two candidates that are not in the shortlist | Both can be selected, scored and shown side by side with justifications | Pass |

These verify the app's logic. They do not measure the live model's behaviour; that is section B.

## B. Live tests with Groq (run on 16 Dec 2026, openai/gpt-oss-120b, temperature 0)

Command: `python tests/live_check.py`
JD: "Data engineer. Must know Python and SQL. Docker and AWS are a plus."

### Score stability: same candidate scored twice

| Candidate | v1 run 1 | v1 run 2 | v1 diff | v2 run 1 | v2 run 2 | v2 diff |
|---|---|---|---|---|---|---|
| C001 | 83 | 83 | 0 | 88 | 88 | 0 |
| C002 | 3 | 4 | 1 | 15 | 15 | 0 |
| C003 | 71 | 71 | 0 | 72 | 72 | 0 |
| C006 | 86 | 86 | 0 | 95 | 95 | 0 |
| C011 | 61 | 61 | 0 | 70 | 62 | 8 |
| **Average** | | | **0.2** | | | **1.6** |

### One prompt change and re-test

- **Change:** v1 lets the model pick any 0-10 rating. v2 replaces that with fixed 0/5/10 anchors. Nothing else differs.
- **Did it help?** No. The average difference between runs rose from 0.2 to 1.6. Four of five candidates were identical across v2 runs, but C011 moved by 8 points. With coarse 0/5/10 ratings, one changed rating shifts the score a lot.
- **Decision:** the app uses v1. This is a small sample (5 candidates, 2 runs each), and temperature 0 does not guarantee identical output.

A later wording fix to the justification prompt (not calling missing skills "required") does not affect scoring and is separate from this test.
