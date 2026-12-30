# AI Log Analyser

A personal practice project. It reads a log file, keeps the error and
warning lines, masks secrets and asks Gemini for the likely root cause.

## How it works
Log file -> filter lines -> mask secrets -> AI model -> explanation

## Run it
```
python -m pip install -U google-genai
export GEMINI_API_KEY="your-key"
python errors.py build.log
```
## Pipeline
A GitHub Actions workflow (run manually) fails a build on purpose.
The script then analyses the log and shows the result on the run summary.
The API key is stored as a GitHub secret.

- First run: traceback lines were filtered out, so I added them.
- AI explanations can be wrong (it once named the wrong swapped letters).

## Test results (made-up logs)
| Test | Result | Notes |
|---|---|---|
| Disk full | Right | |
| Port in use | Partly right | Suggested command had a mistake |
| Permission denied | Right | |
| Missing DB_HOST | Partly right | At first the warning was filtered out |
| Password in log | Right | Added masking for the colon format |

## What I learned
- My filter dropped a warning that explained the failure.
- AI can sound sure and still be wrong, so I check its commands.
- Retry temporary errors, stop on permanent ones.

## Limits
- Only reads error, warning and traceback lines.
- Masking misses formats such as "password is abc".
- Use made-up logs only, not real company data.
