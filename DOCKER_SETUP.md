# DivinePath - Docker Development Setup

## 🐳 Quick Start with Docker

This guide helps you run the entire DivinePath application using Docker.

### Prerequisites

- Docker Desktop installed (Mac/Windows) or Docker Engine (Linux)
- Docker Compose v2.0+
- Git

### Step 1: Clone and Navigate

```bash
cd /workspace
```

### Step 2: Configure Environment Variables

Create a `.env` file in the root directory:

```bash
# Secret key for JWT tokens (change in production!)
SECRET_KEY=your-super-secret-key-change-me

# LLM API Keys (Optional - leave empty for mock mode)
OPENAI_API_KEY=sk-your-openai-key
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key

# Set to 'false' if you have API keys, 'true' for mock responses
MOCK_LLM=true
```

### Step 3: Start All Services

```bash
docker-compose up --build
```

This will start:
- **PostgreSQL Database** on port 5432
- **FastAPI Backend** on port 8000
- **Expo Frontend** on ports 19000-19002

### Step 4: Access the Application

#### Backend API
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc
- Health Check: http://localhost:8000/health

#### Frontend (React Native)
1. Wait for "Tunnel ready" message in logs
2. Scan the QR code with:
   - **iOS**: Camera app or Expo Go
   - **Android**: Expo Go app
3. Or press `i` for iOS simulator, `a` for Android emulator

### Common Commands

```bash
# View logs
docker-compose logs -f

# View specific service logs
docker-compose logs -f backend
docker-compose logs -f frontend
docker-compose logs -f db

# Restart a service
docker-compose restart backend

# Stop all services
docker-compose down

# Stop and remove volumes (clean slate)
docker-compose down -v

# Run database migrations manually
docker-compose exec backend python scripts/init_db.py

# Access backend shell
docker-compose exec backend bash

# Access database
docker-compose exec db psql -U divinepath -d divinepath
```

### Testing the RAG System

```bash
# Run RAG test script
docker-compose exec backend python scripts/test_rag.py
```

### Troubleshooting

#### Frontend can't connect to backend
- Ensure both containers are running: `docker-compose ps`
- Check backend logs: `docker-compose logs backend`
- The frontend uses `host.docker.internal` to reach your host machine

#### Database connection errors
- Wait for health check to pass (about 10 seconds)
- Check DB logs: `docker-compose logs db`

#### Port already in use
- Change ports in `docker-compose.yml`
- Or stop conflicting services

### Production Deployment

For production, update:
1. Use strong `SECRET_KEY`
2. Set `MOCK_LLM=false` with real API keys
3. Use managed PostgreSQL (e.g., AWS RDS, Neon)
4. Add HTTPS/TLS termination
5. Configure proper logging and monitoring

## 🖥️ Alternative: Local Development (Without Docker)

See `LOCAL_SETUP.md` for native installation instructions.
