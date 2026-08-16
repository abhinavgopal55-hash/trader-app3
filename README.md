# Panchayat Trader Survey

FastAPI + SQLAlchemy web app for maintaining a Panchayat trader survey/register.

## Free deployment: GitHub + Render + Neon

This project is prepared for a free Render web service with a Neon PostgreSQL database. Render's free web service can host Python/FastAPI, but its local filesystem is ephemeral, so do **not** use SQLite for production data on Render.

### 1. Create the Neon database

1. Create a Neon account and create a PostgreSQL project.
2. Copy the PostgreSQL connection string from Neon.
3. Keep the connection string private. Do not commit it to GitHub.

The connection string normally looks like:

```text
postgresql://USER:PASSWORD@HOST/DBNAME?sslmode=require
```

### 2. Put this project on GitHub

Create a new GitHub repository and upload all files from this folder.

Do **not** upload `traders.db`, `.env`, passwords, or database URLs. The included `.gitignore` protects common local secrets/database files.

### 3. Create the Render service

In Render:

1. Click **New → Web Service**.
2. Connect your GitHub repository.
3. Choose the **Free** instance.
4. Render will read `render.yaml`, or you can use these settings manually:

```text
Build Command: pip install -r requirements.txt
Start Command: uvicorn main:app --host 0.0.0.0 --port $PORT
```

5. Add an environment variable:

```text
Key: DATABASE_URL
Value: <your Neon PostgreSQL connection string>
```

### 4. Deploy

After deployment, test:

```text
https://YOUR-APP.onrender.com/health
```

You should receive:

```json
{"status":"ok"}
```

Then open:

```text
https://YOUR-APP.onrender.com/
```

## Local development

Python 3.13 is recommended.

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run:

```bash
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000`.

By default, local development uses `traders.db` (SQLite). When `DATABASE_URL` is set, PostgreSQL is used instead.

## Important free-tier note

Render Free services can spin down after inactivity and their local filesystem is ephemeral. Therefore the application should use Neon/PostgreSQL for data that must persist. Render also states that its Free Postgres databases expire after 30 days, which is why this project does not create a Render Postgres database automatically.
