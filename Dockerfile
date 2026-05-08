# Dockerfile - Instructions to build a Docker image for the Flask app

# Use a lightweight Python base image
FROM python:3.11-slim

# Set the working directory inside the container
WORKDIR /app

# Copy requirements first (so Docker can cache this layer)
COPY requirements.txt .

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the app code into the container
COPY . .

# Tell Docker which port the app uses
EXPOSE 5000

# Command to run when the container starts
CMD ["python", "app.py"]
