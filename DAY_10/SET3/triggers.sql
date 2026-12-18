CREATE DATABASE Day10Hospital;
GO
USE Day10Hospital;
GO
CREATE TABLE wards (
    ward_id int PRIMARY KEY,
    capacity int NOT NULL CHECK(capacity>=0),
    occupied int NOT NULL DEFAULT 0,
    CHECK(occupied>=0 AND occupied<=capacity)
);
CREATE TABLE admissions (
    admission_id int PRIMARY KEY,
    ward_id int NOT NULL REFERENCES wards(ward_id),
    patient_name varchar(60) NOT NULL
);
CREATE TABLE admission_audit (
    audit_id int IDENTITY PRIMARY KEY,
    admission_id int, action_type varchar(10),
    old_ward int, new_ward int,
    old_patient varchar(60), new_patient varchar(60),
    changed_by sysname, changed_at datetime2
);
INSERT wards(ward_id,capacity) VALUES (1,2),(2,3);
GO
CREATE TRIGGER trg_capacity ON admissions
AFTER INSERT, UPDATE, DELETE AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @delta TABLE (ward_id int PRIMARY KEY, n int);
    INSERT @delta
    SELECT ward_id,SUM(n) FROM (
        SELECT ward_id,1 AS n FROM inserted
        UNION ALL
        SELECT ward_id,-1 FROM deleted
    ) x GROUP BY ward_id HAVING SUM(n)<>0;
    DECLARE @expected int=(SELECT COUNT(*) FROM @delta);
    UPDATE w WITH (UPDLOCK,HOLDLOCK)
    SET occupied=w.occupied+d.n
    FROM wards w JOIN @delta d ON w.ward_id=d.ward_id
    WHERE w.occupied+d.n BETWEEN 0 AND w.capacity;
    IF @@ROWCOUNT<>@expected
        THROW 50004,'Ward capacity exceeded or invalid count',1;
END;
GO
CREATE TRIGGER trg_admission_audit ON admissions
AFTER INSERT, UPDATE, DELETE AS
BEGIN
    SET NOCOUNT ON;
    INSERT admission_audit
    SELECT COALESCE(i.admission_id,d.admission_id),
        CASE WHEN d.admission_id IS NULL THEN 'INSERT'
             WHEN i.admission_id IS NULL THEN 'DELETE'
             ELSE 'UPDATE' END,
        d.ward_id,i.ward_id,d.patient_name,i.patient_name,
        ORIGINAL_LOGIN(),SYSUTCDATETIME()
    FROM inserted i FULL JOIN deleted d
        ON i.admission_id=d.admission_id;
END;
GO
CREATE ROLE admission_editor;
GRANT SELECT, INSERT, UPDATE, DELETE
    ON admissions TO admission_editor;
GRANT SELECT ON wards TO admission_editor;
DENY INSERT, UPDATE, DELETE ON wards TO admission_editor;
DENY INSERT, UPDATE, DELETE ON admission_audit TO admission_editor;
