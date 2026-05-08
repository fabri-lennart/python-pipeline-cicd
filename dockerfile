
# Base Image
FROM python:3.14-slim

# Work Directory
WORKDIR scrapper_app

# Install UV using the official installer
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates \
   && curl -sSL https://astral.sh/uv/install.sh | sh \
   && rm -rf /var/lib/apt/lists/*

# enviroment path
ENV PATH="/root/.local/bin:$PATH"

# Copy files from local computer to the container
COPY pyproject.toml .
COPY uv.lock .

# Install dependencies
RUN uv sync --no-dev
RUN uv run playwright install chromium
RUN uv run playwright install-deps chromium

# Copy the code
COPY src/ .
COPY main.py .

# Run the app
CMD ["uv", "run", "main.py"]
