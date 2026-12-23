
FROM python:3.11-slim  ## Selects the base image

WORKDIR /app # Sets the working directory inside the container

COPY requirements.txt . # Copies the requirements file into the container

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

EXPOSE 8000 # Exposes the port 8000 to the host

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
