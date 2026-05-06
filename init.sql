CREATE TABLE products (
    sku VARCHAR(100) PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price NUMERIC(10, 2) CHECK (price >= 0),
    stock_quantity INTEGER DEFAULT 0 CHECK (stock_quantity >= 0)
);

INSERT INTO products (sku, name, price, stock_quantity)
VALUES
('SKU0001', 'Glamour Lipstick', 15.00, 10),
('SKU0002',)