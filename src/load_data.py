"""Load the CodeKin staging tables from Supabase into pandas DataFrames."""

import os

import pandas as pd
import psycopg
from dotenv import load_dotenv


load_dotenv()


def read_table(sql):
    """Run one SELECT query and return the result as a DataFrame."""
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        cursor = conn.execute(sql)
        columns = [col.name for col in cursor.description]
        return pd.DataFrame(cursor.fetchall(), columns=columns)

def load_icd9():
    return read_table('select code, description from "ICD_9_Stage" order by code')


def load_icd10():
    return read_table('select code, description from "ICD_10_Stage" order by code')

