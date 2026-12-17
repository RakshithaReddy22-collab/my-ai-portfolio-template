import json
import os
import re
from pathlib import Path

import groq
import pandas as pd
import streamlit as st
from dotenv import load_dotenv

MODEL = "openai/gpt-oss-120b"
SCORE_PROMPT = os.getenv("SCORE_PROMPT", "score_candidate_v1.txt")
PROMPTS = Path(__file__).parent / "prompts"
REQUIRED = ["candidate_id", "degree", "experience_years", "skills", "projects", "certifications"]
PROFILE = ["experience_years", "skills", "projects", "certifications"]
BANNED = {"name", "names", "firstname", "lastname", "fullname", "surname", "gender", "sex",
          "age", "dob", "birth", "birthdate", "birthday", "photo", "photos", "photograph",
          "image", "picture", "pic", "avatar", "headshot"}


class UserError(Exception):
    pass


def load_csv(file):
    try:
        df = pd.read_csv(file, keep_default_na=False)
    except pd.errors.EmptyDataError:
        raise UserError("The file is empty. Please upload a CSV with candidate data.")
    except (pd.errors.ParserError, UnicodeDecodeError):
        raise UserError("This file could not be read. Please upload a valid UTF-8 CSV.")
    personal = []
    for col in df.columns:
        spaced = re.sub(r"([a-z])([A-Z])", r"\1 \2", str(col))
        words = set(re.findall(r"[a-z]+", spaced.lower()))
        if words & BANNED:
            personal.append(str(col))
    if personal:
        raise UserError("File refused. It contains personal column(s): " + ", ".join(personal)
                        + ". Remove names, gender, age and photos, then upload again.")
    df.columns = [c.strip().lower() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise UserError("Wrong file. Missing required column(s): " + ", ".join(missing))
    df = df[REQUIRED].copy()
    if df.empty:
        raise UserError("The file has headers but no candidate rows.")
    for c in REQUIRED:
        df[c] = df[c].astype(str).str.strip()
    if (df.candidate_id == "").any() or df.candidate_id.duplicated().any():
        raise UserError("Every candidate_id must be filled in and unique.")
    df["experience_years"] = pd.to_numeric(df.experience_years, errors="coerce")
    if df.experience_years.isna().any() or (~df.experience_years.between(0, 60)).any():
        raise UserError("experience_years must be a number between 0 and 60 in every row.")
    return df


def apply_filters(df, min_exp, degrees):
    return df[(df.experience_years >= min_exp) & df.degree.isin(degrees)]


def get_key():
    try:
        if "GROQ_API_KEY" in st.secrets:
            return st.secrets["GROQ_API_KEY"]
    except Exception:
        pass
    load_dotenv()
    return os.getenv("GROQ_API_KEY")


def ask(client, prompt_file, payload):
    system = (PROMPTS / prompt_file).read_text(encoding="utf-8")
    for _ in range(2):
        try:
            r = client.chat.completions.create(
                model=MODEL, temperature=0, seed=42, reasoning_effort="low",
                response_format={"type": "json_object"},
                messages=[{"role": "system", "content": system},
                          {"role": "user", "content": json.dumps(payload)}])
            data = json.loads(r.choices[0].message.content)
            if isinstance(data, dict):
                return data
        except groq.AuthenticationError:
            raise UserError("Groq rejected the API key. Check GROQ_API_KEY.")
        except groq.RateLimitError:
            raise UserError("Groq rate limit reached. Wait a minute and click the button again.")
        except groq.APIConnectionError:
            raise UserError("Could not connect to Groq. Check your internet and retry.")
        except groq.BadRequestError as e:
            if "json" not in str(e).lower():
                raise UserError(f"Groq rejected the request: {e}")
        except groq.APIError as e:
            raise UserError(f"Groq API error: {e}")
        except (json.JSONDecodeError, TypeError):
            pass
    raise UserError("The AI returned invalid output twice. Please try again.")


def clean_list(value):
    if not isinstance(value, list) or not all(isinstance(x, str) for x in value):
        raise UserError("The AI returned an invalid skills list. Please try again.")
    out = {}
    for x in value:
        if x.strip():
            out.setdefault(x.strip().lower(), x.strip())
    return list(out.values())


def extract_skills(client, jd):
    d = ask(client, "extract_skills.txt", {"job_description": jd})
    must = clean_list(d.get("must_have"))
    nice = clean_list(d.get("nice_to_have"))
    nice = [s for s in nice if s.lower() not in {m.lower() for m in must}]
    return {"must_have": must, "nice_to_have": nice}


def score_one(client, row, jd_skills, prompt_file=SCORE_PROMPT):
    # Only the four allowed fields are sent: no candidate_id, no degree.
    profile = {c: row[c] for c in PROFILE}
    profile["experience_years"] = float(profile["experience_years"])
    d = ask(client, prompt_file, {"job": jd_skills, "candidate": profile})

    def matched(key, allowed):
        got = {s.lower() for s in clean_list(d.get(key))}
        return [s for s in allowed if s.lower() in got]

    must, nice = jd_skills["must_have"], jd_skills["nice_to_have"]
    mm, mn = matched("matched_must", must), matched("matched_nice", nice)
    fits = {}
    for k in ["experience_fit", "project_fit", "certification_fit"]:
        v = d.get(k)
        if not isinstance(v, (int, float)) or isinstance(v, bool) or not 0 <= v <= 10:
            raise UserError("The AI returned an invalid rating. Please try again.")
        fits[k] = v
    # All counting and totals are done with pandas, never by the LLM.
    def share(all_skills, hits):
        return pd.Series(all_skills).isin(hits).mean() if all_skills else None
    parts = pd.DataFrame({
        "value": [share(must, mm), share(nice, mn), fits["experience_fit"] / 10,
                  fits["project_fit"] / 10, fits["certification_fit"] / 10],
        "weight": [50, 15, 15, 15, 5]}).dropna()
    score = int(round((parts.value.astype(float) * parts.weight).sum() / parts.weight.sum() * 100))
    return {"score": score, "matched": mm + mn,
            "missing": [s for s in must + nice if s not in mm + mn]}


def justify(client, row, result):
    payload = {c: row[c] for c in PROFILE}
    payload["experience_years"] = float(payload["experience_years"])
    payload.update(matched_skills=result["matched"], missing_skills=result["missing"])
    lines = ["", ""]
    for _ in range(2):
        d = ask(client, "justify_candidate.txt", payload)
        lines = [" ".join(str(d.get(k) or "").split()) for k in ("line1", "line2")]
        if all(lines):
            return "\n".join(lines)
    # Incomplete twice: fill the gap from the verified match data instead of failing the shortlist.
    matched, missing = ", ".join(result["matched"]), ", ".join(result["missing"])
    lines[0] = lines[0] or (f"Matches {matched}." if matched else "No listed job skills were matched.")
    lines[1] = lines[1] or (f"Not shown in this profile: {missing}." if missing else "No skill gaps identified.")
    return "\n".join(lines)


def profile_key(row):
    return tuple(str(row[c]).strip().lower() for c in PROFILE)


def main():
    st.set_page_config(page_title="Resume Shortlisting Assistant", layout="wide")
    st.title("Resume Shortlisting Assistant")
    st.warning("AI suggestions only. Final hiring decisions stay with a human. "
               "Do not upload real personal or confidential data.")

    st.header("1. Upload candidates")
    file = st.file_uploader("Upload candidates.csv", type="csv")
    if file is None:
        st.info("Upload a CSV to begin. A sample is in data/candidates.csv")
        return
    try:
        df = load_csv(file)
    except UserError as e:
        st.error(str(e))
        return
    st.success(f"File valid: {len(df)} candidates loaded")
    st.dataframe(df, hide_index=True)

    st.header("2. Job description")
    jd = st.text_area("Paste the job description", height=150)
    if st.session_state.get("jd") != jd:
        for k in ["skills", "results", "cache", "notes"]:
            st.session_state.pop(k, None)
        st.session_state.jd = jd
    key = get_key()
    client = groq.Groq(api_key=key, max_retries=6, timeout=60) if key else None
    if not client:
        st.error("GROQ_API_KEY not found. Add it to .env or Streamlit Secrets.")
    if st.button("Extract skills", disabled=not client):
        st.session_state.pop("results", None)
        st.session_state.pop("cache", None)
        st.session_state.pop("notes", None)
        if not jd.strip():
            st.error("Please paste a job description first.")
        else:
            try:
                with st.spinner("Reading the job description..."):
                    st.session_state.skills = extract_skills(client, jd)
            except UserError as e:
                st.error(str(e))
    skills = st.session_state.get("skills")
    if not skills:
        return
    st.json(skills)
    if not skills["must_have"] and not skills["nice_to_have"]:
        st.warning("No clear skills found in this job description. Add the required skills and try again.")
        return

    st.header("3. Hard filters")
    c1, c2, c3 = st.columns(3)
    min_exp = c1.number_input("Minimum experience (years)", 0.0, 60.0, 0.0, 0.5)
    all_degrees = sorted(df.degree.unique())
    degrees = c2.multiselect("Allowed degrees", all_degrees, default=all_degrees)
    top_n = c3.number_input("Shortlist size", 1, 50, 10)
    pool = apply_filters(df, min_exp, degrees)
    st.write(f"**{len(pool)} of {len(df)}** candidates pass the filters.")
    if pool.empty:
        st.warning("No candidates match these filters. Relax them and try again.")
        compare(client, df, skills)
        return

    signature = (jd, pool.to_csv(index=False), int(top_n))
    if st.button("Score candidates"):
        cache = st.session_state.setdefault("cache", {})
        bar = st.progress(0.0)
        rows = []
        try:
            for i, (_, row) in enumerate(pool.iterrows(), 1):
                k = profile_key(row)
                if k not in cache:
                    cache[k] = score_one(client, row, skills)
                rows.append({**row.to_dict(), **cache[k]})
                bar.progress(i / len(pool), text=f"Scored {i} of {len(pool)}")
            short = (pd.DataFrame(rows)
                     .sort_values(["score", "candidate_id"], ascending=[False, True])
                     .head(int(top_n)).reset_index(drop=True))
            notes, texts = st.session_state.setdefault("notes", {}), []
            with st.spinner("Writing justifications..."):
                for _, row in short.iterrows():
                    k = profile_key(row)
                    if k not in notes:
                        notes[k] = justify(client, row, row)
                    texts.append(notes[k])
            short["justification"] = texts
            short.insert(0, "rank", short.score.rank(method="min", ascending=False).astype(int))
            st.session_state.results = (signature, short)
        except UserError as e:
            st.error(f"{e} (Candidates already scored are saved; clicking again resumes.)")

    saved = st.session_state.get("results")
    if not saved or saved[0] != signature:
        st.info("Click Score candidates to build the shortlist for these filters.")
        compare(client, df, skills)
        return
    short = saved[1]

    st.header("4. Ranked shortlist")
    view = short.assign(matched_skills=short.matched.str.join(", "),
                        missing_skills=short.missing.str.join(", "))
    view = view[["rank", "candidate_id", "score", "matched_skills", "missing_skills", "justification"]]
    st.dataframe(view, hide_index=True, row_height=70,
                 column_config={"justification": st.column_config.TextColumn(width="large")})
    a, b = st.columns(2)
    a.metric("Shortlisted", len(short))
    b.metric("Average score", f"{short.score.mean():.1f}")
    st.download_button("Download shortlist (CSV)", view.to_csv(index=False), "shortlist.csv")

    compare(client, df, skills)


def compare(client, df, skills):
    st.header("5. Compare two candidates")
    st.caption("Pick any 2 candidates from the uploaded file, shortlisted or not.")
    if len(df) < 2:
        st.info("At least two candidates are needed to compare.")
        return
    cache = st.session_state.setdefault("cache", {})
    notes = st.session_state.setdefault("notes", {})
    ids = df.candidate_id.tolist()
    left, right = st.columns(2)
    first = left.selectbox("Candidate A", ids, index=0)
    second = right.selectbox("Candidate B", [x for x in ids if x != first])
    rows = [df[df.candidate_id == cid].iloc[0] for cid in (first, second)]
    keys = [profile_key(r) for r in rows]
    if any(k not in cache or k not in notes for k in keys):
        if st.button("Score these two candidates", disabled=client is None):
            try:
                with st.spinner("Scoring..."):
                    for row, k in zip(rows, keys):
                        if k not in cache:
                            cache[k] = score_one(client, row, skills)
                        if k not in notes:
                            notes[k] = justify(client, row, cache[k])
            except UserError as e:
                st.error(str(e))
    for col, r, k in zip((left, right), rows, keys):
        res = cache.get(k)
        with col.container(border=True):
            st.subheader(r.candidate_id)
            st.metric("Score", f"{res['score']} / 100" if res else "Not scored yet")
            fields = [("Degree", r.degree), ("Experience", f"{r.experience_years:g} years"),
                      ("Skills", r.skills)]
            if res:
                fields += [("Matched skills", ", ".join(res["matched"]) or "None"),
                           ("Missing skills", ", ".join(res["missing"]) or "None")]
            fields += [("Projects", r.projects), ("Certifications", r.certifications)]
            if k in notes:
                fields += [("Justification", notes[k].replace("\n", "  \n"))]
            for label, value in fields:
                st.markdown(f"**{label}**  \n{value}")


if __name__ == "__main__":
    main()
