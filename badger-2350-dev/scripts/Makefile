.PHONY: help setup test repl list reset run upload

DEVICE = /dev/cu.usbmodem1101
VENV = venv/bin/activate

help:
	@echo "Badger 2350 Development Commands"
	@echo "================================="
	@echo "  make setup    - Create venv and install dependencies"
	@echo "  make test     - Run connection test"
	@echo "  make repl     - Connect to badge REPL"
	@echo "  make list     - List files on badge"
	@echo "  make reset    - Soft reset badge"
	@echo "  make run      - Run script (usage: make run FILE=app.py)"
	@echo "  make upload   - Upload file to badge (usage: make upload FILE=app.py)"

setup:
	python3 -m venv venv
	. $(VENV) && pip install -r requirements.txt
	@echo "✓ Setup complete. Activate with: source venv/bin/activate"

test:
	. $(VENV) && python test_connection.py

repl:
	. $(VENV) && mpremote connect $(DEVICE)

list:
	. $(VENV) && mpremote connect $(DEVICE) ls

reset:
	. $(VENV) && mpremote connect $(DEVICE) soft-reset

run:
	@if [ -z "$(FILE)" ]; then \
		echo "Usage: make run FILE=yourfile.py"; \
		exit 1; \
	fi
	. $(VENV) && mpremote connect $(DEVICE) run $(FILE)

upload:
	@if [ -z "$(FILE)" ]; then \
		echo "Usage: make upload FILE=yourfile.py"; \
		exit 1; \
	fi
	. $(VENV) && mpremote connect $(DEVICE) cp $(FILE) :
	@echo "✓ Uploaded $(FILE) to badge"
