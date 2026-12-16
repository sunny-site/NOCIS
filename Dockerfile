FROM python:3.14-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PYTHONDONTWRITEBYTECODE=1

RUN apt-get update && apt-get install -y \
    libpq5 \
    libgomp1 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY 04_source/ ./04_source/
COPY .streamlit/ ./.streamlit/

EXPOSE 8501

CMD ["python", "-m", "streamlit", "run", "04_source/app.py", "--server.address=0.0.0.0", "--server.port=8501"]