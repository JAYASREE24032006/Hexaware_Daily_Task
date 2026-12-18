CREATE DATABASE LearningDB;
GO
USE LearningDB;
GO
CREATE TABLE Learners (
    LearnerID INT PRIMARY KEY,
    LearnerName VARCHAR(100) NOT NULL
);
CREATE TABLE Enrollments (
    LearnerID INT REFERENCES Learners(LearnerID),
    CourseName VARCHAR(100),
    Progress INT NOT NULL CHECK (Progress BETWEEN 0 AND 100),
    PRIMARY KEY (LearnerID, CourseName)
);
DECLARE @i INT = 101;
WHILE @i <= 150
BEGIN
    INSERT INTO Learners VALUES
    (@i, CASE WHEN @i = 101 THEN 'Arun' ELSE CONCAT('Learner ', @i) END);
    INSERT INTO Enrollments VALUES (@i, 'Python', 75);
    SET @i += 1;
END;
GO
CREATE OR ALTER VIEW vw_LearnerProgress AS
SELECT l.LearnerID, l.LearnerName, e.CourseName, e.Progress
FROM Learners l JOIN Enrollments e ON l.LearnerID = e.LearnerID;
GO
