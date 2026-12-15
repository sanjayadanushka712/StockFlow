.PHONY: install run test migrate
install:
	python -m venv .venv
	.venv/bin/pip install -r requirements.txt
	.venv/bin/pip install -r requirements-dev.txt
	cp -n env.example .env || true

run:
	.venv/bin/uvicorn app.main:app --reload
test:
	.venv/bin/pytest
migrate:
	.venv/bin/alembic upgrade head
