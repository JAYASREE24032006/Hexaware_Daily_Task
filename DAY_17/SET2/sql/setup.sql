CREATE DATABASE BankDB;
GO
USE BankDB;
GO
CREATE TABLE Accounts (
    AccountID INT PRIMARY KEY,
    CustomerName VARCHAR(100) NOT NULL,
    Balance DECIMAL(12,2) NOT NULL CHECK (Balance >= 0)
);
INSERT INTO Accounts VALUES
(101, 'Arun', 10000),
(102, 'Kumar', 5000),
(103, 'Priya', 8000);
GO
CREATE OR ALTER PROCEDURE usp_TransferMoney
    @FromID INT,
    @ToID INT,
    @Amount DECIMAL(12,2),
    @Status VARCHAR(200) OUTPUT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRY
        BEGIN TRANSACTION;
        IF @Amount IS NULL OR @Amount <= 0
            THROW 50001, 'Invalid amount', 1;
        IF @FromID = @ToID
            THROW 50002, 'Accounts must be different', 1;

        UPDATE Accounts SET Balance = Balance - @Amount
        WHERE AccountID = @FromID AND Balance >= @Amount;
        IF @@ROWCOUNT = 0
            THROW 50003, 'Insufficient balance or invalid sender', 1;

        UPDATE Accounts SET Balance = Balance + @Amount
        WHERE AccountID = @ToID;
        IF @@ROWCOUNT = 0
            THROW 50004, 'Receiver not found', 1;

        COMMIT TRANSACTION;
        SET @Status = 'SUCCESS: Transfer completed';
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        SET @Status = 'FAILED: ' + ERROR_MESSAGE();
    END CATCH;
END;
GO
