FROM python:3.12-slim

WORKDIR /app

COPY ./payment/requirements.txt .

RUN pip install -r requirements.txt

COPY ./payment/app/ ./app/

COPY ./schemas/ ./schemas/

COPY ./shared/ ./shared/

CMD ["python", "-m", "app.main"]
