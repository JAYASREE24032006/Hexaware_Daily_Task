CREATE DATABASE OrderDB;
GO
USE OrderDB;
GO
CREATE TABLE Products (
    ProductID INT PRIMARY KEY,
    ProductName VARCHAR(100) NOT NULL,
    Price DECIMAL(10,2) NOT NULL CHECK (Price >= 0),
    Stock INT NOT NULL CHECK (Stock >= 0)
);
CREATE TABLE Orders (
    OrderID INT IDENTITY(1,1) PRIMARY KEY,
    CustomerName VARCHAR(100) NOT NULL,
    ProductID INT NOT NULL REFERENCES Products(ProductID),
    Quantity INT NOT NULL CHECK (Quantity > 0),
    Status VARCHAR(30) NOT NULL DEFAULT 'Pending',
    OrderDate DATETIME NOT NULL DEFAULT GETDATE()
);
INSERT INTO Products VALUES
(101, 'Laptop', 50000, 15),
(102, 'Mouse', 500, 100),
(103, 'Keyboard', 1500, 75);
GO
CREATE OR ALTER PROCEDURE usp_PlaceOrder
    @CustomerName VARCHAR(100),
    @ProductID INT,
    @Quantity INT
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;
    BEGIN TRY
        BEGIN TRANSACTION;
        IF @Quantity IS NULL OR @Quantity <= 0
            THROW 50001, 'Invalid quantity', 1;
        IF @CustomerName IS NULL OR LTRIM(RTRIM(@CustomerName)) = ''
            THROW 50002, 'Customer name required', 1;

        DECLARE @Stock INT, @OrderID INT;
        SELECT @Stock = Stock FROM Products WITH (UPDLOCK, HOLDLOCK)
        WHERE ProductID = @ProductID;
        IF @Stock IS NULL
            THROW 50003, 'Product not found', 1;
        IF @Stock < @Quantity
            THROW 50004, 'Insufficient stock', 1;

        INSERT INTO Orders (CustomerName, ProductID, Quantity)
        VALUES (@CustomerName, @ProductID, @Quantity);
        SET @OrderID = SCOPE_IDENTITY();
        UPDATE Products SET Stock = Stock - @Quantity
        WHERE ProductID = @ProductID;
        COMMIT TRANSACTION;
        SELECT @OrderID AS OrderID;
    END TRY
    BEGIN CATCH
        IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
        THROW;
    END CATCH;
END;
GO
CREATE OR ALTER VIEW vw_order_summary AS
SELECT o.OrderID, o.CustomerName, p.ProductName, o.Quantity,
       p.Price, o.Quantity * p.Price AS TotalAmount,
       o.Status, o.OrderDate
FROM Orders o JOIN Products p ON o.ProductID = p.ProductID;
GO
