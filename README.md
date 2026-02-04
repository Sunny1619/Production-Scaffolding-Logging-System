# Django Backend Project - Scaffolding & Logging System

A production-ready Django backend with rotating logging, health monitoring, and code quality tools.

## Quick Start

## Run Without Docker (venv + requirements.txt)

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment

Copy the `.env.example` file to `.env` and update the values:

```bash
cp .env.example .env
```

Or use the existing `.env` file which contains default development settings.

### Run the Server

```bash
python manage.py runserver
```

### Test Health Endpoint

```bash
curl http://127.0.0.1:8000/health
```

Expected response: `{"status": "ok"}`

## Docker Setup

### Build Image

```bash
docker build -t django-backend .
```
### Run container

```bash
docker run -p 8000:8000 --env-file .env django-backend
```
### Stop container

```bash
docker stop django-backend
```

## Project Structure

```
Assignment/
├── backend/
│   ├── __init__.py
│   ├── settings.py      # Django settings with logging config
│   ├── urls.py          # URL routing
│   ├── wsgi.py
│   └── middleware.py    # Custom request logging middleware
├── health/
│   ├── __init__.py
│   ├── views.py         # Health check endpoint
│   └── urls.py          # Health URL routing
├── logs/
│   └── app.log          # Application logs (rotated at 5MB)
├── .env                 # Environment variables
├── manage.py
├── pyproject.toml       # Code quality tools config
└── requirements.txt     # Python dependencies
```

## Features

### Health Check Endpoint
- **URL**: `/health`
- **Response**: `{"status": "ok"}`
- **Status Code**: 200 OK

### Logging System
- **Console + File logging**
- **Rotating file handler**: Archives at 5MB, keeps 5 backups
- **Log format**: `[TIMESTAMP] [METHOD] [PATH] [STATUS_CODE] [EXECUTION_TIME_MS] [USER_AGENT]`
- **Example**: `[2026-02-03 10:15:00] [GET] [/health] [200] [15ms] [Mozilla/5.0...]`

### Environment Configuration
All settings loaded from `.env`:
- `SECRET_KEY` - Django secret key
- `DEBUG` - Debug mode (True/False)
- `ALLOWED_HOSTS` - Comma-separated allowed hosts
- `LOG_PATH` - Path for log files

## Code Quality Tools

### Format Code
```bash
# Format with black
.\venv\Scripts\black.exe .

# Sort imports with isort
.\venv\Scripts\isort.exe .
```

### Check Code Quality
```bash
# Check formatting
.\venv\Scripts\black.exe --check .

# Check imports
.\venv\Scripts\isort.exe --check-only .

# Run linter
.\venv\Scripts\pylint.exe backend health
```

## Dependencies
- Django 5.2.11
- python-dotenv
- black
- isort
- pylint
