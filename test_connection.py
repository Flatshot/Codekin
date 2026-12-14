"""Check that the DATABASE_URL in .env can reach the Supabase database."""
import os

import psycopg
from dotenv import load_dotenv

load_dotenv()  # reads .env from this folder into environment variables

url = os.environ.get("DATABASE_URL", "")
if not url:
    raise SystemExit("DATABASE_URL is empty: fill it in .env and save the file.")

with psycopg.connect(url, connect_timeout=10) as conn:
    version = conn.execute("select version()").fetchone()[0]
    print("Connected:", version)
