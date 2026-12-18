USE Day10Hospital;
INSERT admissions VALUES (1,1,'Patient A');
BEGIN TRY
    INSERT admissions VALUES (2,1,'Patient B'),
        (3,1,'Patient C'),(4,2,'Patient D');
END TRY
BEGIN CATCH
    SELECT ERROR_MESSAGE() AS Result;
END CATCH;
SELECT * FROM wards ORDER BY ward_id;
SELECT * FROM admissions ORDER BY admission_id;
INSERT admissions VALUES (2,1,'Patient B');
UPDATE admissions SET ward_id=2 WHERE admission_id=2;
DELETE admissions WHERE admission_id=1;
SELECT * FROM wards ORDER BY ward_id;
SELECT * FROM admission_audit ORDER BY audit_id;
