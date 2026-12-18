USE Day10Retail;
UPDATE product_price SET price=120 WHERE product_id=1;
UPDATE product_price SET price=price+10;
UPDATE product_price SET price=CASE product_id
    WHEN 1 THEN 60 ELSE 220 END;
SELECT * FROM product_price ORDER BY product_id;
SELECT * FROM price_audit ORDER BY audit_id;
SELECT * FROM rejected_price;
