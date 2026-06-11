import sys
from utils import process_line

try:
    filename = sys.argv[1]
except IndexError:
    print("Usage: python main.py <filename>")
    sys.exit(1)

with open(filename, "r") as f:
    for i, line in enumerate(f):
        print(f"{i} : {process_line(i, line.strip())}")

