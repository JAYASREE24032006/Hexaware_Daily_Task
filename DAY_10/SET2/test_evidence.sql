USE Day10Bank;
INSERT account_transaction VALUES (11,1,50),(12,2,75);
UPDATE account_transaction SET amount=60 WHERE txn_id=11;
DELETE account_transaction WHERE txn_id=12;
BEGIN TRY
    UPDATE vw_accounts SET balance=balance-150;
END TRY
BEGIN CATCH
    SELECT ERROR_MESSAGE() AS Result;
END CATCH;
SELECT * FROM accounts ORDER BY account_id;
UPDATE vw_accounts SET balance=balance+10;
SELECT * FROM balance_audit ORDER BY account_id;
SELECT * FROM transaction_audit ORDER BY audit_id;
GO
CREATE TABLE recursion_demo (id int PRIMARY KEY, n int);
INSERT recursion_demo VALUES (1,0);
GO
CREATE TRIGGER trg_recursion_demo ON recursion_demo
AFTER UPDATE AS
BEGIN
    SET NOCOUNT ON;
    IF TRIGGER_NESTLEVEL(OBJECT_ID('trg_recursion_demo'))>1
        RETURN;
    UPDATE r SET n=r.n+1
    FROM recursion_demo r JOIN inserted i ON r.id=i.id;
END;
GO
ALTER DATABASE Day10Bank SET RECURSIVE_TRIGGERS ON;
UPDATE recursion_demo SET n=1 WHERE id=1;
SELECT * FROM recursion_demo;
ALTER DATABASE Day10Bank SET RECURSIVE_TRIGGERS OFF;
