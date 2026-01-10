FROM python:3.12-slim

WORKDIR /college

COPY . .

CMD ["python", "college.py"]