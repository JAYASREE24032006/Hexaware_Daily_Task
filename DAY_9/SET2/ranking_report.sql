USE AirlineBookingDB;
GO
-- Task 3: fare ranking
SELECT FlightID,PassengerName,Fare,
 RANK() OVER(PARTITION BY FlightID ORDER BY Fare DESC) AS FareRank,
 DENSE_RANK() OVER(PARTITION BY FlightID ORDER BY Fare DESC) AS DenseFareRank
FROM Bookings ORDER BY FlightID,Fare DESC,BookingID;
-- Task 4: CTE and running revenue
WITH FlightRevenue AS (
 SELECT FlightID,BookingID,PassengerName,Fare,
 RANK() OVER(PARTITION BY FlightID ORDER BY Fare DESC) AS FareRank,
 DENSE_RANK() OVER(PARTITION BY FlightID ORDER BY Fare DESC) AS DenseFareRank,
 SUM(Fare) OVER(PARTITION BY FlightID ORDER BY BookingDate,BookingID
 ROWS UNBOUNDED PRECEDING) AS RunningRevenue
 FROM Bookings
)
SELECT * FROM FlightRevenue ORDER BY FlightID,BookingID;
