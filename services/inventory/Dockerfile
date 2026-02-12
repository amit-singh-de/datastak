FROM python:3.12-slim

WORKDIR /app

COPY ./inventory/requirements.txt .

RUN pip install -r requirements.txt

COPY ./inventory/app/ ./app/

COPY ./schemas/ ./schemas/

COPY ./shared/ ./shared/

CMD ["python", "-m", "app.main"]
