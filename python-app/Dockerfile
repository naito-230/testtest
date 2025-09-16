# Python + Poetry + cron base
FROM python:3.12-slim

# Avoid interactive tzdata prompts and set timezone
ENV DEBIAN_FRONTEND=noninteractive TZ=Asia/Tokyo
RUN apt-get update \
    && apt-get install -y --no-install-recommends curl ca-certificates cron tzdata \
    && rm -rf /var/lib/apt/lists/*

# Install Poetry (no venvs to keep it simple in Docker)
RUN curl -sSL https://install.python-poetry.org | python3 - --yes \
    && /root/.local/bin/poetry config virtualenvs.create false

ENV PATH="/root/.local/bin:${PATH}"

# Workdir
WORKDIR /app

# Copy only dependency files first (better layer caching)
COPY pyproject.toml .

# Install deps
RUN poetry install --no-root --no-interaction --no-ansi

# Copy application code
COPY app ./app
COPY crontab /etc/cron.d/app-cron
COPY entrypoint.sh /entrypoint.sh

# Setup cron
RUN chmod 0644 /etc/cron.d/app-cron \
    && crontab /etc/cron.d/app-cron \
    && touch /var/log/cron.log \
    && chmod +x /entrypoint.sh

# Default: run cron in foreground so container stays alive
CMD ["/entrypoint.sh"]
