# ELT Pipeline Docker Image
# Multi-stage build for smaller production image

FROM python:3.11-slim AS builder

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements and install Python dependencies to system location
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Production stage
FROM python:3.11-slim

WORKDIR /app

# Install runtime dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy Python packages from builder (installed to system site-packages)
COPY --from=builder /usr/local/lib/python3.11/site-packages /usr/local/lib/python3.11/site-packages
COPY --from=builder /usr/local/bin /usr/local/bin

# Copy application code
COPY . .

# Create non-root user for security
RUN groupadd -r eltuser && useradd -r -g eltuser eltuser && \
    chown -R eltuser:eltuser /app

# Create necessary directories
RUN mkdir -p /app/data /app/data/output /app/logs && \
    chown -R eltuser:eltuser /app/data /app/logs

USER eltuser

# Set default environment variables
ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONPATH=/usr/local/lib/python3.11/site-packages

# Set working directories
ENV DATA_DIR=/app/data
ENV CSV_LOCATION_EXPORT_PATH=/app/data/output
ENV LOG_DIR=/app/logs

# Volume mount points
VOLUME ["/app/data", "/app/logs"]

# Health check - check if last run was successful
HEALTHCHECK --interval=1h --timeout=30s --start-period=5s --retries=3 \
    CMD test -f /app/logs/last_run_success || exit 1

# Default entrypoint
ENTRYPOINT ["/app/entrypoint.sh"]

# Default command (can be overridden)
CMD ["run"]
