CREATE TABLE dim_customers (
    customer_id INT PRIMARY KEY,
    signup_date DATE,
    channel TEXT,
    country TEXT
);

CREATE TABLE dim_date (
    date_id DATE PRIMARY KEY,
    year INT,
    month INT
);

CREATE TABLE fact_transactions (
    transaction_id INT PRIMARY KEY,
    customer_id INT,
    transaction_date DATE,
    revenue NUMERIC,
    FOREIGN KEY (customer_id) REFERENCES dim_customers(customer_id)
);
