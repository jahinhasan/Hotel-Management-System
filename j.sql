CREATE DATABASE jj;
USE jj;

CREATE TABLE register (
    id INT AUTO_INCREMENT PRIMARY KEY,
    email VARCHAR(100),
    password VARCHAR(100),
    securityQ VARCHAR(100),
    securityA VARCHAR(100)
);

SELECT * FROM register;
