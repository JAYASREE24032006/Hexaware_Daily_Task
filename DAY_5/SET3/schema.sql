CREATE DATABASE HospitalDB;
GO
USE HospitalDB;
GO


-- 2. CREATE TABLES (3NF)


-- PATIENT TABLE
CREATE TABLE patients (
    patient_id INT PRIMARY KEY,
    patient_name VARCHAR(100) NOT NULL,
    age INT,
    gender VARCHAR(10),
    address VARCHAR(255),
    phone VARCHAR(15),
    email VARCHAR(100),
    CONSTRAINT uq_patient_email UNIQUE (email)
);

-- DEPARTMENT TABLE
CREATE TABLE departments (
    department_id INT PRIMARY KEY,
    department_name VARCHAR(100) NOT NULL UNIQUE
);

-- DOCTOR TABLE
CREATE TABLE doctors (
    doctor_id INT PRIMARY KEY,
    doctor_name VARCHAR(100) NOT NULL,
    specialization VARCHAR(100),
    department_id INT,
    FOREIGN KEY (department_id)
    REFERENCES departments(department_id)
);

-- VISIT TABLE
CREATE TABLE visits (
    visit_id INT PRIMARY KEY,
    patient_id INT NOT NULL,
    doctor_id INT NOT NULL,
    visit_date DATE NOT NULL,
    diagnosis VARCHAR(255),
    prescription TEXT,
    status VARCHAR(20) DEFAULT 'Open',

    FOREIGN KEY (patient_id)
    REFERENCES patients(patient_id),

    FOREIGN KEY (doctor_id)
    REFERENCES doctors(doctor_id),

    CONSTRAINT chk_visit_date
    CHECK (visit_date BETWEEN '2000-01-01' AND '2099-12-31')
);

-- BILLING TABLE
CREATE TABLE billing (
    bill_id INT PRIMARY KEY,
    visit_id INT NOT NULL UNIQUE,
    bill_amount DECIMAL(10,2) NOT NULL,
    payment_status VARCHAR(20) DEFAULT 'Pending',

    FOREIGN KEY (visit_id)
    REFERENCES visits(visit_id),

    CONSTRAINT chk_bill_amount
    CHECK (bill_amount >= 0)
);


-- 3. ALTER TABLE OPERATIONS


-- ADD INSURANCE ID
ALTER TABLE patients
ADD insurance_id VARCHAR(30);
GO

-- RENAME TABLE
EXEC sp_rename 'departments', 'hospital_departments';
GO

-- DROP A CONSTRAINT
ALTER TABLE patients
DROP CONSTRAINT uq_patient_email;
GO

-- DISPLAY TABLES
SELECT name FROM sys.tables;


-- 4. INSERT SAMPLE DATA


-- DEPARTMENTS
