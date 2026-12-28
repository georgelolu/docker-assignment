
# LoveSync - Docker Assignment

![Docker](https://img.shields.io/badge/Docker-Containerized-2496ED?logo=docker&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)
![Flask](https://img.shields.io/badge/Flask-Web_Framework-black?logo=flask)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?logo=postgresql)
![Docker Compose](https://img.shields.io/badge/Docker_Compose-Enabled-2496ED)

## Project Overview

LoveSync is a containerised web-based Love Compatibility Calculator developed using Python Flask and PostgreSQL.

The application allows users to enter two names, calculate a compatibility percentage, and save their calculation history in a persistent PostgreSQL database.

The project demonstrates Docker image creation, containerisation, persistent storage, container networking, and multi-container deployment using Docker Compose.

## Application Features

- Modern and responsive web interface.
- Two-name compatibility calculator.
- Automatic compatibility score generation.
- PostgreSQL database integration.
- Persistent calculation history.
- Docker containerisation.
- Multi-container orchestration with Docker Compose.
- Custom Docker bridge network.
- Persistent Docker named volume.
- Application and database health checks.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| Flask | Web application framework |
| PostgreSQL 16 | Persistent database |
| Docker | Containerisation |
| Docker Compose | Multi-container management |
| Docker Hub | Public image repository |
| GitHub | Source code hosting |

## Project Architecture

The project uses two Docker Compose services:

1. **app:** Python Flask application running on port 5000.
2. **db:** PostgreSQL database running on port 5432 internally.

Both containers communicate through a custom Docker bridge network called `love-calculator-network`.

The PostgreSQL database stores its data in the named volume `love-calculator-postgres-data`.

## Project Structure

```text
docker-assignment/
└── love-calculator/
    ├── app.py
    ├── requirements.txt
    ├── Dockerfile
    ├── compose.yaml
    ├── README.md
    ├── .dockerignore
    ├── .gitignore
    ├── .env
    └── screenshots/
        ├── docker-images.png
        ├── dockerhub-repository.png
        ├── docker-volumes.png
        ├── docker-network.png
        └── docker-compose.png
```

## Docker Hub Repository

**Public Docker Hub repository:**

https://hub.docker.com/r/georgelolu/love-calculator

**Published image:**

```bash
docker pull georgelolu/love-calculator:1.0.0
```

## Prerequisites

Before running the application, install:

- Docker Engine
- Docker Compose
- Git

## Environment Configuration

Create a `.env` file in the project directory:

```env
POSTGRES_DB=lovedb
POSTGRES_USER=loveuser
POSTGRES_PASSWORD=your_secure_password
```

Keep the `.env` file private and do not commit it to GitHub.

## How to Build the Application

Clone the repository:

```bash
git clone https://github.com/georgelolu/docker-assignment.git
```

Navigate into the application directory:

```bash
cd docker-assignment/love-calculator
```

Build the application image:

```bash
docker compose build
```

## How to Start the Application

Start all services:

```bash
docker compose up -d
```

Check running containers:

```bash
docker compose ps
```

View application logs:

```bash
docker compose logs -f
```

Open the application in a browser:

http://localhost:5000

## How to Stop the Application

Run:

```bash
docker compose down
```

This stops and removes the application and database containers while preserving the named database volume.

To remove containers and the database volume permanently:

```bash
docker compose down -v
```

**Warning:** The second command permanently deletes the database volume and its stored records.

## Docker Volume Implementation

The project uses a Docker named volume:

`love-calculator-postgres-data`

It is mounted to:

`/var/lib/postgresql/data`

This allows PostgreSQL to preserve its data independently of the database container lifecycle.

When containers are stopped or removed using `docker compose down`, the named volume remains available.

Verify the volume:

```bash
docker volume ls
docker volume inspect love-calculator-postgres-data
```

## Docker Networking Implementation

A custom bridge network named:

`love-calculator-network`

connects the Flask application container and PostgreSQL container.

The Flask application connects to PostgreSQL through the Docker Compose service hostname:

`db:5432`

This allows internal communication without exposing the database port to the host.

Verify networking:

```bash
docker network ls
docker network inspect love-calculator-network
```

## Docker Compose Services

The Compose configuration defines two services:

### 1. Application Service

- Builds the Flask application image.
- Exposes port 5000.
- Connects to PostgreSQL.
- Uses the custom Docker network.
- Includes an application health check.

### 2. Database Service

- Uses the PostgreSQL 16 Alpine image.
- Stores application records persistently.
- Uses the named Docker volume.
- Includes a PostgreSQL health check.

Docker Compose uses service health checks to ensure that PostgreSQL is ready before starting the application.

## Application Health Check

Verify application and database connectivity:

```bash
curl http://localhost:5000/health
```

Expected response:

```json
{
  "database": "connected",
  "status": "healthy"
}
```

## Docker Image Publishing

Build the image:

```bash
docker compose build app
```

Authenticate:

```bash
docker login
```

Push to Docker Hub:

```bash
docker compose push app
```

Pull the published image:

```bash
docker pull georgelolu/love-calculator:1.0.0
```

## Screenshots and Evidence

The `screenshots/` directory contains evidence of the completed assignment:

1. `docker-images.png` - Docker images available locally.
2. `dockerhub-repository.png` - Public Docker Hub repository.
3. `docker-volumes.png` - Persistent Docker volume.
4. `docker-network.png` - Docker network and connected containers.
5. `docker-compose.png` - Running Docker Compose services and images.

## Learning Outcomes

Through this assignment, I learned how to:

- Develop and containerise a Python web application.
- Create Docker images using a Dockerfile.
- Manage multiple services using Docker Compose.
- Implement persistent storage using Docker named volumes.
- Configure communication between containers using Docker networking.
- Publish and retrieve Docker images through Docker Hub.
- Document and version-control a containerised application.

## Author

**George Omololu Akinbi**

GitHub: https://github.com/Georgelolu

Docker Hub: https://hub.docker.com/u/georgelolu

---

**Project:** Docker Assignment - LoveSync Compatibility Calculator

**Status:** Completed and containerised.

