import pyodbc
from src.db_connection import get_connection
from src.transfer_service import TransferService


class TransferProcedure(TransferService):
    def transfer(self, from_id, to_id, amount):
        query = """
        DECLARE @Result VARCHAR(200);
        EXEC dbo.usp_TransferMoney ?, ?, ?, @Result OUTPUT;
        SELECT @Result AS Status;
        """
        try:
            with get_connection(autocommit=True) as conn:
                cur = conn.cursor().execute(query, from_id, to_id, amount)
                while True:
                    if (cur.description and
                            cur.description[0][0] == "Status"):
                        row = cur.fetchone()
                        return row[0] if row else "No status returned"
                    if not cur.nextset():
                        return "No status returned"
        except pyodbc.Error as e:
            return f"Database error: {e}"
