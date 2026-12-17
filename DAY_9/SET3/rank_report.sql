USE RetailInventoryDB;
GO
-- Task 2: below category average
SELECT ProductID,ProductName,Category,Stock FROM Products P
WHERE Stock < (SELECT AVG(CAST(Stock AS decimal(10,2))) FROM Products P2
 WHERE P2.Category=P.Category) ORDER BY ProductID;
-- Task 3: top three by units sold
WITH ProductSales AS (
 SELECT P.ProductID,P.ProductName,P.Category,
 SUM(CASE WHEN O.OrderStatus='Placed' THEN OL.Quantity ELSE 0 END) AS TotalSales
 FROM Products P LEFT JOIN OrderLines OL ON P.ProductID=OL.ProductID
 LEFT JOIN Orders O ON O.OrderID=OL.OrderID
 GROUP BY P.ProductID,P.ProductName,P.Category
), Ranked AS (
 SELECT *,ROW_NUMBER() OVER(PARTITION BY Category
 ORDER BY TotalSales DESC,ProductID) AS SalesRank FROM ProductSales
)
SELECT * FROM Ranked WHERE SalesRank<=3 ORDER BY Category,SalesRank;
-- Task 4: monthly revenue comparison (observed months)
WITH MonthlySales AS (
 SELECT OL.ProductID,CONVERT(char(7),O.OrderDate,120) AS SalesMonth,
 SUM(OL.Quantity*OL.UnitPrice) AS Revenue
 FROM OrderLines OL JOIN Orders O ON O.OrderID=OL.OrderID
 WHERE O.OrderStatus='Placed'
 GROUP BY OL.ProductID,CONVERT(char(7),O.OrderDate,120)
), Comparison AS (
 SELECT *,LAG(Revenue) OVER(PARTITION BY ProductID ORDER BY SalesMonth) AS PreviousRevenue,
 LEAD(Revenue) OVER(PARTITION BY ProductID ORDER BY SalesMonth) AS NextRevenue
 FROM MonthlySales
)
SELECT *,Revenue-PreviousRevenue AS SalesChange FROM Comparison ORDER BY ProductID,SalesMonth;
