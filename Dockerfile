FROM python:3.13-alpine
WORKDIR /code 

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY /app .

CMD ['uvijcorn', 'app.main:app','--host', '0.0.0.0' '--port', '80']