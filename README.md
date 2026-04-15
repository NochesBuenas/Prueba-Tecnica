Prueba Tecnica: Sistema de Monitoreo de Clima
Descripcion
Aplicacion web para visualizar el clima de distintas ciudades en tiempo real. El sistema utiliza un script independiente para actualizar una base de datos MySQL con datos de OpenWeatherMap, un backend en FastAPI para servir los datos y un frontend en Angular para la visualizacion.

Componentes del Proyecto
Backend: API REST construida con FastAPI.

Frontend: Aplicacion SPA desarrollada en Angular.

Base de Datos: MySQL para el almacenamiento persistente.

Actualizador: Script de Python que consume la API de OpenWeather.

Requisitos Previos
Python 3.10 o superior

Node.js y Angular CLI

MySQL Server

Instalacion y Ejecucion
1. Base de Datos
Crear una base de datos llamada prueba_tecnica y ejecutar la siguiente tabla:

SQL
CREATE TABLE ciudades (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nombre VARCHAR(100),
    pais VARCHAR(10),
    temperatura FLOAT,
    descripcion VARCHAR(255),
    ultima_actualizacion TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);
2. Backend (Python)
Instalar dependencias y ejecutar el servidor:

Bash
pip install -r requirements.txt
uvicorn main:app --reload
3. Actualizador de Clima
Ejecutar el script para obtener datos reales de la API:

Bash
python actualizador_clima.py
4. Frontend (Angular)
Instalar dependencias y arrancar el proyecto:

Bash
cd clima-frontend
npm install
ng serve
Notas de Configuracion
La API Key de OpenWeather se encuentra configurada en actualizador_clima.py.

El frontend consulta el endpoint local http://127.0.0.1:8000/ciudades.