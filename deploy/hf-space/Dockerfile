FROM python:3.12-slim
WORKDIR /app
COPY app ./app
COPY ml ./ml
EXPOSE 7860
CMD ["python3", "app/server.py", "7860"]
