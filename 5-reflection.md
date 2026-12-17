
## What I worked on
- **Prompt templates:** Compared weak and structured prompts across ChatGPT, Gemini, Claude and Copilot.
- **AI coding:** Put together a Streamlit + Groq app for extracting details from payment invoices, with 5 sample invoices.
- **Productivity:** Prepared a presentation of my project using AI assistance.
- **Mini project:** Built and deployed a Resume Shortlisting Assistant using Streamlit, Groq and Pandas, with help from Claude for the code and debugging.

## What I learned
- A prompt with a clear role, task, context, constraints and format gives better answers than a one-line prompt.
- How to keep an API key safe using `.env`, `.gitignore` and Streamlit Secrets.
- How to commit and push code to GitHub and deploy an app on Streamlit Community Cloud.
- Free AI APIs have request limits, so an app should handle errors and avoid unnecessary calls.

## Challenges I faced
- I hit Groq's daily request limit while testing and had to reduce the number of candidates scored.
- Git commands and folder paths were confusing at first. Doing them one step at a time helped.
- My app first compared only shortlisted candidates, while the requirement was any two candidates, so it had to be fixed and redeployed.

## What surprised me
I expected a more detailed prompt to make scoring more consistent. When we tested it, the average difference between two runs went up from 0.2 to 1.6, so we kept the original prompt. A change that sounds better has to be tested.

## Responsible use of AI
- AI output can be wrong, so it needs to be checked by a person.
- Personal details like name, gender, age and photos should not influence hiring.
- The final hiring decision should always stay with a human.
- I used AI tools heavily for code, documents and guidance in this portfolio.

## What I want to do next
- Understand every part of my code well enough to change it myself.
- Add PDF upload to the invoice extractor.
- Test my apps on larger datasets.
