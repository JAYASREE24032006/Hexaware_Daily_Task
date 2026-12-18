CREATE DATABASE Day10Bank;
GO
USE Day10Bank;
GO
CREATE TABLE accounts (
    account_id int PRIMARY KEY,
    account_type varchar(20) NOT NULL,
    balance decimal(12,2) NOT NULL,
    CHECK (account_type<>'Savings' OR balance>=0)
);
CREATE TABLE account_transaction (
    txn_id int PRIMARY KEY,
    account_id int REFERENCES accounts(account_id),
    amount decimal(12,2) NOT NULL
);
CREATE TABLE transaction_audit (
    audit_id int IDENTITY PRIMARY KEY,
    txn_id int, action_type varchar(10),
    old_account int, new_account int,
    old_amount decimal(12,2),
    new_amount decimal(12,2),
    changed_by sysname, changed_at datetime2
);
INSERT accounts VALUES (1,'Savings',100),
    (2,'Savings',200),(3,'Savings',300),
    (4,'Savings',400),(5,'Savings',500);
GO
CREATE TRIGGER trg_transaction_audit
ON account_transaction AFTER INSERT, UPDATE, DELETE AS
BEGIN
    SET NOCOUNT ON;
    INSERT transaction_audit
    SELECT COALESCE(i.txn_id,d.txn_id),
        CASE WHEN d.txn_id IS NULL THEN 'INSERT'
             WHEN i.txn_id IS NULL THEN 'DELETE'
             ELSE 'UPDATE' END,
        d.account_id,i.account_id,d.amount,i.amount,
        ORIGINAL_LOGIN(),SYSUTCDATETIME()
    FROM inserted i FULL JOIN deleted d
        ON i.txn_id=d.txn_id;
END;
GO
CREATE VIEW vw_accounts AS
SELECT account_id,account_type,balance FROM accounts;
GO
CREATE TRIGGER trg_balance_guard ON vw_accounts
INSTEAD OF UPDATE AS
BEGIN
    SET NOCOUNT ON;
    IF UPDATE(account_id) OR UPDATE(account_type)
        THROW 50002,'Only balance updates allowed',1;
    IF EXISTS (SELECT 1 FROM inserted
        WHERE account_type='Savings' AND balance<0)
        THROW 50003,'Savings balance cannot be negative',1;
    UPDATE a SET balance=i.balance
    FROM accounts a JOIN inserted i
        ON a.account_id=i.account_id;
END;
GO
CREATE TABLE balance_audit (
    account_id int, old_balance decimal(12,2),
    new_balance decimal(12,2), changed_at datetime2
);
GO
CREATE TRIGGER trg_balance_audit ON accounts AFTER UPDATE AS
BEGIN
    SET NOCOUNT ON;
    INSERT balance_audit
    SELECT i.account_id,d.balance,i.balance,SYSUTCDATETIME()
    FROM inserted i JOIN deleted d
        ON i.account_id=d.account_id
    WHERE i.balance<>d.balance;
END;
GO
CREATE ROLE bank_editor;
GRANT SELECT, UPDATE ON vw_accounts TO bank_editor;
GRANT SELECT, INSERT, UPDATE, DELETE
    ON account_transaction TO bank_editor;
DENY INSERT, UPDATE, DELETE ON transaction_audit TO bank_editor;
DENY INSERT, UPDATE, DELETE ON balance_audit TO bank_editor;
