# Traffic Backend - Repo Skeleton (Prototype)

## Overview
This repo contains a minimal skeleton for the Traffic Management backend:
- FastAPI-based API server (api/)
- CV inference worker placeholder (cv_service/)
- RL worker placeholder (rl_service/)
- infra: basic DB schema
- docker-compose for local development

## Quick start (local)
1. Copy `.env.example` -> `.env` and edit if needed.
2. Build & start everything:
   ```bash
   docker-compose up --build