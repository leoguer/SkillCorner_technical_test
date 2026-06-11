# Mark targets as phony (not actual files) to ensure they always run
.PHONY: install test run

# Install dependencies
install:
	pip install -r requirements.txt

# Run all tests
test:
	python -m pytest test_utils.py -v

# Run the program
run:
	python main.py $(FILE)
