# Set 1 – Retail Inventory and Product Reviews

Prepared by: Jayasree R

## Normalisation and anomalies
Original key: (SKU, warehouse). Insert anomaly: a supplier cannot be recorded without stock. Update anomaly: supplier phone is repeated. Delete anomaly: removing the last stock row can lose product or supplier details. 1NF: keep one atomic stock record per SKU and warehouse. 2NF: separate Products and Warehouses from Inventory. 3NF: move category and supplier details into their own tables. Inventory has a unique SKU/warehouse pair.

## SQL constraints and expected results
Each of the five tables starts with 10 rows. Four isolated inserts demonstrate duplicate primary key, missing foreign key, negative quantity and mandatory NULL. The negative quantity test uses a new SKU/warehouse pair to isolate CHECK. Supplier 1 phone changes to 9123456780. Deleting P110 removes its inventory through CASCADE; category, supplier and warehouse remain.

## MongoDB choice
Product reviews: flexible text and metadata fit documents. Search activity: append-oriented events can have varying attributes. The reviews collection validates required fields and ratings 1–5. Ten reviews are inserted; Arun is updated and Manoj is deleted, leaving nine documents.

## ER diagram
![ER diagram](ER_Diagram.png)

Run schema.sql then seed_data.sql in SQL Server on a fresh database. Run collections.js in mongosh on a fresh collection. Results described are expected, not execution logs.

## SQL Server and MongoDB comparison
| Operation | SQL Server | MongoDB |
|---|---|---|
| Create | CREATE TABLE | createCollection |
| Insert | INSERT | insertMany |
| Read | SELECT | find |
| Update | UPDATE WHERE | updateOne |
| Delete | DELETE WHERE | deleteOne |
