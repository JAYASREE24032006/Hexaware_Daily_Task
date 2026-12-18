import os
import pyodbc
from src.retry import retry, DatabaseConnectionError


def get_connection():
    password = os.getenv("DB_PASSWORD")
    if not password:
        raise DatabaseConnectionError("Set DB_PASSWORD before connecting")
    password = password.replace("}", "}}")
    server = os.getenv("DB_SERVER", "127.0.0.1,1433")
    user = os.getenv("DB_USER", "sa")
    trust = os.getenv("DB_TRUST_CERT", "yes")

    def connect():
        return pyodbc.connect(
            "DRIVER={ODBC Driver 18 for SQL Server};"
            f"SERVER={server};DATABASE=LearningDB;UID={user};"
            f"PWD={{{password}}};Encrypt=yes;"
            f"TrustServerCertificate={trust};",
            timeout=5
        )
    return retry(connect, pyodbc.OperationalError, "SQL Server connection")
