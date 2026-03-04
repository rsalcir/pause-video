SHELL := /bin/bash
VENV := $(CURDIR)/src/.venv
PYTHON := $(VENV)/bin/python

.PHONY: setup run

setup:
	cd src && ./setup.sh

run:
	@if [ ! -x "$(PYTHON)" ]; then \
		echo "Execute 'make setup' primeiro para criar a .venv."; \
		exit 1; \
	fi
	@$(PYTHON) src/main.py
