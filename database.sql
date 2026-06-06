DROP DATABASE IF EXISTS taskdb;
CREATE DATABASE taskdb;
USE taskdb;

CREATE TABLE tasks(
    task_id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description VARCHAR(255),
    status VARCHAR(50) DEFAULT 'pending',
    created_date DATE
);

