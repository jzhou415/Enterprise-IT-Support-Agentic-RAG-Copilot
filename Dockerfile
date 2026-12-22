FROM python:3.11-slim

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1
ENV PORT=8080

COPY requirements.txt .

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir -r requirements.txt

COPY . .

# Hugging Face Spaces run the container as user 1000. The app writes to
# uploads/ and data/audit.db (see app/core/config.py), so own /app as
# that user or those writes fail with permission errors.
RUN useradd -m -u 1000 user \
    && mkdir -p /app/data /app/uploads \
    && chown -R user:user /app
ENV HOME=/home/user
USER user

EXPOSE 8080

CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8080}"]