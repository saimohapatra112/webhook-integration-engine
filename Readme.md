# Webhook Integration Engine

A reliable, secure and scalable webhook delivery engine built using Python, FastAPI, PostgreSQL, Redis and Celery.

## Project Objective

Build an event-driven webhook platform that allows applications to publish events and deliver notifications to registered subscriber endpoints with reliability, security and observability.

## Planned Features

- Event registration and publishing
- Webhook endpoint registration
- API key authentication
- HMAC signature verification
- Asynchronous webhook delivery
- Automatic retries with exponential backoff
- Delivery attempt tracking
- Idempotency
- Dead-letter queue
- Manual event replay
- Transactional outbox pattern
- Structured logging and monitoring
- Automated testing and CI/CD

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming language |
| FastAPI | REST API framework |
| PostgreSQL | Persistent storage |
| SQLAlchemy | Database ORM |
| Alembic | Database migrations |
| Redis | Message broker |
| Celery | Background task processing |
| Docker | Containerization |
| Docker Compose | Local infrastructure |
| Pytest | Automated testing |
| GitHub Actions | CI/CD |

## Development Environment

- Ubuntu 24.04 LTS on WSL2
- Python 3.12
- Docker Engine
- Docker Compose
- Visual Studio Code

## Development Roadmap

- [x] Phase 0 — Development environment setup
- [ ] Phase 1 — Foundation
- [ ] Phase 2 — Core webhook engine
- [ ] Phase 3 — Reliability
- [ ] Phase 4 — Observability
- [ ] Phase 5 — Testing and deployment

## Project Status

Under active development.