# Multi-stage build for GEB-EnterpriseDevColony
FROM python:3.11-slim AS builder

WORKDIR /app

# Install build dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY infra/requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir --user -r requirements.txt

# Production stage
FROM python:3.11-slim

# Create non-root user
RUN useradd -m -u 1001 colony && \
    mkdir -p /app && \
    chown -R colony:colony /app

WORKDIR /app

# Copy Python dependencies from builder
COPY --from=builder --chown=colony:colony /root/.local /home/colony/.local

# Copy application code
COPY --chown=colony:colony . .

# Switch to non-root user
USER colony

# Add local bin to PATH
ENV PATH=/home/colony/.local/bin:$PATH

# Expose API port
EXPOSE 8000

# Health check
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \
    CMD python -c "import requests; requests.get('http://localhost:8000/health')" || exit 1

# Run application
CMD ["uvicorn", "enterprise_colony.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
