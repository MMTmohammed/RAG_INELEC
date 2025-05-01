FROM python:3.13-alpine

RUN apk --no-cache add curl 

WORKDIR /app 

COPY environment.txt .

RUN pip install --no-cache-dir -r environment.txt