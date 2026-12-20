# Use an official Python slim image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Expose the port Flask runs on
EXPOSE 5000

# Set environment variable for Flask
ENV FLASK_APP=app.py

# Ensure database exists, run migrations on startup, and bind Gunicorn to $PORT
CMD ["sh", "-c", "python ensure_db.py && flask db upgrade && exec gunicorn -w 2 -b 0.0.0.0:${PORT:-5000} 'app:create_app()'"]
