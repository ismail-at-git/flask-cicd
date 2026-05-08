# CI/CD Pipeline for a Containerized Flask Web App (with Health Check)

This project demonstrates a simple **CI pipeline** for a **Flask** application using **GitHub Actions**, with **automated tests (pytest)**, **Docker image build**, **container run**, and a **health endpoint check**.

It was created as an internship DevOps/IT-Ops style project focusing on repeatable builds and verification after every push/PR.

## What this project does

- **Flask web app** exposes two routes:
  - `GET /` → returns a simple text message confirming the pipeline/app is working
  - `GET /health` → returns JSON health status `{"status":"ok"}`
- **Automated tests** (pytest) validate both routes and the health JSON.
- **GitHub Actions workflow** runs on every push / pull request to `main`:
  - installs dependencies
  - runs tests
  - builds a Docker image
  - runs a container
  - calls `/health` to verify the container is healthy
  - stops/removes the container

## Project structure

- `app.py`: Flask application
- `test_app.py`: pytest tests for the Flask routes
- `requirements.txt`: Python dependencies
- `Dockerfile`: container build instructions
- `.github/workflows/ci.yml`: GitHub Actions CI workflow
- `.gitignore`: git ignore rules (venv, caches, IDE files, etc.)
- `Setup_Guide.docx`, `Phase1_Blueprint (2).docx`, `Phase2_Implementation.docx`, `Phase3_FinalReport.docx`: project documentation (design, implementation plan, final report)

## Prerequisites

- **Python 3.x** (recommended: 3.11+)
- **pip**
- **Git**
- **Docker Desktop** (for local container build/run)
- A **GitHub account** (to host the repo and run Actions)

## Setup and run (local, without Docker)

### 1) Create and activate a virtual environment (recommended)

Windows (PowerShell):

```powershell
python -m venv venv
venv\Scripts\activate
```

macOS/Linux:

```bash
python3 -m venv venv
source venv/bin/activate
```

### 2) Install dependencies

```bash
pip install -r requirements.txt
```

### 3) Run the app

```bash
python app.py
```

Open:

- `http://localhost:5000/`
- `http://localhost:5000/health`

Expected:

- `/` returns: `Hello from Flask! CI/CD pipeline is working.`
- `/health` returns: `{"status":"ok"}`

### 4) Run tests

```bash
python -m pytest -v
```

Expected: **3 tests passing**.

## Docker (build and run locally)

Make sure **Docker Desktop is running** (the Docker daemon must be started), then:

### Build

```bash
docker build -t flask-app .
```

### Run

Foreground:

```bash
docker run -p 5000:5000 flask-app
```

Background:

```bash
docker run -d -p 5000:5000 --name flask-container flask-app
```

### Test health

```bash
curl http://localhost:5000/health
```

Expected: `{"status":"ok"}`

### Stop/remove (if running in background)

```bash
docker stop flask-container
docker rm flask-container
```

## CI pipeline (GitHub Actions)

Workflow file: `.github/workflows/ci.yml`

Triggers:

- push to `main`
- pull requests targeting `main`

Steps:

1. checkout code
2. set up Python 3.11
3. install dependencies (`pip install -r requirements.txt`)
4. run tests (`pytest test_app.py -v`)
5. build Docker image (`docker build -t flask-app .`)
6. run container on port 5000
7. wait briefly
8. health check (`curl -f http://localhost:5000/health`)
9. stop and remove container

## Create a GitHub repo and push this project

```bash
git init
git add .
git commit -m "Initial commit - Flask CI/CD project"
git branch -M main
git remote add origin https://github.com/<YOUR_USERNAME>/<REPO_NAME>.git
git push -u origin main
```

After pushing, check the **Actions** tab on GitHub to see the workflow run.

## Troubleshooting

- **Docker build fails with “failed to connect to the docker API … dockerDesktopLinuxEngine” (Windows)**:
  - Docker is installed, but the **daemon isn’t running**.
  - Fix: start **Docker Desktop**, wait until it shows “Running”, then retry `docker build ...`.

## License

If you want, add a `LICENSE` file (MIT/Apache-2.0/etc.) depending on how you plan to share this.

