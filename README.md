# Banking System API

A full-stack banking API built with **FastAPI**, **SQLModel**, **PostgreSQL**, **Celery**, **RabbitMQ**, **Redis**, **MLflow**, and **Scikit-learn**.

The project combines core banking operations with asynchronous background processing, JWT/OTP authentication, virtual card management, transaction risk analysis, fraud detection, and an MLOps workflow for training, evaluating, deploying, and monitoring fraud models.

---

## Project Overview

This banking API is designed around domain-oriented modules and asynchronous Python services.

It includes:

- Core account and transaction functionality
- JWT authentication with OTP login verification
- User profiles, KYC-related data, and next-of-kin records
- Virtual card creation, activation, blocking, deletion, and top-ups
- Currency conversion and transaction processing
- Rule-based transaction risk analysis
- Scikit-learn fraud model training and inference
- MLflow experiment tracking and model registry integration
- Celery background tasks for email, statements, uploads, ML training, evaluation, and deployment
- Docker Compose deployment with Traefik, PostgreSQL, Redis, RabbitMQ, MLflow, Mailpit, Flower, and Celery workers
- Alembic database migrations
- Loguru structured logging
- API rate limiting
- Health checks for database, Redis, and Celery

---

## Key Features

### Authentication and Security

- User registration and account activation
- JWT access and refresh tokens
- HTTP-only cookies
- OTP-based login verification
- Password reset workflow
- Account lockout after repeated failed login attempts
- Signed activation and reset tokens
- Role-based access control
- API rate limiting middleware
- Password hashing using Argon2
- Secure environment-based configuration

### Banking Operations

- Create and activate bank accounts
- Deposit funds
- Withdraw funds
- Transfer funds between accounts
- Currency conversion support
- Transaction history with filtering and pagination
- Idempotency keys for transaction safety
- PDF statement generation
- Downloadable statement records
- Transaction status and review handling

### Virtual Cards

- Create virtual cards
- Activate cards
- Block cards
- Delete cards
- Top up card balances
- Card-specific schemas and status handling

### User Management

- User profile creation and updates
- Profile retrieval
- Profile image upload through asynchronous Celery tasks
- Cloudinary integration
- Next-of-kin creation, update, listing, and deletion
- KYC-related profile fields and status handling

### Fraud Detection and AI/ML

- Rule-based transaction analyzer
- Transaction history feature extraction
- Amount, time, frequency, pattern, and velocity risk factors
- High-risk transaction triggers
- Risk score history
- Manual fraud review endpoints
- Scikit-learn Gradient Boosting fraud models
- Training dataset preparation
- Model evaluation with AUC, precision, recall, and F1 score
- MLflow experiment tracking
- MLflow model registry integration
- Model deployment and archival workflow
- Automatic model training and deployment scheduling
- Fallback heuristic prediction when no deployed ML model is available
- Prediction records and model metadata storage

### Background Processing

- Email notifications
- Login OTP emails
- Activation emails
- Transfer, deposit, and withdrawal alerts
- Card activity emails
- PDF statement generation
- Profile image uploads
- ML training and evaluation
- Automatic model deployment
- Celery Beat scheduled tasks
- Flower task monitoring

### Infrastructure and Operations

- Docker Compose local deployment
- Traefik reverse proxy and routing
- PostgreSQL database
- Redis result backend and cache
- RabbitMQ message broker
- Celery worker and beat services
- Flower monitoring dashboard
- MLflow tracking server
- Mailpit SMTP testing
- Health-check endpoint
- Loguru logging
- Alembic migrations
- Docker volumes for persistent data
- External Docker network for service communication

---

## Technology Stack

| Area             | Technologies                                   |
| ---------------- | ---------------------------------------------- |
| API              | FastAPI, Pydantic V2                           |
| Database         | PostgreSQL, SQLModel, SQLAlchemy, Alembic      |
| Authentication   | JWT, PyJWT, Argon2, OTP                        |
| Async Processing | Celery, RabbitMQ, Redis                        |
| Machine Learning | Scikit-learn, NumPy, Pandas, Gradient Boosting |
| MLOps            | MLflow                                         |
| File and Media   | Cloudinary, Pillow                             |
| Documents        | ReportLab                                      |
| Email            | FastAPI-Mail, Aiosmtplib, Mailpit              |
| Logging          | Loguru                                         |
| Deployment       | Docker, Docker Compose, Traefik                |
| Monitoring       | Flower, health checks                          |
| Validation       | Pydantic, Email Validator, PhoneNumbers        |

---

## Architecture

```text
Client
  |
  | HTTP / JSON
  v
Traefik Reverse Proxy
  |
  v
FastAPI Application
  |
  |-- Authentication and authorization
  |-- Profile and next-of-kin modules
  |-- Bank account operations
  |-- Virtual card operations
  |-- Transaction processing
  |-- Fraud review and risk history
  |-- ML management endpoints
  |
  |-- PostgreSQL
  |-- Redis
  |-- RabbitMQ
  |
  +-- Celery Worker
        |-- Email tasks
        |-- Statement generation
        |-- Image uploads
        |-- ML training
        |-- ML evaluation
        |-- Automatic deployment

MLflow
  |-- Experiment tracking
  |-- Model artifacts
  |-- Model registry
  |-- Training and prediction metadata
```

