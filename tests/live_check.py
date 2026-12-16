"""Live tests with your real key: score stability + prompt v1 vs v2.
Run from the project folder:  python tests/live_check.py
"""
import sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import app, groq, pandas as pd

key = app.get_key()
if not key or key.startswith("your_"):
    sys.exit("Put your real GROQ_API_KEY in a .env file first.")
client = groq.Groq(api_key=key, max_retries=6, timeout=60)
try:
    skills = app.extract_skills(client, "Data engineer. Must know Python and SQL. Docker and AWS are a plus.")
    print("Extracted:", skills)
    sample = app.load_csv(ROOT / "data/candidates.csv").iloc[[0, 1, 2, 5, 10]]
    for prompt in ["score_candidate_v1.txt", "score_candidate_v2.txt"]:
        rows = []
        for _, row in sample.iterrows():
            a = app.score_one(client, row, skills, prompt)["score"]; time.sleep(3)
            b = app.score_one(client, row, skills, prompt)["score"]; time.sleep(3)
            rows.append({"candidate_id": row.candidate_id, "run_1": a, "run_2": b})
        t = pd.DataFrame(rows); t["difference"] = (t.run_1 - t.run_2).abs()
        print(f"\n== {prompt} ==\n{t.to_string(index=False)}\nAverage difference: {t.difference.mean():.1f}")
except app.UserError as e:
    sys.exit(f"Stopped: {e}")
