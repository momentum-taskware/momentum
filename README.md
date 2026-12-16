# Momentum


[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/momentum-taskware/momentum?quickstart=1)

**Current sprint:** [Sprint 1](https://github.com/momentum-taskware/momentum/milestone/1)

Momentum is a web-based task tracker. Users can create and manage tasks with
priorities, due dates, estimated completion times, and recurring schedules.
Tasks are organized in **The Stack**, which sorts them by what needs attention
first.

Built by the poor students using Scrum.

## Tech Stack #toaster

| Layer          | Technology                                |
|----------------|-------------------------------------------|
| Backend        | Python 3.12+, Flask                       |
| Database       | SQLite (local dev), PostgreSQL (CI/production) |
| ORM            | Flask-SQLAlchemy                          |
| Frontend       | HTML, CSS, JavaScript (Jinja2 templates)  |
| Testing        | pytest, pytest-cov                        |
| CI             | GitHub Actions                            |

## Project Structure

```
momentum/
├── .devcontainer/
│   └── devcontainer.json  # Codespaces / dev container setup (Python 3.12, port 5000)
├── app/
│   ├── __init__.py        # App factory and database setup
│   ├── models.py          # Database tables (Task)
│   ├── routes.py          # Pages and API endpoints
│   └── templates/
│       └── index.html     # Home page
├── docs/
│   └── images/
│       └── layout.png     # Page layout mockup
├── tests/
│   ├── conftest.py        # Shared test fixtures (test app, client)
│   └── test_tasks.py      # Task tests
├── .github/workflows/
│   └── tests.yml          # CI: runs tests on Ubuntu + PostgreSQL
├── pytest.ini             # pytest configuration
├── requirements.txt       # Python dependencies
└── run.py                 # Starts the development server
```

## Getting Started

### 1. Clone the repo
```bash
git clone https://github.com/momentum-taskware/momentum.git
cd momentum
```

### 2. Create and activate a virtual environment
```bash
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\activate

# Mac/Linux
source .venv/bin/activate
```
Your terminal prompt should start with `(.venv)`.

> **Windows:** If activation fails with "running scripts is disabled," run
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again.

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
python run.py
```
Open http://127.0.0.1:5000 in your browser.

In VS Code, select the `.venv` interpreter
(Ctrl+Shift+P → **Python: Select Interpreter**).

## Getting Started in Codespaces

Codespaces runs the project in the cloud, so you don't need Python installed
locally.

### 1. Open a Codespace
Click the **Open in GitHub Codespaces** badge at the top of this README, or on
GitHub go to **Code → Codespaces → Create codespace on main**.

The first launch takes a few minutes. The dev container installs Python 3.12
and the project dependencies automatically, so you can skip the virtual
environment and `pip install` steps above.

### 2. Start Flask
In the Codespace terminal, run:
```bash
flask --app app run --debug
```
The app will not start until you run this command. `--debug` reloads the
server automatically when you save a file.

### 3. Open the app
When Flask starts, Codespaces shows a pop-up for port 5000 (labeled
**Momentum**). Click **Open in Browser**. You can also open it later from the
**Ports** tab.

## Running Tests

```bash
pytest --cov=app
```

Tests use a temporary in-memory SQLite database locally, so they never touch
your development data. On GitHub, the same tests run against PostgreSQL.

## Continuous Integration

Every push and pull request triggers the workflow in
`.github/workflows/tests.yml`, which:

1. Starts a fresh Ubuntu environment
2. Starts a PostgreSQL 16 database
3. Installs Python 3.12 and the project dependencies
4. Runs the full test suite with coverage

Check results in the **Actions** tab. A green check means all tests passed.

## Routes

| Method | Route         | Purpose                                     |
|--------|---------------|---------------------------------------------|
| GET    | `/`           | Home page; lists tasks sorted by priority   |
| POST   | `/tasks`      | Create a task from the browser form         |
| POST   | `/api/tasks`  | Create a task via JSON (for JavaScript use) |

## Contributing

1. Pull the latest `main`: `git pull`
2. Create a branch for your user story: `git checkout -b short-description`
3. Make your changes **and add tests** for them
4. Run `pytest` locally before pushing
5. Push your branch and open a Pull Request
6. Merge only after the CI checks pass and a teammate has reviewed it

**Definition of Done includes:** code works locally, tests are written and
passing, and CI is green.

## Notes

- **Changed a model and got a "no such column" error?** `db.create_all()`
  doesn't modify existing tables. Delete `momentum.db` and restart the app to
  rebuild it. (We plan to add Flask-Migrate later to handle this properly.)
- Never commit real passwords or secrets. Use GitHub Secrets for those.

