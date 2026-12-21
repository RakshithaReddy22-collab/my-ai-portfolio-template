"""Offline tests. No API key needed: Groq is replaced by a fake client."""
import io, json, sys
from pathlib import Path
from types import SimpleNamespace as N
import pytest
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import app, groq, httpx


class Fake:
    def __init__(self, reply=None, error=None):
        self.calls, self.reply, self.error = [], reply, error
        self.chat = N(completions=N(create=self.create))
    def create(self, **kw):
        self.calls.append(kw)
        if self.error: raise self.error
        text = self.reply if isinstance(self.reply, str) else json.dumps(self.reply)
        return N(choices=[N(message=N(content=text))])

def df(): return app.load_csv(ROOT / "data/candidates.csv")
JD = {"must_have": ["Python", "SQL"], "nice_to_have": ["Docker"]}
OK = {"matched_must": ["Python"], "matched_nice": [], "experience_fit": 10, "project_fit": 5, "certification_fit": 0}

def test_01_valid_csv(): assert len(df()) >= 40
def test_02_empty_file():
    with pytest.raises(app.UserError, match="empty"): app.load_csv(io.StringIO(""))
def test_03_missing_column():
    with pytest.raises(app.UserError, match="Missing"): app.load_csv(io.StringIO("candidate_id,degree\nC1,BE"))
@pytest.mark.parametrize("col", ["name", "gender", "age", "photo", "Full Name", "photo_url"])
def test_04_personal_columns_refused(col):
    with pytest.raises(app.UserError, match="refused"): app.load_csv(io.StringIO(f"candidate_id,{col}\nC1,x"))
def test_05_experience_filter():
    d = df(); r = app.apply_filters(d, 3, d.degree.unique())
    assert len(r) and (r.experience_years >= 3).all()
def test_06_degree_filter():
    assert set(app.apply_filters(df(), 0, ["MCA"]).degree) == {"MCA"}
def test_07_empty_result(): assert app.apply_filters(df(), 59, ["MCA"]).empty
def test_08_jd_with_no_skills():
    assert app.extract_skills(Fake({"must_have": [], "nice_to_have": []}), "Nice person wanted") == {"must_have": [], "nice_to_have": []}
def test_09_identical_profiles():
    d = df(); a, b = d.iloc[0], d.iloc[-1]
    assert app.profile_key(a) == app.profile_key(b)
    assert app.score_one(Fake(OK), a, JD) == app.score_one(Fake(OK), b, JD)
def test_10_score_formula():
    r = app.score_one(Fake(OK), df().iloc[0], JD)
    assert r == {"score": 48, "matched": ["Python"], "missing": ["SQL", "Docker"]}
def test_11_only_allowed_fields_sent():
    f = Fake(OK); app.score_one(f, df().iloc[0], JD)
    sent = json.loads(f.calls[0]["messages"][1]["content"])["candidate"]
    assert set(sent) == set(app.PROFILE)
def test_12_invalid_json():
    with pytest.raises(app.UserError, match="invalid output"): app.ask(Fake("not json"), "extract_skills.txt", {})
def test_13_invalid_rating():
    with pytest.raises(app.UserError, match="invalid rating"): app.score_one(Fake({**OK, "project_fit": 999}), df().iloc[0], JD)
def test_14_api_error():
    e = groq.APIConnectionError(request=httpx.Request("POST", "https://api.groq.com"))
    with pytest.raises(app.UserError, match="connect"): app.ask(Fake(error=e), "extract_skills.txt", {})
def test_15_two_line_justification():
    f = Fake({"line1": "Has Python.", "line2": "Lacks SQL."})
    assert app.justify(f, df().iloc[0], {"matched": [], "missing": []}).count("\n") == 1
def test_16_incomplete_justification():
    f = Fake({"line1": "Has Python."})
    out = app.justify(f, df().iloc[0], {"matched": ["Python"], "missing": ["AWS"]})
    assert out == "Has Python.\nNot shown in this profile: AWS." and len(f.calls) == 2
def test_17_compare_any_two(monkeypatch):
    from streamlit.testing.v1 import AppTest
    def create(**kw):
        s = kw["messages"][0]["content"]
        d = {"line1": "Strength.", "line2": "Gap."} if s.startswith("Explain") else OK
        return N(choices=[N(message=N(content=json.dumps(d)))])
    client = N(chat=N(completions=N(create=create)))
    def page(client, path, jd):
        import app
        app.compare(client, app.load_csv(path), jd)
    at = AppTest.from_function(page, args=(client, str(ROOT / "data/candidates.csv"), JD)).run()
    at.selectbox[0].select("C040").run()
    at.selectbox[1].select("C047").run()
    assert [m.value for m in at.metric] == ["Not scored yet"] * 2
    at.button[0].click().run()
    assert not at.exception
    assert [m.value for m in at.metric] == ["48 / 100"] * 2
