CREATE DATABASE Day10Retail;
GO
USE Day10Retail;
GO
CREATE TABLE product_price (
    product_id int PRIMARY KEY,
    price decimal(10,2) NOT NULL,
    cost decimal(10,2) NOT NULL,
    CHECK (price >= cost AND cost >= 0)
);
CREATE TABLE price_audit (
    audit_id int IDENTITY PRIMARY KEY,
    product_id int, old_price decimal(10,2),
    new_price decimal(10,2), changed_by sysname,
    changed_at datetime2
);
CREATE TABLE rejected_price (
    product_id int, attempted_price decimal(10,2),
    cost decimal(10,2), changed_by sysname,
    changed_at datetime2
);
INSERT product_price VALUES (1,100,70),(2,200,150);
GO
CREATE TRIGGER trg_price_audit ON product_price
AFTER UPDATE AS
BEGIN
    SET NOCOUNT ON;
    INSERT price_audit
    SELECT i.product_id,d.price,i.price,
           ORIGINAL_LOGIN(),SYSUTCDATETIME()
    FROM inserted i JOIN deleted d
        ON i.product_id=d.product_id
    WHERE i.price<>d.price;
END;
GO
CREATE TRIGGER trg_price_guard ON product_price
INSTEAD OF UPDATE AS
BEGIN
    SET NOCOUNT ON;
    IF UPDATE(product_id) OR UPDATE(cost)
        THROW 50001,'Only price updates allowed',1;
    IF EXISTS (SELECT 1 FROM inserted WHERE price<cost)
    BEGIN
        INSERT rejected_price
        SELECT product_id,price,cost,
               ORIGINAL_LOGIN(),SYSUTCDATETIME()
        FROM inserted WHERE price<cost;
        RAISERROR('Price below cost: batch rejected',10,1);
        RETURN;
    END;
    UPDATE p SET price=i.price
    FROM product_price p JOIN inserted i
        ON p.product_id=i.product_id;
END;
GO
CREATE ROLE price_editor;
GRANT SELECT, UPDATE ON product_price TO price_editor;
GRANT SELECT ON price_audit TO price_editor;
DENY INSERT, UPDATE, DELETE ON price_audit TO price_editor;
DENY INSERT, UPDATE, DELETE ON rejected_price TO price_editor;
