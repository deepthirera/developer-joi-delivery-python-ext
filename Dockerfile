FROM python:3.12-slim

WORKDIR /app

RUN pip install poetry

COPY pyproject.toml poetry.lock ./

RUN poetry config virtualenvs.create false && poetry install --without dev

COPY src/ ./src/
COPY app.py ./

EXPOSE 8020

ENV PYTHONUNBUFFERED=1

CMD ["python", "app.py"]
