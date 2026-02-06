# 🐳 Docker Deployment – Complete Guide (README)

This README explains **Docker deployment from scratch**, including **all Docker commands**, **container lifecycle**, and a **line‑by‑line explanation of the Dockerfile**.

This guide is suitable for:
- Beginners learning Docker
- FastAPI / Python backend developers
- DevOps & Cloud interview preparation

---

## 📌 What is Docker?

Docker is a **containerization platform** that packages an application with:
- OS libraries
- Runtime (Python, Java, etc.)
- Dependencies
- Application code

This ensures:
- Works the same everywhere
- Easy deployment
- Lightweight compared to virtual machines

---

## 📁 Typical Project Structure

```
fastapi-app/
├── app/
│   └── main.py
├── requirements.txt
├── Dockerfile
└── README.md
```

---

## 🐳 Dockerfile – Full Explanation (Line by Line)

### Dockerfile

```dockerfile
# Use lightweight Python image
FROM python:3.10-slim

# Set working directory
WORKDIR /app

# Copy dependency file
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY . .

# Expose FastAPI port
EXPOSE 8000

# Run FastAPI app
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

---

### 🔹 `FROM python:3.10-slim`

**What it is**  
Defines the base image (OS + Python runtime).

**Why required**  
Containers need an operating system and language runtime.

**How it works**  
Docker pulls this image from Docker Hub and uses it as the first layer.

---

### 🔹 `WORKDIR /app`

**What it is**  
Sets the working directory inside the container.

**Why required**  
Keeps application files organized and avoids absolute paths.

**How it works**  
Automatically creates `/app` and runs all future commands there.

---

### 🔹 `COPY requirements.txt .`

**What it is**  
Copies dependency file from local system to container.

**Why required**  
Dependencies must be installed inside the container.

**How it works**  
Creates a Docker layer that is cached for faster builds.

---

### 🔹 `RUN pip install --no-cache-dir -r requirements.txt`

**What it is**  
Executes a command during image build.

**Why required**  
Installs Python libraries required by the app.

**How it works**  
Packages are installed into the container filesystem.

---

### 🔹 `COPY . .`

**What it is**  
Copies all application files into the container.

**Why required**  
Without this, the container has Python but no application code.

**How it works**  
Local project files are copied to `/app` inside container.

---

### 🔹 `EXPOSE 8000`

**What it is**  
Documents which port the application listens on.

**Why required**  
Used by Docker and orchestration tools (Kubernetes, ECS).

**How it works**  
Metadata only (does not publish port).

---

### 🔹 `CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]`

**What it is**  
Defines the startup command for the container.

**Why required**  
Containers must have a main running process.

**How it works**  
Starts FastAPI server when container runs.

---

## 🚀 Docker Deployment Commands

### Check Docker

```bash
docker --version
docker info
```

Checks Docker installation and daemon status.

---

### Build Image

```bash
docker build -t fastapi-app .
```

Builds an image from Dockerfile.

---

### List Images

```bash
docker images
```

Shows all local Docker images.

---

### Run Container

```bash
docker run -d -p 8000:8000 --name fastapi_container fastapi-app
```

Creates and starts a container.

---

### List Containers

```bash
docker ps
docker ps -a
```

Shows running and stopped containers.

---

### Stop / Start / Restart

```bash
docker stop fastapi_container
docker start fastapi_container
docker restart fastapi_container
```

Controls container lifecycle.

---

### View Logs

```bash
docker logs fastapi_container
docker logs -f fastapi_container
```

Used for debugging.

---

### Enter Container Shell

```bash
docker exec -it fastapi_container bash
```

Runs commands inside container.

---

### Remove Container / Image

```bash
docker rm fastapi_container
docker rmi fastapi-app
```

Deletes container and image.

---

## 🧹 Cleanup Commands

```bash
docker container prune
docker image prune
docker system prune -a
```

Frees disk space.

---

## 🔄 Docker Lifecycle

```
Dockerfile → Image → Container → Stop → Remove
```

---

## 🧠 Key Interview Points

- Images are immutable
- Containers are runtime instances
- Volumes persist data
- Port mapping exposes services

---

## ✅ Conclusion

Docker ensures consistency, portability, and fast deployments. This README covers everything needed to deploy a Python/FastAPI application using Docker.

---

Happy Dockering 🐳🚀

