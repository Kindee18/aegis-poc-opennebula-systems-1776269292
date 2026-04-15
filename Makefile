SHELL := /bin/bash

.PHONY: test

# Install dependencies
install:
	pip3 install -r requirements.txt

# Run tests
test:
	pytest tests/test_main.py -v

# Clean up
clean:
	rm -rf .terraform
	rm -rf terraform/.terraform
	terraform -chdir=terraform destroy -auto-approve
