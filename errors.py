import os
import re
import sys
import time
from google import genai

if len(sys.argv) < 2:
    sys.exit("Usage: python errors.py <logfile>")
if not os.path.isfile(sys.argv[1]):
    sys.exit(f"File not found: {sys.argv[1]}")

# 1. Read the log, keep error lines, hide secrets
lines = []
with open(sys.argv[1]) as file:
    for line in file:
        # if "error" in line.lower() or "warn" in line.lower():/
        text = line.lower()
        if "error" in text or "warn" in text or "traceback" in text or 'file "' in text:
            # safe = re.sub(r"(password|token|secret|api_key)=\S+", r"\1=****", line, flags=re.IGNORECASE)
            safe = re.sub(r"(password|token|secret|api_key)(\s*[=:]\s*)\S+", r"\1\2****", line, flags=re.IGNORECASE)
            lines.append(safe.strip())

# 2. Write the question
prompt = "These lines are from one log. Find the root cause, say which errors may be only symptoms or unrelated, and say if you are unsure, and suggest one next step::\n" + "\n".join(lines)
print(prompt)

# 3. Ask the AI, retrying if it is busy
client = genai.Client()
for attempt in range(1, 4):
    try:
        answer = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
        print(answer.output_text)
        summary = os.getenv("GITHUB_STEP_SUMMARY")
        if summary:
            with open(summary, "a") as out:
                out.write(answer.output_text)
        break
    except Exception as error:
        print(f"Attempt {attempt} failed: {error}")
        if getattr(error, "status_code", None) not in (429, 500, 503):
            print("This error will not fix itself. Check your code or key.")
            break
        if attempt < 3:
            time.sleep(10 * attempt)
else:
    print("AI service unavailable. Try again later.")