CREATE TABLE demo_orders (
    order_id INT PRIMARY KEY,
    ordered_on DATE NOT NULL,
    customer VARCHAR(50) NOT NULL,
    category VARCHAR(50) NOT NULL,
    quantity INT NOT NULL CHECK (quantity > 0),
    price_inr INT NOT NULL CHECK (price_inr >= 0),
    status ENUM('paid','cancelled','refunded') NOT NULL
)
