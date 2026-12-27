# Prompt 01: Advanced English learning roadmap

**Task:** i want learn advanced english

## Weak prompt (before)
```
i want learn advanced english  road map
```

## Improved prompt (after)
```
ROLE: assume yourself as 10 year expr  trainer advanced english language
TASK:to learn advanced english
CONTEXT:plan(6 month 3month ),beginer
INSTRUCTIONS / CONSTRAINTS:i cant able learn advanced english fast cause it my first other lanaguage learning procees
FORMAT / AUDIENCE / TONE: json csv EXCEL
```

## Scores (1 to 5)
| Tool    | Version | Relevance | Format | Tone | Accuracy |
|---------|---------|-----------|--------|------|----------|
| ChatGPT | before  | 3         | 2.5    | 2.5  | 3        |
| ChatGPT | after   | 4.5       | 5      | 4.5  | 4.5      |
| Gemini  | before  | 3         | 2.5    | 3    | 2.5      |
| Gemini  | after   | 4.5       | 5      | 5    | 4.5      |
| Claude  | before  | 3         | 4      | 3.5  | 3.5      |
| Claude  | after   | 4.5       | 5      | 4.5  | 4.5      |
| Copilot | before  | 3.5       | 3.5    | 3.5  | 3.5      |
| Copilot | after   | 4.5       | 4.5    | 4.5  | 4.5      |

## Failure observed
- Responses could be too general and not properly structured.
- No clear instructions were given to avoid rushing the learning process.

## Change made
- Added a specific role of an experienced English trainer.
- Clearly defined the task.
- Specified JSON, CSV and Excel output formats.

## Result after change
The improved prompt scored higher on every tool. For example, the ChatGPT average went from 2.75 to 4.6.

## Honest conclusion
The improved prompt produced better results across all four AI tools. Adding ROLE, TASK, CONTEXT, INSTRUCTIONS and FORMAT made the requirements clearer and reduced ambiguity. However, the scores are subjective evaluations, not scientifically measured accuracy results.

---

# Prompt 02: Summarise study notes

**Task:** I want a short summary of a long article before class.

## Weak prompt (before)
```
summarise this article
```

## Improved prompt (after)
```
ROLE: You are an academic writing assistant with 10 years of experience.
TASK: Summarise the article I paste below.
CONTEXT: I am a college student and I have 10 minutes to revise before class.
INSTRUCTIONS / CONSTRAINTS: Keep only the main ideas. Do not add facts that are not in the article. Maximum 100 words.
FORMAT / AUDIENCE / TONE: One-line summary, then 5 bullet points. Simple words.
```

## Scores (1 to 5)
| Tool    | Version | Relevance | Format | Tone | Accuracy |
|---------|---------|-----------|--------|------|----------|
| ChatGPT | before  | 2         | 3      | 2    | 2        |
| ChatGPT | after   | 4         | 4.5    | 4.5  | 4.5      |
| Gemini  | before  | 2         | 2      | 2    | 2        |
| Gemini  | after   | 4         | 4.5    | 4.5  | 4.5      |

## Failure observed
The weak prompt gave a general summary with no fixed structure and no word limit. It scored low on relevance, tone and accuracy (about 2 out of 5 on both tools).

## Change made
I added a role, my context (10 minutes to revise), a 100-word limit, a "do not add facts" rule and a fixed format (one line + 5 bullets).

## Result after change
The improved prompt followed the format and was more accurate. The average score went from 2.25 to 4.4 on ChatGPT and from 2.0 to 4.4 on Gemini.

## Honest conclusion
The improved prompt worked better on both tools. The scores are my own judgement, not a scientific measurement, and the result can change with a different article.

---

# Prompt 03: Fix a Python error

**Task:** My Python code shows an error and I want to understand and fix it.

## Weak prompt (before)
```
my python code is not working fix it
```

## Improved prompt (after)
```
ROLE: You are a senior Python developer who teaches beginners.
TASK: Find the bug in my code and fix it.
CONTEXT: I am a student learning Python. I will paste my code and the full error message below.
INSTRUCTIONS / CONSTRAINTS: First explain the cause in 2 simple sentences. Do not rewrite the whole program. Change only what is needed.
FORMAT / AUDIENCE / TONE: Cause, fixed code in a code block, then one tip to avoid this bug. Friendly tone.
```

