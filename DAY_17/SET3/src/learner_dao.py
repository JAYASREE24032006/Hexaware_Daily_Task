from contextlib import closing
import pyodbc
from src.db_connection import get_connection
from src.retry import retry


class LearnerDAO:
    def get_progress(self, learner_id):
        def read():
            with closing(get_connection()) as conn:
                conn.timeout = 5
                rows = conn.cursor().execute(
                    "SELECT LearnerID, LearnerName, CourseName, Progress "
                    "FROM vw_LearnerProgress WHERE LearnerID = ?",
                    learner_id
                ).fetchall()
                return [dict(learner_id=r[0], name=r[1], course=r[2],
                             progress=r[3]) for r in rows]
        return retry(read, pyodbc.OperationalError, "Learner progress read")
