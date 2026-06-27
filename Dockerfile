FROM python:3.13-slim

WORKDIR /app

# Install OS packages required for asyncpg and faster installs
RUN apt-get update \
    && apt-get install -y --no-install-recommends gcc libpq-dev \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml uv.lock ./

RUN pip install --upgrade pip setuptools wheel \
    && pip install .

COPY . /app

EXPOSE 8000

CMD ["uvicorn","app.main:app","--host","0.0.0.0","--port","8000"]
