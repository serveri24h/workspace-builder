FROM python:3.12-bullseye

WORKDIR /service
COPY . /service

RUN pip install -r requirements.txt

ENTRYPOINT [ "python", "api/manage.py", "runserver"  ]