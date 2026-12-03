# IT Team Task Manager

A Django portfolio project for managing tasks, assignments, and deadlines across IT teams. Teams own projects; workers can create tasks, assign teammates, and track their own work.

![Task Manager dashboard](docs/screenshots/02-dashboard.png)

## What it demonstrates

- A relational model for teams, workers, projects, tasks, tags, and task types. See the [database diagram](docs/db-diagram.png).
- A custom Django user model, task permissions, and team-based project access.
- Task creation, assignment, and completion, plus a separate view for each worker’s assigned tasks.
- Ukrainian and Polish translations, with automated tests for localization, permissions, model relationships, sorting, and views.

**Stack:** Python 3.12, Django 5, PostgreSQL 16, Bootstrap 5, Docker Compose. The production container uses Gunicorn.

## Run locally

Requires Git, Docker with the Compose plugin, and Make. The application currently lives on the `develop` branch.

```sh
git clone --branch develop https://github.com/Ilnytskyi-Oleh/py-portfolio-task-manager.git
cd py-portfolio-task-manager
cp .env.example .env
make up-dev
```

Open <http://localhost:8000>. The development container runs migrations and loads sample data by default. Use the local demo login shown on the sign-in page. If you have disabled demo seeding, run `make createsuperuser` to create your own account instead.

| Command | What it does |
| --- | --- |
| `make logs` | Follow the development app logs |
| `make test-docker` | Run the automated tests in the development container |
| `make down` | Stop the stack without deleting the database volume |

## Run checks without PostgreSQL

The Django test settings use an in-memory SQLite database. They are for tests, not for running a persistent local instance.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
make lint
make test
```

## Explore the project

- [Screenshots](docs/screenshots): dashboard, tasks, projects, teams, and admin.
- [Models, views, and forms](tasks): the task-management application.
- [Tests](tests): Django test cases.
- [Environment template](.env.example): local database and web configuration.
- [Compose configuration](docker-compose.yml): separate development and production profiles.

The demo configuration is for local development. Use a unique Django secret key and database password for a deployment, and keep demo users disabled in production.
