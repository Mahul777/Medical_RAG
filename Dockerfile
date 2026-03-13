# Dockerfile

# Parent image
FROM python:3.9

# Essential environment variables
ENV PYTHONUNBUFFERED 1 \
    PYTHONDONTWRITEBYTECODE 1


# Work directory inside the docker container
WORKDIR /app

# Installing system dependencies
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    software-properties-common \
    git \
    && rm -rf /var/lib/apt/lists/*

# Copying all contents from local to container
COPY . .

# Install Python dependencies
RUN pip install --no-cache-dir -e .

# Expose only flask port
EXPOSE 5000

# Run the Flask app
CMD ["python", "app/application.py"]
