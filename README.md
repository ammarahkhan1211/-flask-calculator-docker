# Smart Calculator – Flask & Docker

## Project Overview
A web-based calculator application developed using Python and Flask, and containerized using Docker.

## Features
- Addition
- Subtraction
- Multiplication
- Division
- Division-by-zero error handling
- Input validation
- Reset functionality

## Technologies Used
- Python
- Flask
- Docker
- HTML
- CSS

## Project Structure
```text
flask-calculator-docker/
├── app.py
├── Dockerfile
├── requirements.txt
└── .dockerignore
```

## How to Run

Build the Docker image:

```bash
docker build -t smart-calculator .
```

Run the container:

```bash
docker run -p 5001:5001 smart-calculator
```

Open your browser and visit:

http://localhost:5001

## Learning Outcomes
- Building a web application using Flask
- Handling form submissions
- Implementing basic error handling
- Creating Docker images
- Running containerized applications
