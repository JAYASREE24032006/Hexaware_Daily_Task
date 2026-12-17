-- 1. CREATE DATABASE
CREATE DATABASE BankDB;
GO
USE BankDB;
GO


-- 2. CREATE TABLES


CREATE TABLE Customer (
    Customer_ID INT IDENTITY(1,1) PRIMARY KEY,
    Customer_Name VARCHAR(100) NOT NULL,
    Address VARCHAR(200)
);

CREATE TABLE Relationship_Manager (
    Manager_ID INT IDENTITY(1,1) PRIMARY KEY,
    Manager_Name VARCHAR(100) NOT NULL
);

CREATE TABLE Branch (
    Branch_ID INT IDENTITY(1,1) PRIMARY KEY,
    Branch_Name VARCHAR(100) NOT NULL,
    Manager_ID INT,
    FOREIGN KEY (Manager_ID)
        REFERENCES Relationship_Manager(Manager_ID)
        ON DELETE SET NULL
        ON UPDATE NO ACTION
);

CREATE TABLE Account_Type (
    Account_Type_ID INT IDENTITY(1,1) PRIMARY KEY,
    Account_Type VARCHAR(50) UNIQUE NOT NULL,
    CHECK ((Account_Type_ID = 1 AND Account_Type = 'Savings') OR
           (Account_Type_ID <> 1 AND Account_Type <> 'Savings'))
);

CREATE TABLE Account (
    Account_Number BIGINT IDENTITY(1,1) PRIMARY KEY,
    Account_Type_ID INT NOT NULL,
    Branch_ID INT NOT NULL,
    Balance DECIMAL(12,2) NOT NULL,
    Opened_Date DATE NOT NULL,

    CHECK (Account_Type_ID <> 1 OR Balance >= 0),

    FOREIGN KEY (Account_Type_ID)
        REFERENCES Account_Type(Account_Type_ID)
        ON DELETE NO ACTION
        ON UPDATE NO ACTION,

    FOREIGN KEY (Branch_ID)
        REFERENCES Branch(Branch_ID)
        ON DELETE NO ACTION
        ON UPDATE NO ACTION
);

-- Customer and Account many-to-many relationship
CREATE TABLE Customer_Account (
    Customer_ID INT,
    Account_Number BIGINT,

    PRIMARY KEY (Customer_ID, Account_Number),

    FOREIGN KEY (Customer_ID)
        REFERENCES Customer(Customer_ID)
        ON DELETE CASCADE
        ON UPDATE NO ACTION,

    FOREIGN KEY (Account_Number)
        REFERENCES Account(Account_Number)
        ON DELETE CASCADE
        ON UPDATE NO ACTION
);

CREATE TABLE Account_Activity (
    Transaction_ID INT IDENTITY(1,1) PRIMARY KEY,
    Account_Number BIGINT NOT NULL,
    Transaction_Date DATETIME NOT NULL,
    Transaction_Text VARCHAR(255),

    FOREIGN KEY (Account_Number)
        REFERENCES Account(Account_Number)
        ON DELETE CASCADE
        ON UPDATE NO ACTION
);


-- 3. INSERT SAMPLE DATA
