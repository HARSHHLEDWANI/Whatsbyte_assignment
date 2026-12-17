# Healthcare Backend

Django + Django REST Framework + PostgreSQL + JWT (simplejwt).

## Setup

Requires Python 3.9+ and a running PostgreSQL server.

```bash
python -m venv venv
source venv/bin/activate          # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Create the database (adjust user as needed)
psql -U postgres -c "CREATE DATABASE healthcare;"

cp .env.example .env              # then edit SECRET_KEY and DB_* values
python manage.py migrate
python manage.py runserver
```

Generate a secret key with:

```bash
python -c "from django.core.management.utils import get_random_secret_key as k; print(k())"
```

## Authentication

Send the access token from login on every protected request:

```
Authorization: Bearer <access>
```

## Endpoints

| Method | URL | Auth | Sample body |
|---|---|---|---|
| POST | `/api/auth/register/` | None | `{"name": "Asha Rao", "email": "asha@example.com", "password": "Str0ng!pass9"}` |
| POST | `/api/auth/login/` | None | `{"email": "asha@example.com", "password": "Str0ng!pass9"}` |
| POST | `/api/auth/token/refresh/` | None | `{"refresh": "<refresh token>"}` |
| GET | `/api/patients/` | JWT | — (only your own patients) |
| POST | `/api/patients/` | JWT | `{"name": "Ravi Kumar", "age": 42, "gender": "M", "phone": "+919876543210", "address": "12 MG Road, Pune", "medical_history": "Hypertension"}` |
| GET | `/api/patients/<id>/` | JWT | — (404 if not yours) |
| PUT / PATCH | `/api/patients/<id>/` | JWT | `{"age": 43}` (PATCH) or full body (PUT) |
| DELETE | `/api/patients/<id>/` | JWT | — |
| GET | `/api/doctors/` | JWT | — (all doctors) |
| POST | `/api/doctors/` | JWT | `{"name": "Dr. Meera Iyer", "specialization": "Cardiology", "email": "meera@clinic.com", "phone": "+919812345678", "experience_years": 12}` |
| GET | `/api/doctors/<id>/` | JWT | — |
| PUT / PATCH | `/api/doctors/<id>/` | JWT, creator only | `{"experience_years": 13}` (PATCH) or full body (PUT) |
| DELETE | `/api/doctors/<id>/` | JWT, creator only | — |
| POST | `/api/mappings/` | JWT | `{"patient": 1, "doctor": 1}` |
| GET | `/api/mappings/` | JWT | — (mappings for your patients) |
| GET | `/api/mappings/<patient_id>/` | JWT | — (doctors assigned to your patient) |
| DELETE | `/api/mappings/<mapping_id>/` | JWT | — |

`gender` accepts `M`, `F` or `O`. Phone numbers must be 8–15 digits, optionally starting with `+`.

Status codes: `201` created, `204` deleted, `400` validation error, `401` missing or invalid token, `403` not the doctor's creator, `404` not found or not yours.
