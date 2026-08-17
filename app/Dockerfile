FROM python:3.11-slim
WORKDIR /app
COPY server.py config_validator.py ./
RUN pip install pyyaml prometheus_client
EXPOSE 8080 8000
CMD ["python3", "server.py"]
