-- Create a schema first (a namespace in Polaris).
CREATE SCHEMA db;
-- Activate the schema
USE db;
-- Crete the simple table
CREATE TABLE customers (
  customer_id BIGINT,
  first_name VARCHAR,
  last_name VARCHAR,
  email VARCHAR
);
-- Insert data into table
INSERT INTO customers (customer_id, first_name, last_name, email) 
VALUES (1, 'Rey', 'Skywalker', 'rey@rebelscum.org'),
       (2, 'Hermione', 'Granger', 'hermione@hogwarts.edu'),
       (3, 'Tony', 'Stark', 'tony@starkindustries.com');
-- Query the data in table
SELECT * FROM customers;