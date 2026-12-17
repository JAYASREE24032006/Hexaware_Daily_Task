USE BankTransferDB;
GO
DECLARE @OpeningBalance decimal(15,2)=10000;
WITH MonthlyTransactions AS (
 SELECT *, CASE WHEN Direction='DEBIT' THEN -Amount
 ELSE Amount END AS SignedAmount
 FROM Transactions WHERE AccountID=1
 AND TransactionDate >= '20261101' AND TransactionDate < '20261201'
), RunningStatement AS (
 SELECT *, ROW_NUMBER() OVER(ORDER BY TransactionDate,TransactionID) AS RowNo,
 @OpeningBalance + SUM(SignedAmount) OVER(
 ORDER BY TransactionDate,TransactionID ROWS UNBOUNDED PRECEDING) AS CurrentBalance
 FROM MonthlyTransactions
)
SELECT TransactionID, RowNo, Direction, Amount,
 LAG(CurrentBalance,1,@OpeningBalance) OVER(
 ORDER BY TransactionDate,TransactionID) AS PreviousBalance, CurrentBalance
FROM RunningStatement ORDER BY RowNo;
