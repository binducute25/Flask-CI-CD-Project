# Flask CI/CD Pipeline

A simple Python Flask application with an automated CI/CD pipeline using **GitHub Actions, Docker, Amazon ECR, and Amazon EC2**.

## Project Overview

This project demonstrates how a Flask application can be tested, containerized, stored in Amazon ECR, and automatically deployed to an EC2 instance using GitHub Actions.

### CI/CD Flow

```text
Developer
    |
    | git push
    v
GitHub Repository
    |
    v
GitHub Actions
    |
    +-- Install dependencies
    |
    +-- Run pytest
    |
    +-- Build Docker image
    |
    +-- Login to Amazon ECR
    |
    +-- Push Docker image
    |
    +-- SSH to EC2
    |
    +-- Pull Docker image
    |
    +-- Run container
    |
    v
Amazon EC2
    |
    v
Flask Application
```

## Technologies Used

* Python 3.11
* Flask
* Pytest
* Docker
* GitHub Actions
* Amazon ECR
* Amazon EC2
* AWS IAM
* Linux / SSH

## Project Structure

```text
Flask-CI-CD-Project/
│
├── app.py
├── test_app.py
├── requirements.txt
├── Dockerfile
└── .github/
    └── workflows/
        └── ci-cd.yml
```

### Files

**`app.py`**
Contains the Flask application and API endpoints.

**`test_app.py`**
Contains automated tests for the Flask endpoints.

**`requirements.txt`**
Contains the Python dependencies required by the application.

**`Dockerfile`**
Defines how the Flask application is packaged into a Docker image.

**`.github/workflows/ci-cd.yml`**
Defines the GitHub Actions CI/CD pipeline.

## Flask Endpoints

The application provides the following endpoints:

| Endpoint   | Purpose                         |
| ---------- | ------------------------------- |
| `/`        | Application home endpoint       |
| `/health`  | Application health check        |
| `/version` | Application version information |

Example health response:

```json
{
  "environment": "Development",
  "status": "Healthy",
  "timestamp": "..."
}
```

## Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/binducute25/Flask-CI-CD-Project.git
cd Flask-CI-CD-Project
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
pip install pytest
```

### 3. Run the Flask application

```bash
python app.py
```

The application runs on:

```text
http://localhost:5000
```

### 4. Run tests

```bash
pytest
```

The tests verify that the application endpoints return HTTP `200 OK`.

## Docker

### Build the Docker image

```bash
docker build -t flask-ci-cd-project .
```

### Run the container

```bash
docker run -d --name flask-cicd -p 5000:5000 flask-ci-cd-project
```

The application can then be accessed at:

```text
http://localhost:5000
```

## AWS Deployment

The Docker image is stored in **Amazon Elastic Container Registry (ECR)** and deployed to an **Amazon EC2** instance.

The CI/CD workflow performs the following:

1. Checkout source code.
2. Set up Python 3.11.
3. Install dependencies.
4. Run automated tests using Pytest.
5. Build the Docker image.
6. Configure AWS credentials.
7. Authenticate with Amazon ECR.
8. Tag the Docker image.
9. Push the image to ECR.
10. Connect to EC2 using SSH.
11. Pull the Docker image from ECR.
12. Stop and remove the previous container.
13. Start the new Docker container.

## GitHub Actions

The workflow is triggered when code is pushed to the `main` branch.

Workflow file:

```text
.github/workflows/ci-cd.yml
```

Docker images are tagged using the GitHub commit SHA:

```text
${{ github.sha }}
```

This allows each deployed Docker image to be associated with the specific Git commit that produced it.

## Security

AWS credentials and EC2 SSH information are stored as **GitHub Repository Secrets** rather than being hard-coded in the workflow.

Example secrets used:

```text
AWS_ACCESS_KEY_ID
AWS_SECRET_ACCESS_KEY
EC2_HOST
EC2_USER
EC2_SSH_KEY
```

Secret values should never be committed to the repository.

## Deployment Verification

After deployment, the EC2 instance can be checked using:

```bash
docker ps
```

The Flask application can be tested using:

```bash
curl http://localhost:5000/health
```

A successful response confirms that the Flask application is responding inside the deployed Docker container.

## Result

The project demonstrates an end-to-end CI/CD workflow:

```text
GitHub
   ↓
GitHub Actions
   ↓
Pytest
   ↓
Docker Build
   ↓
Amazon ECR
   ↓
Amazon EC2
   ↓
Docker Container
   ↓
Flask Application
```

The application was successfully containerized and deployed to Amazon EC2 through the automated GitHub Actions pipeline.
