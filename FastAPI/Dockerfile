FROM python:3.11-slim

ENV HTTP_PROXY=http://rb-proxy-apac.bosch.com:8080
ENV HTTPS_PROXY=http://rb-proxy-apac.bosch.com:8080

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ app/

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
