FROM python:3.12-slim

WORKDIR /app

COPY ./order/requirements.txt .

RUN pip install -r requirements.txt

COPY ./order/app/ ./app/

COPY ./schemas/ ./schemas/

COPY ./shared/ ./shared/

CMD ["python", "-m", "app.main"]
