# django-todo

Small Django todo application with a server-rendered UI, SQLite database, and static asset support for local development and simple deployment.

## Clone the project

```bash
git clone <your-repo-url>
cd todo
```

## Install dependencies with uv

Install `uv` if you do not already have it available on your machine.

```bash
python -m pip install uv
```

Create the local environment and install dependencies:

```bash
python -m uv sync
```

## Run the app locally

Start the Django development server from the repo root:

```bash
python -m uv run --directory django_todo manage.py runserver
```

Then open:

```text
http://127.0.0.1:8000/todo/
```

## Run tests

```bash
python -m uv run --directory django_todo manage.py test
```
