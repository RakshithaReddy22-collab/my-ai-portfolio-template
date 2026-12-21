# Resume Shortlisting Assistant (AI-12)

## Problem and dataset source
Recruiters spend a long time comparing candidate summaries with a job description. This app takes a job description and a candidate CSV and returns a ranked, explained shortlist.

**Dataset:** `data/candidates.csv`, 48 **synthetic** rows generated for this project. It has no real people, names, gender, age or photos. C001 and C048 are intentionally identical for edge-case testing.

Columns: `candidate_id, degree, experience_years, skills, projects, certifications`

## AI workflow and prompts
1. Upload and validate the CSV (files with personal columns are refused).
2. Groq extracts must-have and nice-to-have skills as JSON: `prompts/extract_skills.txt`
3. pandas applies the minimum experience and degree filters.
4. Groq matches skills and rates relevance for each remaining candidate, receiving only experience, skills, projects and certifications: `prompts/score_candidate_v1.txt` (`v2` is kept as the tested prompt change).
5. pandas computes the 0-100 score with fixed weights: must-have 50, nice-to-have 15, experience 15, projects 15, certifications 5 (re-weighted if the JD has no skills of one type).
6. Groq writes a 2-line justification for each shortlisted candidate: `prompts/justify_candidate.txt`
7. The app shows the ranked table and a side-by-side comparison of any 2 candidates from the uploaded file. Candidates that have not been scored yet can be scored from the comparison section.

## Model name used
`openai/gpt-oss-120b` through the Groq API, temperature 0.

## Run locally
```bash
pip install -r requirements.txt
cp .env.example .env        # then put your real key in .env
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push this folder to GitHub.
2. On share.streamlit.io choose Create app, select the repo and `app.py`.
3. In Advanced settings > Secrets add: `GROQ_API_KEY = "your_key"`
4. Deploy and paste the link under "Live app link".

## Test results (pass / fail)
All 17 automated test cases pass (22 checks including parameterised cases, Groq mocked). Live stability results are recorded separately. Details: [test-log.md](test-log.md)

## Improvement and re-test
One prompt change: fixed 0/5/10 rating anchors (v2) instead of a free 0-10 rating (v1). Re-test with `python tests/live_check.py`.

Result: **the change did not help.** Across 5 candidates scored twice, the average difference between runs was 0.2 with v1 and 1.6 with v2 (one candidate moved from 70 to 62). The app therefore uses v1. Full numbers are in test-log.md section B.

## Responsible AI checks
- **Final hiring decisions stay with a human.** The output is a suggestion only, and the app says so on screen.
- Scoring uses only skills, experience, projects and certifications. Degree is used only as a user-chosen hard filter and is not sent for scoring.
- Files with name, gender, age or photo columns are refused (check is on column headers; review free text yourself).
- Only the fields each prompt needs are sent; the whole CSV is never sent.
- No real personal or confidential data is used.
- Identical profiles reuse the same score. Repeat-run stability is tested with `tests/live_check.py`.

## Live app link
https://my-ai-portfolio-template-dk2xhz8chjpmrpxefxs6da.streamlit.app/
