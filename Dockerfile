FROM python:3.13-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# Dependencies first, so this layer is cached while only the code changes
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app ./app

# Do not run the server as root
RUN useradd --system --no-create-home appuser
USER appuser

EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]

# FROM python:3.13-slim AS builder
# WORKDIR /build
# COPY requirements.txt .
# RUN python -m venv /venv && /venv/bin/pip install --no-cache-dir -r requirements.txt && /venv/bin/pip uninstall -y pip

# FROM python:3.13-slim
# RUN useradd --create-home appuser
# WORKDIR /srv
# COPY --from=builder /venv /venv
# COPY app ./app
# USER appuser
# EXPOSE 8000
# CMD ["/venv/bin/uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]