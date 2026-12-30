import re

with open("build.log") as file:
    for line in file:
        if "error" in line.lower():
            safe = re.sub(r"(password|token|secret|api_key)=\S+", r"\1=****", line, flags=re.IGNORECASE)
            print(safe.strip())