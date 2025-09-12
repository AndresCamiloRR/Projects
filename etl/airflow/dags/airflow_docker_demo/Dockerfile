# Dockerfile example of how to extend the official Airflow image
# to install additional Python dependencies based on a requirements.txt file
FROM apache/airflow:3.0.6
COPY requirements.txt /requirements.txt
RUN pip install --upgrade pip
RUN pip install --no-cache-dir -r /requirements.txt