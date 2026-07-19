# ============================================================
# 🏗️  STAGE 1 — BUILDER
#     Install dependencies here
#     This stage is only for building, it won't go to production
# ============================================================
FROM python:3.11 AS builder

WORKDIR /app

# Copy and install dependencies
COPY requirements.txt .

# Create a virtual environment and install packages
RUN python -m venv /opt/venv
ENV PATH="/opt/venv/bin:$PATH"
RUN pip install --no-cache-dir -r requirements.txt


# ============================================================
# 🚀  STAGE 2 — RUNNER (Production Image)
#     Only essential things here
#     No pip, no build tools — clean & safe!
# ============================================================
FROM python:3.11-slim AS runner

WORKDIR /app

# Copy only the virtual environment (code not, just installed packages)
COPY --from=builder /opt/venv /opt/venv

# Copy the app code
COPY app.py .

# Use the virtual environment
ENV PATH="/opt/venv/bin:$PATH"

# Expose the port
EXPOSE 5000

# Run the app
CMD ["python", "app.py"]