The application uses domain-oriented Python modules for authentication, profiles, next-of-kin records, bank accounts, virtual cards, transactions, and ML services.

---

## Project Structure

```text
banking-system/
├── local.yml
├── Makefile
├── pyproject.toml
├── uv.lock
├── alembic.ini
├── migrations/
└── src/
    ├── README.md
    ├── .envs/
    │   └── .env.example
    └── backend/
        ├── requirements.txt
        ├── docker/
        │   └── local/
        │       ├── fastapi/
        │       ├── postgres/
        │       └── traefik/
        └── app/
            ├── main.py
            ├── api/
            │   └── routes/
            │       ├── auth/
            │       ├── profile/
            │       ├── next_of_kin/
            │       ├── bank_account/
            │       ├── card/
            │       ├── transaction/
            │       └── ml/
            ├── auth/
            ├── user_profile/
            ├── next_of_kin/
            ├── bank_account/
            ├── virtual_card/
            ├── transaction/
            └── core/
                ├── ai/
                ├── ml/
                ├── tasks/
                ├── emails/
                ├── rate_limit/
                └── services/
                └── utils/
```

---

## Requirements

- Python 3.12+
- Docker Desktop or Docker Engine
- Docker Compose v2
- `uv` or `pip` for local dependency management
- PostgreSQL-compatible environment if running outside Docker
- Git

The Docker deployment is the recommended way to run the complete system because it starts the API, database, Redis, RabbitMQ, MLflow, Celery worker, Celery Beat, Flower, Mailpit, and Traefik together.

---

## Local Setup with Docker

### 1. Clone the repository

```bash
git clone https://github.com/REDAELKARI/Banking-System-API
cd banking-system
```

### 2. Create the environment file

```bash
cp src/.envs/.env.example src/.envs/.env.local
```

On Windows PowerShell:

```powershell
Copy-Item src/.envs/.env.example src/.envs/.env.local
```

Fill in the values in `.env.local`.

At minimum, configure:

- Project name and description
- API prefix
- PostgreSQL credentials
- Database URL
- JWT secret key
- Signing key
- SMTP settings
- Cloudinary credentials
- Bank code and branch code
- Currency codes
- RabbitMQ settings
- Redis settings
- MLflow tracking URI
- MLflow backend store URI
- MLflow artifact destination

### 3. Create the external Docker network

```bash
docker network create banky_local_nw
```

### 4. Build and start the services

```bash
docker compose -f local.yml up -d --build --remove-orphans
```

Or, if `make` is available:

```bash
make build
```

### 5. Run database migrations

```bash
docker compose -f local.yml exec api alembic upgrade head
```

Or:

```bash
make migrate
```

### 6. Open the application

Depending on the configured API prefix:

- API: `http://api.localhost`
- Swagger UI: `http://api.localhost/api/v1/docs`
- ReDoc: `http://api.localhost/api/v1/redoc`
- Health check: `http://api.localhost/health`
- MLflow: `http://mlflow.localhost`
- Flower: `http://flower.localhost`
- RabbitMQ management: `http://rabbitmq.localhost`
- Mailpit: `http://localhost:8025`
- Traefik dashboard: `http://localhost:8080`

The exact API prefix depends on `API_V1_STR`.

---

## Useful Docker Commands

```bash
# Start existing containers
docker compose -f local.yml up -d

# Stop containers
docker compose -f local.yml down

# Stop containers and remove volumes
docker compose -f local.yml down -v

# View running containers
docker compose -f local.yml ps

# View API logs
docker compose -f local.yml logs -f api

# View Celery worker logs
docker compose -f local.yml logs -f celeryworker

# Run migrations
docker compose -f local.yml exec api alembic upgrade head

# Create a migration
docker compose -f local.yml exec api alembic revision --autogenerate -m "migration name"

# Open PostgreSQL shell
docker compose -f local.yml exec postgres psql -U <postgres-user> -d <postgres-db>
```

---

## API Overview

The API is organized by domain.

| Domain         | Example Operations                                                                         |
| -------------- | ------------------------------------------------------------------------------------------ |
| Authentication | Register, activate account, request OTP, verify OTP, refresh token, logout, reset password |
| Profiles       | Create profile, update profile, retrieve profile, upload image, list profiles              |
| Next of Kin    | Create, list, update, and delete next-of-kin records                                       |
| Bank Accounts  | Create account, activate account, deposit, withdraw, transfer                              |
| Statements     | Generate statement, retrieve statement                                                     |
| Transactions   | Transaction history, risk history, fraud review                                            |
| Virtual Cards  | Create, activate, block, top up, and delete cards                                          |
| ML             | Train, evaluate, list, deploy, and auto-deploy models                                      |

