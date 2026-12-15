PYTHON = python3
CONFIG ?= config.json

.PHONY: install run debug clean lint lint-ui \
        lint-strict package package-demo

install:
	$(PYTHON) -m pip install -r requirements.txt

run:
	$(PYTHON) pac-man.py $(CONFIG)

debug:
	$(PYTHON) -m pdb pac-man.py $(CONFIG)

clean:
	find . -type d -name "__pycache__" \
		-not -path "./.venv/*" -prune -exec rm -rf {} +
	rm -rf .mypy_cache .pytest_cache build dist

lint:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-ui:
	$(PYTHON) -m flake8 pacman/ui tests practice.py test_hud.py
	$(PYTHON) -m mypy pacman/ui tests practice.py test_hud.py \
		--warn-return-any \
		--warn-unused-ignores \
		--ignore-missing-imports \
		--disallow-untyped-defs \
		--check-untyped-defs

lint-strict:
	$(PYTHON) -m flake8 .
	$(PYTHON) -m mypy . --strict

package:
	$(PYTHON) -m PyInstaller --clean --noconfirm pacman.spec

package-demo:
	$(PYTHON) -m PyInstaller --clean --noconfirm \
		--onefile --name PacManDemo \
		--add-data "pacman/assets:pacman/assets" \
		practice.py