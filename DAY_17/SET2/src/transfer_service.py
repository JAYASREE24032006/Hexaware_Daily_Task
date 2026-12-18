from decimal import Decimal, InvalidOperation
import pyodbc
from src.db_connection import get_connection


class TransferService:
    def transfer(self, from_id, to_id, amount):
        try:
            amount = Decimal(str(amount))
            if not amount.is_finite() or amount <= 0:
                raise ValueError("Invalid amount")
            if amount != amount.quantize(Decimal("0.01")):
                raise ValueError("Use at most two decimal places")
            if from_id == to_id:
                raise ValueError("Accounts must be different")
            with get_connection() as conn:
                cur = conn.cursor()
                cur.execute(
                    "UPDATE Accounts SET Balance = Balance - ? "
                    "WHERE AccountID = ? AND Balance >= ?",
                    amount, from_id, amount
                )
                if cur.rowcount != 1:
                    raise ValueError(
                        "Insufficient balance or invalid sender"
                    )
                cur.execute(
                    "UPDATE Accounts SET Balance = Balance + ? "
                    "WHERE AccountID = ?", amount, to_id
                )
                if cur.rowcount != 1:
                    raise ValueError("Receiver not found")
        except (ValueError, InvalidOperation, pyodbc.Error) as e:
            return f"FAILED: {e}"
        return "SUCCESS: Transfer completed"

    def show_accounts(self):
        with get_connection() as conn:
            rows = conn.cursor().execute(
                "SELECT * FROM Accounts ORDER BY AccountID"
            ).fetchall()
            for row in rows:
                print(row[0], row[1], f"{row[2]:,.2f}")
            print(f"Total balance: {sum(row[2] for row in rows):,.2f}")
