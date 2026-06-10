import sys

try:
    filename = sys.argv[1]
except IndexError:
    print("Usage: python main.py <filename>")
    sys.exit(1)

def process_line(i, line):
    if i % 5 == 0:
        return "Multiple of 5"
    if "$" in line:
        return line.replace(" ", "_")
    if line.endswith("."):
        return line
    if line.startswith("{"):
        import json
        data = json.loads(line)
        data["even"] = i % 2 == 0
        return json.dumps(data)
    return "Nothing to display"

with open(filename, "r") as f:
    for i, line in enumerate(f):
        print(f"{i} : {process_line(i, line.strip())}")

