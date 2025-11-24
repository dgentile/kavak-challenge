ifeq (,$(wildcard .env))
$(error .env file is missing. Please create one based on .env.example)
endif

include .env

CHECK_DIRS := .

agent-build:
	docker compose build

agent-run:
	docker compose up --build -d

agent-stop:
	docker compose stop

agent-delete:
	@if [ -d "knowledge_data_store" ]; then rm -rf knowledge_data_store; fi
	@if [ -d "short_term_memory" ]; then rm -rf short_term_memory; fi
	docker compose down

format-fix:
	uv run ruff format $(CHECK_DIRS) 
	uv run ruff check --select I --fix $(CHECK_DIRS)

lint-fix:
	uv run ruff check --fix $(CHECK_DIRS)

format-check:
	uv run ruff format --check $(CHECK_DIRS) 
	uv run ruff check -e $(CHECK_DIRS)
	uv run ruff check --select I -e $(CHECK_DIRS)

lint-check:
	uv run ruff check $(CHECK_DIRS)