FROM python:3.12.6-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    POETRY_VERSION=1.8.3 \
    POETRY_NO_INTERACTION=1 \
    POETRY_VIRTUALENVS_CREATE=false


RUN apt-get update && apt-get install -y --no-install-recommends \
    curl ca-certificates && \
    rm -rf /var/lib/apt/lists/*


RUN pip install --no-cache-dir "poetry==${POETRY_VERSION}"


COPY pyproject.toml poetry.lock* ./
RUN poetry install --only main --no-root

ENV PROJECT_PATH=project

CMD sh -lc 'gunicorn ${PROJECT_PATH}.main:app -k uvicorn.workers.UvicornWorker -c ${PROJECT_PATH}/gunicorn.conf.py'