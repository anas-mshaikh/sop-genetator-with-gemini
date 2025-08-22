# AI Statement of Purpose (SOP) Generator

This project is a web-based prototype that uses Google's Gemini AI to generate a Statement of Purpose for students. The application is containerized with Docker for easy setup and execution.

## Prerequisites

- [Docker](https://www.docker.com/get-started) must be installed and running on your system.

## How to Run the Application

**Step 1: Build the Docker Image**

Open your terminal, navigate to the project directory, and run the following command to build the Docker image. This will download the Python base image and install all necessary dependencies.

```bash
docker build -t sop-generator .
```

**Step 2: Run the Docker Container**

Now, run the image you just built. You must pass your Google API key as an environment variable using the `-e` flag.

Replace `` with your actual key.

docker run -p 8501:8501 -e GOOGLE_API_KEY="" --name sop-app sop-generator

**Step 3: Access the Application**

Open your web browser and navigate to:

[http://localhost:8501](http://localhost:8501)

You should see the SOP Generator application running.

## How to Stop the Container

1. Restart it (if you just wanted to stop and start it again):
   docker start sop-app

2. Remove it (if you want to run a fresh container with the same name):
   docker stop sop-app
   docker rm sop-app

Then you can safely run your original command again:
docker run -d -p 8501:8501 -e GOOGLE_API_KEY="" --name sop-app sop-generator
