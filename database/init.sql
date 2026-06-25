CREATE DATABASE IF NOT EXISTS company;

USE company;

CREATE TABLE IF NOT EXISTS employees (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100) NOT NULL,
email VARCHAR(100) NOT NULL UNIQUE,
department VARCHAR(100) NOT NULL,
created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO employees(name,email,department)
VALUES
('Joe','[joe@gmail.com](mailto:joe@gmail.com)','IT'),
('Mary','[mary@gmail.com](mailto:mary@gmail.com)','Finance');
