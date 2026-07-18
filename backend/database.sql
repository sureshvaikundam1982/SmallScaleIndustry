CREATE DATABASE industry_portal;
USE industry_portal;
CREATE TABLE users(id INT PRIMARY KEY AUTO_INCREMENT,email VARCHAR(100),password VARCHAR(100));
CREATE TABLE products(id INT PRIMARY KEY AUTO_INCREMENT,name VARCHAR(100),price DECIMAL(10,2));
INSERT INTO products(name,price) VALUES('Laptop',50000),('Keyboard',1500);
