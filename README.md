🚦 Edge-Limit – API Rate Limiting with FastAPI & Redis

A backend project that demonstrates API rate limiting using a Token Bucket algorithm, implemented as a FastAPI middleware and backed by Redis for distributed state management.

This project is designed to be production-oriented, containerized with Docker, and easy to run locally or deploy.

🧠 Problem Statement

Public APIs must protect themselves from abuse, accidental overload, or malicious traffic.
Rate limiting ensures that each client is allowed only a fixed number of requests in a given time window.

This project implements a Redis-backed rate limiter that:

Works across multiple instances

Is independent of application logic

Can be tuned via environment variables

⚙️ How It Works

Algorithm: Token Bucket

Where: Custom FastAPI middleware

State Storage: Redis

Keying Strategy: Client IP address

Flow

Incoming request enters middleware

Client IP is identified

Token bucket is checked in Redis

Request is:

✅ Allowed if tokens remain

❌ Blocked with HTTP 429 if limit exceeded

🛠️ Tech Stack

FastAPI – backend framework

Redis – distributed rate limit storage

Docker – containerization

Docker Compose – service orchestration

📌 Design Decisions

Redis over in-memory: enables horizontal scaling

Middleware-based: keeps business logic clean

Env-based config: supports multiple environments

Dockerized: easy deployment & reproducibility