FROM mcr.microsoft.com/playwright/python:v1.48.0-jammy

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Run scraper every 4 hours inside container loop
CMD ["sh", "-c", "while true; do python main.py; sleep 14400; done"]
