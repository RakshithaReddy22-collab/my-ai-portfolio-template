# Project Summary: Resume Shortlisting Assistant

**Prepared with:** an AI assistant (the AI wrote the first draft and I checked it against my project).

## Summary
The Resume Shortlisting Assistant is a Streamlit web app that helps a recruiter shortlist candidates for a job. The recruiter pastes a job description and uploads a CSV of candidates. The app uses the Groq API to read the job description and pick out the required skills. Pandas then does all the counting, filtering and score maths, so the numbers are not made up by the AI.

Each candidate gets a score out of 100: must-have skills 50, nice-to-have skills 15, experience 15, projects 15 and certifications 5. The app shows a ranked shortlist with a short explanation for each candidate, and the recruiter can compare any 2 candidates side by side.

## Key points
- Built with Streamlit, Groq and Pandas, and deployed on Streamlit Community Cloud.
- Uses synthetic candidate data only. Columns such as name, gender and age are rejected, to keep the screening fair.
- Tested with 17 automated test cases (22 checks) and a live stability check.
- I tried a second scoring prompt, but it gave less stable scores in my test, so I kept the original one.

## What I learned
AI is useful for reading text, but code should do the calculations and check the AI's answers. Testing a change, even when it fails, gives an honest result.
