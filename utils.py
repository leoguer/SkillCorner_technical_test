import json

def process_line(i, line):
    if i % 5 == 0:
        return "Multiple of 5"
    if "$" in line:
        return line.replace(" ", "_")
    if line.rstrip("\r\n").endswith("."):
        return line
    if line.startswith("{"):
        try:
            data = json.loads(line)
            data["even"] = i % 2 == 0
            return json.dumps(data)
        except json.JSONDecodeError:
            pass
    return "Nothing to display"