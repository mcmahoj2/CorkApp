FROM python:3.10.6-buster

COPY cork /cork
COPY requirements.txt /requirements.txt

RUN pip install --upgrade pip
RUN pip install -r requirements.txt

CMD uvicorn cork.api.fast:app --host 0.0.0.0 --port 8080
