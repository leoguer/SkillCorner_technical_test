.PHONY: install test run run-custom clean

# Install dependencies
install:
	pip install pytest

# Run all tests
test:
	python -m pytest test_utils.py -v

# Run the program
run:
	python main.py $(FILE)
	
# Clean cache files
clean:
	rm -rf __pycache__ .pytest_cache *.pyc
