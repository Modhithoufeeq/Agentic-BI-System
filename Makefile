.PHONY: help install run test clean docker-build docker-up

help:
	@echo "Available commands:"
	@echo "  make install    - Install dependencies"
	@echo "  make run        - Run the API server"
	@echo "  make demo       - Run demo script"
	@echo "  make test       - Run tests"
	@echo "  make lint       - Run linter"
	@echo "  make clean      - Clean cache and build files"
	@echo "  make docker-build - Build Docker image"
	@echo "  make docker-up  - Start with Docker Compose"

install:
	pip install -r requirements.txt

run:
	uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload

demo:
	python scripts/run_demo.py

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	rm -rf .pytest_cache
	rm -rf build dist *.egg-info
	rm -rf logs/

docker-build:
	docker build -f deployment/docker/Dockerfile -t agentic-bi-system .

docker-up:
	docker-compose -f deployment/docker/docker-compose.yml up -d

docker-down:
	docker-compose -f deployment/docker/docker-compose.yml down