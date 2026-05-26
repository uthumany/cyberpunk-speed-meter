.PHONY: install test run widget clean build

install:
	pip install -r requirements.txt

test:
	pytest tests/

run:
	python3 app.py

widget:
	python3 widget.py

clean:
	rm -rf build/ dist/ *.egg-info .pytest_cache
	find . -type d -name "__pycache__" -exec rm -rf {} +

build:
	pyinstaller --onefile --noconsole widget.py
	pyinstaller --onefile app.py
