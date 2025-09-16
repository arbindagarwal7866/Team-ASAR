FROM python:3.11-slim
WORKDIR /cv
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY app/ /cv/app
WORKDIR /cv/app

CMD ["python", "worker.py"]