CREATE DATABASE RetailInventoryDB;
GO
USE RetailInventoryDB;
GO
SELECT DB_NAME();
CREATE TABLE Categories (
    category_id INT PRIMARY KEY,
    category_name VARCHAR(100) NOT NULL UNIQUE
);

-- 2. Suppliers
CREATE TABLE Suppliers (
    supplier_id INT PRIMARY KEY,
    supplier_name VARCHAR(100) NOT NULL,
    supplier_phone VARCHAR(15) NOT NULL UNIQUE
);

-- 3. Warehouses
CREATE TABLE Warehouses (
    warehouse_id INT PRIMARY KEY,
    warehouse_name VARCHAR(100) NOT NULL UNIQUE,
    location VARCHAR(100) NOT NULL
);

-- 4. Products
CREATE TABLE Products (
    sku VARCHAR(20) PRIMARY KEY,
    product_name VARCHAR(100) NOT NULL,
    category_id INT NOT NULL,
    supplier_id INT NOT NULL,

    FOREIGN KEY (category_id)
        REFERENCES Categories(category_id),

    FOREIGN KEY (supplier_id)
        REFERENCES Suppliers(supplier_id)
);

-- 5. Inventory
CREATE TABLE Inventory (
    inventory_id INT PRIMARY KEY,
    sku VARCHAR(20) NOT NULL,
    warehouse_id INT NOT NULL,
    quantity INT NOT NULL DEFAULT 0,
    reorder_level INT NOT NULL DEFAULT 10,

    CONSTRAINT chk_quantity CHECK (quantity >= 0),
    CONSTRAINT chk_reorder CHECK (reorder_level >= 0),
    CONSTRAINT uq_sku_warehouse UNIQUE (sku, warehouse_id),

    FOREIGN KEY (sku)
        REFERENCES Products(sku)
        ON DELETE CASCADE,

    FOREIGN KEY (warehouse_id)
        REFERENCES Warehouses(warehouse_id)
);
SELECT name FROM sys.tables;

USE RetailInventoryDB;
GO
