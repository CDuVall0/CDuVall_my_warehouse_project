-- Create the products table for the warehouse inventory system
CREATE TABLE IF NOT EXISTS products (

    -- SKU is the unique identifier for each product
    sku VARCHAR(100) PRIMARY KEY,

    --Avoids product name being empty
    name VARCHAR(100) NOT NULL,

    --Price can be stored up in dollar amounts up to 2 decimal places
    --CHECK prevents negative prices
    price NUMERIC(10, 2) CHECK (price >= 0),

    --Integer default 0 allows stock quntity to start at 0 if not specified
    stock_quantity INTEGER DEFAULT 0 CHECK (stock_quantity >= 0)
);

-- Preload the warehouse with starting inventory
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0001', 'Glamour Lipstick', 15.00, 25);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0002', 'Eyeliner', 12.99, 30);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0003', 'Concealer', 17.50, 15);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0004', 'Foundation Palette', 45.99, 40);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0005', 'Lip Glass', 20.00, 6);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0006', 'Bold Mascara', 21.65, 20);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0007', 'Blooming Blush Palette', 30.00, 10);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0008', 'Highlighter', 25.50, 5);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0009', 'Blotting Sheets', 7.99, 12);
INSERT INTO products (sku, name, price, stock_quantity)
VALUES ('SKU0010', 'Setting Spray', 19.99, 8);