FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

RUN apt-get update && apt-get install -y gcc libpq-dev
RUN apt-get update && apt-get install -y \
    curl \
    netcat-openbsd \
    gcc \
    && rm -rf /var/lib/apt/lists/*
COPY requirements.txt .

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

COPY . .
COPY ./app /app

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "core.wsgi:application"]
