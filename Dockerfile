# Use the strict Python 3.13 environment to ensure library stability
FROM python:3.13-slim

# Set the working directory
WORKDIR /app

# Copy the requirements file first to leverage Docker cache
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your application code
COPY . .

# Cloud Run defaults to port 8080
EXPOSE 8080

# Run the Streamlit app on the port Cloud Run expects
CMD ["streamlit", "run", "app.py", "--server.port=8080", "--server.address=0.0.0.0"]