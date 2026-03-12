# ── Stage 1: Install Python dependencies ─────────────────────────────────────
FROM python:3.12-slim AS base

WORKDIR /app

# System deps for Playwright browsers
RUN apt-get update && apt-get install -y \
    wget curl gnupg ca-certificates \
    libnss3 libatk1.0-0 libatk-bridge2.0-0 libcups2 libdrm2 \
    libxkbcommon0 libxcomposite1 libxdamage1 libxfixes3 libxrandr2 \
    libgbm1 libasound2 libpangocairo-1.0-0 libgtk-3-0 \
    --no-install-recommends && \
    rm -rf /var/lib/apt/lists/*

# Copy and install Python packages
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Install Playwright browser binaries
RUN playwright install chromium
RUN playwright install-deps chromium

# ── Stage 2: Copy project files ───────────────────────────────────────────────
COPY . .

# Ensure reports directory exists
RUN mkdir -p reports

# ── Default command: run the full test suite ──────────────────────────────────
CMD ["pytest", "--tb=short", "-v"]