## Scores (1 to 5)
| Tool    | Version | Relevance | Format | Tone | Accuracy |
|---------|---------|-----------|--------|------|----------|
| ChatGPT | before  | 2.5       | 2      | 2    | 2        |
| ChatGPT | after   | 4         | 4.5    | 4.5  | 4.5      |
| Gemini  | before  | 2         | 2      | 2    | 2        |
| Gemini  | after   | 4.5       | 5      | 4.5  | 5        |

## Failure observed
The weak prompt gave a vague answer. It did not explain the cause of the error clearly, and it scored about 2 out of 5 on both tools.

## Change made
I added a role, said I am a beginner, asked for the cause first, told it to change only what is needed, and set a format.

## Result after change
The improved prompt gave a clearer cause, a fixed code block and a tip. The average score went from 2.1 to 4.4 on ChatGPT and from 2.0 to 4.75 on Gemini.

## Honest conclusion
The improved prompt worked better on both tools, and Gemini scored slightly higher. The scores are my own judgement, and the result depends on the code and error I pasted.

---

# Prompt 04: Email to my professor

**Task:** I want to submit my mini-project to my professor by email.

## Weak prompt (before)
```
write a mail to my professor about my project
```

## Improved prompt (after)
```
ROLE: You are an expert in professional academic emails.
TASK: Write a mail to my professor submitting my mini-project, Resume Shortlisting Assistant.
CONTEXT: I am a college student. The project is on GitHub and deployed on Streamlit.
INSTRUCTIONS / CONSTRAINTS: Under 120 words. Leave placeholders for the GitHub link and live app link. Ask politely for feedback. Do not invent details.
FORMAT / AUDIENCE / TONE: Subject line, short body, signature. Audience is my professor. Polite and formal.
```

## Scores (1 to 5)
| Tool    | Version | Relevance | Format | Tone | Accuracy |
|---------|---------|-----------|--------|------|----------|
| ChatGPT | before  | 2         | 2      | 2    | 2        |
| ChatGPT | after   | 4.5       | 4.5    | 4.5  | 4.5      |
| Gemini  | before  | 2         | 2      | 2    | 2        |
| Gemini  | after   | 4.5       | 5      | 4.5  | 4.5      |

## Failure observed
The weak prompt gave a general email with no clear structure or subject line, and it scored about 2 out of 5 on both tools.

## Change made
I added the project name, the word limit, placeholders for links, a "do not invent details" rule and the audience (professor).

## Result after change
The improved prompt gave a short, formal email with a subject line. The average score went from 2.0 to 4.5 on ChatGPT and from 2.0 to 4.6 on Gemini.

## Honest conclusion
The improved prompt worked better on both tools. I still have to replace the link placeholders and check the details before sending the email.

---

# Prompt 05: Explain my project in an interview

**Task:** I want to explain my Resume Shortlisting project to an interviewer.

## Weak prompt (before)
```
help me explain my project in interview
```

## Improved prompt (after)
```
ROLE: You are an interview coach with 10 years of experience in campus placements.
TASK: Help me explain my Resume Shortlisting Assistant project in a 2-minute answer.
CONTEXT: I am a college student. The project uses Streamlit, Groq API and Pandas. It ranks candidates against a job description and explains each match.
INSTRUCTIONS / CONSTRAINTS: Use simple words. Do not invent results. Include one challenge I faced and how I fixed it.
FORMAT / AUDIENCE / TONE: 5 short points, then 3 likely follow-up questions. Audience is a recruiter. Confident and honest.
```

## Scores (1 to 5)
| Tool    | Version | Relevance | Format | Tone | Accuracy |
|---------|---------|-----------|--------|------|----------|
| ChatGPT | before  | 2         | 2      | 2    | 2        |
| ChatGPT | after   | 4.5       | 4.5    | 4.5  | 4.5      |
| Gemini  | before  | 2.5       | 3      | 2.4  | 2.3      |
| Gemini  | after   | 4.5       | 4.5    | 4.5  | 4.5      |

## Failure observed
The weak prompt gave general interview advice and did not use my project details. ChatGPT scored 2.0 on average and Gemini 2.55.

## Change made
I added the tools I used (Streamlit, Groq, Pandas), asked for 5 points and 3 follow-up questions, and told it not to invent results.

## Result after change
The improved prompt gave a project-specific 2-minute answer with follow-up questions. Both tools scored 4.5 on average.

## Honest conclusion
The improved prompt worked better on both tools. I still have to practise the answer in my own words, because the AI answer is only a starting point.
