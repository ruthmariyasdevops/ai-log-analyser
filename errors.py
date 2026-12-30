import re
from google import genai

lines = []
with open("build.log") as file:
    for line in file:
        if "error" in line.lower():
            safe = re.sub(r"(password|token|secret|api_key)=\S+", r"\1=****", line, flags=re.IGNORECASE)
            lines.append(safe.strip())

prompt = "These lines are from one log. Find the root cause, say which errors may be only symptoms or unrelated, and say if you are unsure:\n" + "\n".join(lines)
print(prompt)

client = genai.Client()
answer = client.interactions.create(model="gemini-3.5-flash-lite", input=prompt)
print(answer.output_text)