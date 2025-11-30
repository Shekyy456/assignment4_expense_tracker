# Use official lightweight Python image
FROM python:3.12-slim

# Set working directory
WORKDIR /app

# Copy the app
COPY app.py /app

# Create non-root user
RUN useradd -m appuser && chown -R appuser /app
USER appuser

# Run the app
CMD ["python", "app.py"]
