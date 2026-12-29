FROM python:3.12-alpine
# Take the security fixes published after the base image was built.
RUN apk upgrade --no-cache
WORKDIR /app
COPY requirements.txt .
# pip is not needed in the running image.
RUN pip install --no-cache-dir -r requirements.txt && pip uninstall -y pip
COPY main.py .
EXPOSE 8000
USER nobody
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
