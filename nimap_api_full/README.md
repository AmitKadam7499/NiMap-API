# Django REST Machine Test — Clients & Projects

Tech: Django 5, DRF, JWT (SimpleJWT), PostgreSQL.

## DB Design
- User (built-in)
- Client: id, client_name (unique), created_at, updated_at, created_by -> User
- Project: id, project_name, client -> Client, users <-> User (M2M), created_at, updated_at, created_by -> User
- A client has many projects; a project has many users.

## How to run (Docker)
```bash
docker compose up --build
```
Open http://localhost:8000/admin (create users), then get JWT at `/api/token/`.

## How to run (Local)
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Set env vars (or copy .env.example)
export DJANGO_SECRET_KEY=change-me
export DJANGO_DEBUG=True
export POSTGRES_DB=nimap_db
export POSTGRES_USER=nimap_user
export POSTGRES_PASSWORD=nimap_pass
export POSTGRES_HOST=localhost
export POSTGRES_PORT=5432

python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

## Auth
Obtain JWT:
```bash
curl -X POST http://localhost:8000/api/token/   -H "Content-Type: application/json"   -d '{"username":"admin","password":"<pass>"}'
```

## Endpoints
- GET /clients/
- POST /clients/
- GET /clients/{id}/
- PATCH/PUT /clients/{id}/
- DELETE /clients/{id}/ (204)
- POST /clients/{id}/projects/
- GET /projects/

See `postman/Nimap.postman_collection.json` for ready-made requests.
