SHELL := /bin/bash
.PHONY: help tools-test report report-strict clean

REPORTS_DIR ?= reports
REPORT_FLAGS ?=
REPORT_CMD = python3 tools/generate_report.py $(REPORT_FLAGS)

help:
	@echo "Targets:"
	@echo "  tools-test     Run Python tooling unit tests"
	@echo "  report         Generate reports/traceability.md & .json"
	@echo "  report-strict  Generate report & enforce CI gate"
	@echo "  clean          Remove generated reports"

tools-test:
	python3 -m unittest discover -s tools -v

report:
	$(REPORT_CMD)

report-strict:
	$(REPORT_CMD) --strict

clean:
	rm -rf "$(REPORTS_DIR)"/*.{md,json,xml,txt}
