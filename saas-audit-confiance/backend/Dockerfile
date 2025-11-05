FROM python:3.11-slim
WORKDIR /app
COPY app/ /app
RUN apt-get update && apt-get install -y build-essential
RUN pip install --upgrade pip && pip install -r requirements.txt
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
