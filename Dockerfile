# Use Python 3.11 as a base
FROM python:3.11-slim-bookworm

# Install Java (JRE) - needed for Owlready2 reasoners
RUN apt-get update && apt-get install -y \
    default-jre \
    sqlite3 \
    && apt-get clean

# Install Python dependencies
RUN pip install --no-cache-dir owlready2 rdflib

# Set the working directory
WORKDIR /workspace