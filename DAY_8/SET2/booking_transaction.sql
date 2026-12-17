USE master;
GO
IF DB_ID('AirlineBookingDB') IS NULL CREATE DATABASE AirlineBookingDB;
GO
USE AirlineBookingDB;
GO
DROP TABLE IF EXISTS Bookings, Seats, Flights;
CREATE TABLE Flights(FlightID int PRIMARY KEY, FlightName varchar(100));
CREATE TABLE Seats(FlightID int REFERENCES Flights(FlightID),
 SeatNumber varchar(10), Status varchar(20), PRIMARY KEY(FlightID,SeatNumber));
CREATE TABLE Bookings(BookingID int IDENTITY PRIMARY KEY,
 PassengerName varchar(100), FlightID int, SeatNumber varchar(10),
 Fare decimal(10,2) CHECK(Fare>0), BookingDate datetime2 DEFAULT SYSDATETIME(),
 UNIQUE(FlightID,SeatNumber), FOREIGN KEY(FlightID,SeatNumber)
 REFERENCES Seats(FlightID,SeatNumber));
INSERT Flights VALUES(101,'Indigo 6E-101'),(102,'Air India AI-202');
INSERT Seats VALUES(101,'A1','Available'),(101,'A2','Available'),
 (101,'A3','Available'),(101,'A4','Available'),(102,'B1','Available'),(102,'B2','Available');
GO
CREATE OR ALTER PROCEDURE BookSeat @Passenger varchar(100),
 @Flight int,@Seat varchar(10),@Fare decimal(10,2),@Pause bit=0
AS
BEGIN
 SET NOCOUNT ON;
 SET XACT_ABORT ON;
 BEGIN TRY
  BEGIN TRAN;
  IF NOT EXISTS(SELECT 1 FROM Seats WITH(UPDLOCK,HOLDLOCK)
   WHERE FlightID=@Flight AND SeatNumber=@Seat AND Status='Available')
   THROW 50001,'Seat unavailable',1;
  IF @Pause=1 WAITFOR DELAY '00:00:10';
  INSERT Bookings(PassengerName,FlightID,SeatNumber,Fare)
   VALUES(@Passenger,@Flight,@Seat,@Fare);
  UPDATE Seats SET Status='Booked' WHERE FlightID=@Flight AND SeatNumber=@Seat;
  COMMIT;
  SELECT 'Booking successful' AS Result;
 END TRY
 BEGIN CATCH
  IF XACT_STATE()<>0 ROLLBACK;
  SELECT ERROR_MESSAGE() AS Result;
 END CATCH;
END;
GO
EXEC BookSeat 'Abdullah',101,'A1',5000;
EXEC BookSeat 'Meera',101,'A2',5000;
EXEC BookSeat 'Kiran',101,'A3',3500;
SELECT * FROM Bookings ORDER BY BookingID;
-- Task 2: run in two separate windows, before ranking_report.sql if desired.
-- Session A: SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
-- EXEC BookSeat 'Passenger A',101,'A4',4000,1;
-- Session B (during delay): SET TRANSACTION ISOLATION LEVEL READ COMMITTED;
-- EXEC BookSeat 'Passenger B',101,'A4',4000;
-- Repeat with SERIALIZABLE using flight 102 seat B1 in both windows.
-- Expected: A succeeds; B waits, then fails. Both levels are safe here
-- because the procedure explicitly takes update and hold locks.
