# AI Coding: Payment Invoice Extractor

A small Streamlit app that reads payment invoices and uses the Groq API (`openai/gpt-oss-20b`) to pull out the key details into a table. I built it with the help of AI-generated code.

## What it extracts
| Field | Meaning |
|-------|---------|
| name | Name on the invoice |
| client_name | The client being billed |
| payment | The payment amount |

## Files
| File | Purpose |
|------|---------|
| `file_extraction.py` | The Streamlit app |
| `5_sample_payment_invoices/` | 5 sample invoices (INV-001 to INV-005) for testing |
| `log.md` | Log of the invoices I processed and the results |

## How to run
```
streamlit run file_extraction.py
```
Set your Groq key as `GROQ_API_KEY` (in a `.env` file or in Streamlit secrets). Never commit the real key.

## How I used AI
I described the task to an AI tool, got the first version of the code, ran it on the 5 sample invoices, and fixed what did not work. The results are in `log.md`.

## Bug found and fixed

**Where I found it:** While testing my Resume Shortlisting Assistant, which I built with the help of AI-generated code.

**The bug:** After I clicked "Shortlist", the app stopped with the error *"The AI returned an incomplete justification"*. The AI sometimes returned fewer reasons than expected, and my code treated that as a failure. No shortlist was shown, even though the scoring had worked.

**How I found the cause:** I read the error, found the function that builds the justification, and saw that it accepted the AI reply only if every line was complete. One incomplete line from the AI was enough to block the whole result.

**The fix:**
1. The app now retries the AI call once.
2. If a line is still incomplete, the app fills it from the candidate's matched and missing skills, which are already known.
3. I added a test that simulates an incomplete AI reply and checks that the app still shows a complete shortlist.

**Result:** The shortlist now loads every time, and the test passes.

**What I learned:** AI output can be incomplete or in the wrong format, so code must check it and have a fallback instead of trusting it fully.
