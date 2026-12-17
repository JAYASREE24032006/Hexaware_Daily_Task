# Set 3 – Hospital Patient Records and Clinical Notes

Prepared by: Jayasree R

## Normalisation steps
1NF: one visit per row with atomic patient, doctor and billing values. 2NF: separate patient and doctor details from visit data. 3NF: move department details out of Doctor and billing details into Billing. Patient and Doctor link to Visit; Billing has a unique visit ID.

## Three assumptions
1. Each visit belongs to one patient and one doctor. 2. Each doctor belongs to at most one department in this sample. 3. Each visit has at most one bill; clinical notes may vary in structure and are stored separately in MongoDB.

## DDL and ALTER effects
Visit date is restricted to 2000–2099, bill amount cannot be negative and visit status defaults to Open. ALTER adds nullable insurance_id, sp_rename renames departments to hospital_departments while preserving foreign key references, and DROP CONSTRAINT removes email uniqueness.

## DML and clinical notes
Expected results: patient 1 address changes and visit 201 becomes Completed; temporary patient 6 is removed. November query returns five visits; Cardio query returns doctor 101. MongoDB validates patient_id, visit_date and diagnosis, while clinical_note accepts different nested object structures. Two notes are inserted and queried by diagnosis.

## ER diagram
![ER diagram](ER_Diagram.png)

Run schema.sql then seed_data.sql in SQL Server on a fresh database. Run collections.js in mongosh on a fresh collection. Results described are expected, not execution logs.
