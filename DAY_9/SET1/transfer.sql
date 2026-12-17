USE master;
GO
IF DB_ID('BankTransferDB') IS NULL CREATE DATABASE BankTransferDB;
GO
USE BankTransferDB;
GO
ALTER DATABASE BankTransferDB SET ALLOW_SNAPSHOT_ISOLATION ON;
GO
DROP TABLE IF EXISTS FeeLedger, Transactions, Account;
CREATE TABLE Account (AccountID int PRIMARY KEY,
 Balance decimal(15,2) NOT NULL CHECK (Balance >= 0),
 Status varchar(20) NOT NULL);
CREATE TABLE Transactions (TransactionID int IDENTITY PRIMARY KEY,
 AccountID int REFERENCES Account(AccountID),
 Amount decimal(15,2), Direction varchar(10),
 TransactionDate datetime2 NOT NULL);
CREATE TABLE FeeLedger (FeeID int IDENTITY PRIMARY KEY,
 AccountID int REFERENCES Account(AccountID), FeeAmount decimal(15,2));
INSERT Account VALUES (1,10000,'Active'),(2,5000,'Active'),(3,2000,'Frozen');
GO
CREATE OR ALTER PROCEDURE FundTransfer
 @From int, @To int, @Amount decimal(15,2),
 @Fail bit = 0, @Fee bit = 0
AS
BEGIN
 SET NOCOUNT ON;
 SET XACT_ABORT OFF;
 BEGIN TRY
  BEGIN TRAN;
  IF @From = @To OR @Amount <= 0
   THROW 50001, 'Invalid transfer', 1;
  IF (SELECT COUNT(*) FROM Account WITH (UPDLOCK,HOLDLOCK)
      WHERE AccountID IN (@From,@To) AND Status='Active') <> 2
   THROW 50002, 'Account missing or inactive', 1;
  UPDATE Account SET Balance=Balance-@Amount
   WHERE AccountID=@From AND Balance>=@Amount;
  IF @@ROWCOUNT <> 1 THROW 50003, 'Insufficient balance', 1;
  IF @Fail=1 THROW 50004, 'Simulated failure after debit', 1;
  UPDATE Account SET Balance=Balance+@Amount WHERE AccountID=@To;
  INSERT Transactions(AccountID,Amount,Direction,TransactionDate)
   VALUES (@From,@Amount,'DEBIT','2026-11-10'),
          (@To,@Amount,'CREDIT','2026-11-10');
  IF @Fee=1
  BEGIN
   SAVE TRAN FeePosting;
   BEGIN TRY
    INSERT FeeLedger(AccountID,FeeAmount) VALUES (@From,50);
    THROW 50005, 'Simulated fee failure', 1;
   END TRY
   BEGIN CATCH
    IF XACT_STATE() <> 1 THROW;
    ROLLBACK TRAN FeePosting;
    SELECT 'Fee rolled back' AS Result;
   END CATCH;
  END;
  COMMIT;
  SELECT 'Transfer successful' AS Result;
 END TRY
 BEGIN CATCH
  IF XACT_STATE() <> 0 ROLLBACK;
  SELECT ERROR_MESSAGE() AS Result;
 END CATCH;
END;
GO
-- Task 1: successful transfer
EXEC FundTransfer 1,2,1000;
SELECT * FROM Account ORDER BY AccountID;
-- Task 2: rollback evidence
SELECT Balance AS BeforeRollback FROM Account WHERE AccountID=1;
EXEC FundTransfer 1,2,500,1;
SELECT Balance AS AfterRollback FROM Account WHERE AccountID=1;
-- Task 3: partial rollback
EXEC FundTransfer 1,2,1000,0,1;
SELECT * FROM Account ORDER BY AccountID;
SELECT * FROM FeeLedger;
