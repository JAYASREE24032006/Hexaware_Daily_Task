USE master;
GO
IF DB_ID('RetailInventoryDB') IS NULL CREATE DATABASE RetailInventoryDB;
GO
USE RetailInventoryDB;
GO
DROP TABLE IF EXISTS OrderLines, Orders, Products;
CREATE TABLE Products(ProductID int PRIMARY KEY, ProductName varchar(100),
 Category varchar(50), Stock int CHECK(Stock>=0), Price decimal(10,2));
CREATE TABLE Orders(OrderID int IDENTITY PRIMARY KEY,CustomerID int,
 OrderDate date,OrderStatus varchar(30));
CREATE TABLE OrderLines(OrderLineID int IDENTITY PRIMARY KEY,
 OrderID int REFERENCES Orders(OrderID),ProductID int REFERENCES Products(ProductID),
 Quantity int CHECK(Quantity>0),UnitPrice decimal(10,2));
INSERT Products VALUES
(1,'Laptop','Electronics',20,50000),(2,'Mobile','Electronics',15,25000),
(3,'Headphones','Electronics',5,2000),(4,'Keyboard','Electronics',30,1500),
(5,'Mouse','Electronics',8,800),(6,'T-Shirt','Clothing',40,700),
(7,'Jeans','Clothing',25,1500),(8,'Jacket','Clothing',10,3000),
(9,'Shoes','Clothing',18,2500),(10,'Watch','Accessories',12,4000);
GO
CREATE OR ALTER PROCEDURE PlaceOrder @Customer int,@Product int,
 @Quantity int,@OrderDate date,@PaymentOK bit=1
AS
BEGIN
 SET NOCOUNT ON;
 SET XACT_ABORT ON;
 BEGIN TRY
  BEGIN TRAN;
  IF @Quantity<=0 THROW 50001,'Invalid quantity',1;
  UPDATE Products SET Stock=Stock-@Quantity
   WHERE ProductID=@Product AND Stock>=@Quantity;
  IF @@ROWCOUNT<>1 THROW 50002,'Insufficient stock',1;
  INSERT Orders VALUES(@Customer,@OrderDate,'Placed');
  DECLARE @OrderID int=SCOPE_IDENTITY();
  INSERT OrderLines(OrderID,ProductID,Quantity,UnitPrice)
   SELECT @OrderID,ProductID,@Quantity,Price FROM Products WHERE ProductID=@Product;
  IF @PaymentOK=0 THROW 50003,'Payment failed',1;
  COMMIT;
  SELECT 'Order placed' AS Result;
 END TRY
 BEGIN CATCH
  IF XACT_STATE()<>0 ROLLBACK;
  SELECT ERROR_MESSAGE() AS Result;
 END CATCH;
END;
GO
EXEC PlaceOrder 101,1,2,'20261010';
SELECT Stock AS BeforeStock FROM Products WHERE ProductID=3;
EXEC PlaceOrder 102,3,10,'20261011';
SELECT Stock AS AfterStock FROM Products WHERE ProductID=3;
EXEC PlaceOrder 103,1,3,'20261110';
EXEC PlaceOrder 104,2,1,'20261112',0;
SELECT * FROM Products ORDER BY ProductID;
SELECT * FROM Orders ORDER BY OrderID;
SELECT * FROM OrderLines ORDER BY OrderLineID;
