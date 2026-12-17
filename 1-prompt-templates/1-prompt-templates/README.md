# Prompt 01: <short title>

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
| ChatGPT |before   |   3       |  2.5   | 2.5  |   3      |
| ChatGPT | after   |   4.5     |  5     | 4.5  |   4.5    |
| Gemini  | before  |   3       |  2.5   | 3    |   2.5    |
| Gemini  | after   |   4.5     |  5     | 5    |   4.5    |
| Claude  | before  |   3       |  4     | 3.5  |   3.5    |
| Claude  | after   |   4.5     |  5     | 4.5  |   4.5    |
| Copilot | before  |   3.5     | 3.5    | 3.5  |   3.5    |
| Copilot | after   |   4.5     |  4.5   | 4.5  |   4.5    |

## Failure observed
- Responses could be too general and not properly structured.
- No clear instructions were given to avoid rushing the learning process.
## Change made
- Added a specific role of an experienced English trainer.
- Clearly defined the task.
- Specified JSON, CSV and Excel output formats.

## Result after change
Improved

## Honest conclusion
- The improved prompt produced better results across all four AI tools. Adding ROLE, TASK, CONTEXT, INSTRUCTIONS and FORMAT made the requirements clearer and reduced ambiguity. However, the scores are subjective evaluations, not scientifically measured accuracy results.