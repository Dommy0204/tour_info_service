# Deployment with Docker

## Prerequisites
- Docker
- Docker Compose

## How to run

1. Build and start services:
   ```bash
   docker-compose up -d --build
   ```

2. Access the application:
   - Frontend: http://localhost:8080
   - Backend API: http://localhost:8080/api/v1/ (proxied) or http://localhost:8000/api/v1/ (direct)
   - API Documentation: http://localhost:8000/docs

## Notes
- Database data is persisted in `db_data` volume.
- Backend code is mounted as volume in `docker-compose.yml` for development convenience.
- Frontend is served via Nginx.
- Default database credentials: root/root, database: tour_info_db.

