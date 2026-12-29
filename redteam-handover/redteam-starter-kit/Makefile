.PHONY: check verify-tools smoke mapping mock

check:            ## The one command that says whether the repo is healthy
	ruff check .
	python -m pytest -q

# garak and PyRIT live in separate environments, so point at each package folder:
#   make verify-tools GARAK_DIR=/opt/garak/lib/python3.12/site-packages/garak PYRIT_DIR=...
verify-tools:     ## Every catalogue name exists in the installed garak and PyRIT
	python tools/verify_catalogue.py $(if $(GARAK_DIR),--garak-dir $(GARAK_DIR)) $(if $(PYRIT_DIR),--pyrit-dir $(PYRIT_DIR))

smoke:            ## Every catalogue entry really runs against the mock app (start the servers first)
	python tools/smoke_catalogue.py --garak $(GARAK) --pyrit-scan $(PYRIT_SCAN)

mapping:          ## Rebuild docs/mas-mapping.md from the config files
	python tools/mas_mapping.py > docs/mas-mapping.md

mock:             ## A pretend app to scan, on port 8900
	python tests/fixtures/mock_target.py --port 8900