Most protected endpoints require a valid JWT access token or authenticated cookie.

ML management endpoints are restricted to super-admin users.

---

## Fraud Detection Workflow

1. A transaction is created through a banking operation.
2. The transaction analyzer retrieves recent transaction history.
3. Features are calculated from:
   - Amount
   - Time of day
   - Day of week
   - Transaction frequency
   - Repeated or round amounts
   - Transaction velocity
   - Historical amount behavior
4. A rule-based risk score is calculated.
5. The transaction receives a risk assessment and review status.
6. A deployed Scikit-learn model may be used for fraud probability prediction.
7. If no deployed model is available or inference fails, the system can fall back to a heuristic prediction.
8. Predictions are stored with model metadata where applicable.
9. Administrators can review risk history and fraud review records.

---

## MLOps Workflow

The ML module supports:

- Training dataset generation from transaction data
- Gradient Boosting classifier training
- Train/test splitting
- AUC, precision, recall, F1, and confusion-matrix evaluation
- Feature importance logging
- MLflow experiment tracking
- MLflow artifact storage
- Model registry registration
- Model status management:
  - Ready
  - Deployed
  - Archived
- Manual model deployment
- Automatic best-model deployment
- Scheduled training and evaluation through Celery Beat
- Model prediction metadata and inference records
- Fallback heuristic inference

Scheduled tasks include:

- Daily fraud model training
- Weekly extended-history training
- Daily model evaluation
- Weekly automatic deployment

---

## Environment Configuration

The project uses Pydantic Settings and Docker environment files.

### Application

- `PROJECT_NAME`
- `PROJECT_DESCRIPITON`
- `API_V1_STR`
- `SITE_NAME`
- `SUPPORT_EMAIL`
- `API_BASE_URL`
- `ENVIRONMENT`

### Database

- `POSTGRES_USER`
- `POSTGRES_PASSWORD`
- `POSTGRES_DB`
- `POSTGRES_HOST`
- `POSTGRES_PORT`
- `DATABASE_URL`

### Authentication

- `JWT_SECRET_KEY`
- `JWT_ALGORITHM`
- `JWT_ACCESS_TOKEN_EXPIRATION_MINUTES`
- `JWT_REFRESH_TOKEN_EXPIRATION_DAYS`
- `SIGNING_KEY`
- `COOKIE_SECURE`
- `COOKIE_SAMESITE`

### Email

- `MAIL_FROM`
- `MAIL_FROM_NAME`
- `SMTP_HOST`
- `SMTP_PORT`
- `MAILPIT_UI_PORT`

### Redis and RabbitMQ

- `REDIS_HOST`
- `REDIS_PORT`
- `REDIS_DB`
- `RABBITMQ_HOST`
- `RABBITMQ_PORT`
- `RABBITMQ_USER`
- `RABBITMQ_PASSWORD`

### Cloudinary

- `CLOUDINARY_CLOUD_NAME`
- `CLOUDINARY_API_KEY`
- `CLOUDINARY_API_SECRET_KEY`

### MLflow

- `MLFLOW_TRACKING_URI`
- `MLFLOW_BACKEND_STORE_URI`
- `MLFLOW_ARTIFACTS_DESTINATION`
- `ML_FLOW` prefixed settings where applicable

### Banking

- `BANK_CODE`
- `BANK_BRANCH_CODE`
- `CURRENCY_CODE_USD`
- `CURRENCY_CODE_EUR`
- `CURRENCY_CODE_MAD`

---

## Database Migrations

Alembic is used for schema migrations.

```bash
# Create migration
docker compose -f local.yml exec api alembic revision --autogenerate -m "describe change"

# Apply migrations
docker compose -f local.yml exec api alembic upgrade head

# View migration history
docker compose -f local.yml exec api alembic history

# View current migration
docker compose -f local.yml exec api alembic current
```

---

## Learning Outcomes

This project demonstrates practical experience with:

- Domain-oriented FastAPI architecture
- SQLModel and asynchronous SQLAlchemy
- PostgreSQL schema migrations with Alembic
- JWT authentication and OTP verification
- Password hashing and account lockout
- Transaction processing and idempotency
- Currency conversion
- Virtual card lifecycle management
- Background processing with Celery
- RabbitMQ and Redis infrastructure
- Email and PDF generation tasks
- Cloudinary image uploads
- Rule-based fraud analysis
- Scikit-learn model training
- MLflow experiment tracking
- Model registry and deployment workflows
- Docker Compose orchestration
- Traefik reverse proxy routing
- Flower monitoring
- Loguru logging
- API rate limiting
- Health checks and service startup validation

---

## Acknowledgements

- FastAPI
- SQLModel
- Pydantic
- PostgreSQL
- Celery
- RabbitMQ
- Redis
- Scikit-learn
- MLflow
- Docker
- Traefik
- Flower
- Mailpit
- Cloudinary
- ReportLab
- Loguru
