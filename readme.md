# Log File Processor
 
A Python command-line tool that processes log files according to specific transformation rules.
 
## Description
 
This program reads a log file and applies a set of prioritized rules to each line, outputting the transformed data with line numbers.
 
## Installation
 
No external dependencies required. The program uses only Python standard library modules (`json`, `sys`).

## Usage

Run the program with a log file as argument:

```bash
python main.py data.log
```

## Available Commands (Makefile)

| Command | Description |
|---------|-------------|
| `make install` | Install test dependencies (pytest) |
| `make test` | Run all tests |
| `make run` | Run with default file (`data.log`) |
| `make run-custom FILE=other.log` | Run with custom file |
| `make clean` | Remove cache files |

### Example with argument:

```bash
make run-custom FILE=other.log
```

## python version

The program is tested with Python 3.11.0
