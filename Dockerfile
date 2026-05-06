FROM python:3.9-slim

WORKDIR /app

COPY requiremewnts.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ['python', 'main.py']