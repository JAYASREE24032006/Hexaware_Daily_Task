CREATE DATABASE SalesAnalyticsDB;
GO
USE SalesAnalyticsDB;
GO
CREATE TABLE Sales (
    OrderID INT PRIMARY KEY,
    Customer VARCHAR(50),
    Category VARCHAR(50),
    Price DECIMAL(10,2),
    Quantity INT,
    OrderDate DATE,
    Region VARCHAR(30),
    City VARCHAR(30)
);

INSERT INTO Sales VALUES
(101,'Arun','Electronics',1000,2,'2026-01-10','South','Chennai'),
(102,'Kumar','Clothing',500,3,'2026-01-15','South','Madurai'),
(103,'Arun','Electronics',2000,1,'2026-02-10','South','Chennai'),
(104,'Priya','Grocery',200,5,'2026-02-12','North','Delhi'),
(105,'Ravi','Clothing',800,2,'2026-02-20','South','Trichy'),
(106,'Kumar','Grocery',300,4,'2026-03-05','South','Madurai'),
(107,'Divya','Electronics',3000,1,'2026-03-10','North','Delhi'),
(108,'Arun','Clothing',600,2,'2026-03-15','South','Chennai'),
(109,'Priya','Grocery',100,6,'2026-03-20','North','Delhi'),
(110,'Ravi','Electronics',1500,2,'2026-03-25','South','Trichy'),
(111,'Ajay','Electronics',NULL,2,'2026-04-01','South','Chennai'),
(112,'Ram','Clothing',NULL,3,'2026-04-02','South','Madurai'),
(113,'Vijay','Grocery',500,2,'2026-04-03','South','Chennai');
GO

CREATE VIEW ValidSales AS
SELECT *, Price * Quantity AS Revenue
FROM Sales
WHERE Price IS NOT NULL AND Price >= 0 AND Quantity > 0;
GO

SELECT Category, SUM(Revenue) AS TotalRevenue
FROM ValidSales GROUP BY Category
ORDER BY Category;

SELECT TOP 3 Customer, SUM(Revenue) AS TotalSpent
FROM ValidSales GROUP BY Customer
ORDER BY TotalSpent DESC, Customer;

SELECT CASE WHEN Revenue >= 2000 THEN 'High' ELSE 'Low' END AS OrderType,
       COUNT(*) AS OrderCount
FROM ValidSales
GROUP BY CASE WHEN Revenue >= 2000 THEN 'High' ELSE 'Low' END
ORDER BY OrderType;

SELECT FORMAT(OrderDate, 'yyyy-MM') AS SalesMonth,
       SUM(Revenue) AS TotalRevenue
FROM ValidSales GROUP BY FORMAT(OrderDate, 'yyyy-MM')
ORDER BY SalesMonth;

SELECT Customer, COUNT(*) AS OrderCount
FROM ValidSales GROUP BY Customer HAVING COUNT(*) > 1
ORDER BY Customer;

SELECT AVG(Revenue) AS AverageBasket FROM ValidSales;

SELECT AVG(Revenue) AS AverageOrderValue FROM ValidSales;

SELECT Region, City, COUNT(*) AS OrderCount
FROM ValidSales GROUP BY Region, City ORDER BY Region, City;

SELECT COUNT(*) AS TotalRecords FROM Sales;
SELECT COUNT(*) AS InvalidRecords FROM Sales
WHERE Price IS NULL OR Price < 0 OR Quantity <= 0;
SELECT COUNT(*) AS ValidRecords, SUM(Revenue) AS TotalRevenue
FROM ValidSales;
