import os
import pyodbc
from contextlib import contextmanager


@contextmanager
def get_connection(autocommit=False):
    password = os.environ["DB_PASSWORD"].replace("}", "}}")
    server = os.getenv("DB_SERVER", "127.0.0.1,1433")
    user = os.getenv("DB_USER", "sa")
    trust = os.getenv("DB_TRUST_CERT", "yes")
    conn = pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        f"SERVER={server};DATABASE=OrderDB;UID={user};"
        f"PWD={{{password}}};Encrypt=yes;TrustServerCertificate={trust};",
        autocommit=autocommit, timeout=5
    )
    try:
        yield conn
        if not autocommit:
            conn.commit()
    except Exception:
        if not autocommit:
            conn.rollback()
        raise
    finally:
        conn.close()
