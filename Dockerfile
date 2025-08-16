# Base Image
FROM python:3.9

# Set the working directory
WORKDIR /app

# Copy the requirements file into the container
COPY .  /app/

# Install the required packages
RUN pip install -r requirements.txt

# Expose the port the app runs on
EXPOSE 5000

# Command to run the application
CMD ["python", "./app.py"]