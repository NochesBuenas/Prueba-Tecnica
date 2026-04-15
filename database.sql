-- Estructura de la base de datos para la prueba tecnica
CREATE DATABASE IF NOT EXISTS prueba_tecnica;
USE prueba_tecnica;

CREATE TABLE IF NOT EXISTS ciudades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    pais VARCHAR(10),
    temperatura FLOAT,
    descripcion VARCHAR(255),
    ultima_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- Datos iniciales de prueba
INSERT INTO ciudades (nombre, pais, descripcion) 
VALUES ('Medellin', 'CO', 'Ciudad base');