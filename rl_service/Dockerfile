FROM python:3.11-slim
WORKDIR /rl
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /rl/app
WORKDIR /rl/app
CMD ["python", "server.py"]