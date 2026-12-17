# Set 2 – Bank Branch Accounts and Customer Activity

Prepared by: Jayasree R

## Normalisation and keys
1NF: atomic customer/account/transaction fields. 2NF: separate Customer and Account, with Customer_Account for joint ownership. 3NF: separate Account_Type, Branch, Relationship_Manager and Account_Activity. Candidate keys are the primary identifiers, Account_Type name and the Customer_Account pair; the latter is a composite key. Under the stated dependencies each determinant is a candidate key in its relation (BCNF).

## Constraints and referential actions
Account number is an IDENTITY primary key, hence unique. Savings balances must be non-negative; type ID 1 is reserved for Savings in this exercise. Current accounts may be negative. Customer/account link and activity rows cascade on parent deletion; branch and account type deletion is restricted while referenced. Manager deletion sets the branch manager to NULL. SQL Server uses NO ACTION for restriction.

## DROP, TRUNCATE and DELETE
Expected SQL Server behavior: DELETE removes selected rows, preserves identity counter and can roll back. TRUNCATE removes all rows, resets identity and can roll back inside a transaction. DROP removes the table and can also roll back inside a transaction. The test script demonstrates each with SELECT and identity checks.

## Retrieval and MongoDB
The last completed quarter relative to the assignment date (14 October 2026) is July–September 2026. With balance above 20000, expected accounts are 1, 2, 3 and 5 after the update. Activity logs are append-heavy, flexible event documents; a capped collection bounds storage by automatically removing oldest records. Twenty documents are inserted; customer 1 has five login events.

## ER diagram
![ER diagram](ER_Diagram.png)

Run schema.sql then seed_data.sql in SQL Server on a fresh database. Run collections.js in mongosh on a fresh collection. Results described are expected, not execution logs.
