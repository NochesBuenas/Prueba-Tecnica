from fastapi import FastAPI, HTTPException 
#HTTPException para manejar errores en las rutas
from pydantic import BaseModel 
#Pydantic libreria que valida los datos, y BaseModel es la clase padre para crear nuestros modelos de datos. Es decir, define la estructura de los datos que esperamos recibir o enviar a través de la API.
from typing import List, Optional 
#List para definir listas de objetos, Optional para indicar que un campo es opcional (puede ser None)
import pymysql
#El traductor de Python para MySQL, nos permite conectar y ejecutar consultas en la base de datos MySQL desde nuestro código Python.
from fastapi.middleware.cors import CORSMiddleware
#Middleware para manejar CORS (Cross-Origin Resource Sharing), que es necesario para permitir que el frontend (Angular) acceda a esta API sin problemas de seguridad.

app = FastAPI(title="EcoWeather API")

# --- Configuración del CORS ---
# Esto permite que Angular (frontend) acceda a esta API sin bloqueos de seguridad.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#Conexión base de datos
def get_db_connection():
    return pymysql.connect(
        host='localhost',
        user='root',
        password='Callese_123',
        database='prueba_tecnica',
        cursorclass=pymysql.cursors.DictCursor 
        #DictCursor hace que los resultados de las consultas se devuelvan como diccionarios en lugar de tuplas, lo que facilita el acceso a los datos por nombre de columna.
    )

# --- ESQUEMAS DE DATOS (Pydantic) ---
# Define qué datos esperamos recibir desde Angular

class CiudadBase(BaseModel): #Ciudad
    #CiudadBase es un modelo de datos que define los campos básicos para una ciudad. Este modelo se utiliza para validar los datos que se reciben al crear o actualizar una ciudad a través de la API. Contiene los siguientes campos:
    nombre: str
    pais: str
    descripcion: Optional[str] = None

class CiudadResponse(CiudadBase):
    #CiudadResponse es un modelo de datos que hereda de CiudadBase y agrega campos adicionales que se incluyen en la respuesta cuando se consulta una ciudad. Este modelo se utiliza para estructurar los datos que se envían de vuelta al cliente (Angular) después de realizar operaciones como listar ciudades o agregar una nueva ciudad. Contiene los siguientes campos:
    id: int
    temperatura: Optional[float] = None
    ultima_actualizacion: Optional[object] = None

# --- RUTAS CRUD ---

@app.get("/ciudades", response_model=List[CiudadResponse]) 
#response_model=List[CiudadResponse] indica que la respuesta de esta ruta será una lista de objetos CiudadResponse, lo que ayuda a FastAPI a validar y documentar correctamente la respuesta de la API.
def listar_ciudades():
    """Trae todas las ciudades de la base de datos."""
    #Las tres comillas """ indican que el texto dentro de ellas es un comentario de varias líneas, que en este caso se utiliza para describir lo que hace la función listar_ciudades. Es una buena práctica incluir docstrings (comentarios de documentación) para explicar el propósito y funcionamiento de las funciones en el código.
    db = get_db_connection()
    try:
        with db.cursor() as cursor:
            #cursor es un objeto que se utiliza para ejecutar consultas SQL en la base de datos. El bloque with asegura que el cursor se cierre automáticamente después de su uso, incluso si ocurre un error durante la ejecución de la consulta.
            cursor.execute("SELECT * FROM ciudades")
            return cursor.fetchall()
            #cursor.fetchall() obtiene todos los resultados de la consulta SQL y los devuelve como una lista de diccionarios (gracias a DictCursor), que luego se envían como respuesta a la solicitud GET en la ruta "/ciudades".
    finally:
        db.close()

@app.post("/ciudades")
#El @ es un decorador que indica que esta función es una ruta de la API que responde a solicitudes POST en la URL "/ciudades". Esto significa que cuando el frontend (Angular) envíe una solicitud POST a esta URL con los datos de una nueva ciudad, esta función se ejecutará para procesar esa solicitud.
def agregar_ciudades(ciudad: CiudadBase):
    #ciudad: CiudadBase indica que esta ruta espera recibir un objeto JSON que se ajusta al modelo CiudadBase, lo que permite a FastAPI validar automáticamente los datos entrantes y asegurarse de que contienen los campos necesarios (nombre, pais, descripcion).
    """Guarda una nueva ciudad (La temperatura iniciará en NULL hasta que el script la llene)"""
    db = get_db_connection()
    try:
        with db.cursor() as cursor:
            sql = "INSERT INTO ciudades (nombre, pais, descripcion) VALUES (%s, %s, %s)"
            #El %s es un marcador de posición que se utiliza para insertar valores de manera segura en la consulta SQL, evitando problemas de inyección SQL. Los valores reales se pasan como una tupla en el segundo argumento de cursor.execute().
            cursor.execute(sql, (ciudad.nombre, ciudad.pais, ciudad.descripcion))
            #cursor.execute() ejecuta la consulta SQL para insertar una nueva ciudad en la base de datos, utilizando los valores proporcionados en el objeto ciudad que se recibe como argumento en la función.
        db.commit()
        #db.commit() guarda los cambios realizados en la base de datos después de ejecutar la consulta de inserción. Esto es necesario para que la nueva ciudad se registre permanentemente en la base de datos.
        return {"mensaje": "Ciudad registrada con éxito"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    finally:
        db.close()
    
@app.delete("/ciudades/{ciudad_id}")
def eliminar_ciudad(ciudad_id: int):
    """Borra una ciudad por su ID"""
    db = get_db_connection()
    try:
        with db.cursor() as cursor:
            cursor.execute("DELETE FROM ciudades WHERE id = %s", (ciudad_id,))
        db.commit()
        return {"mensaje": "Ciudad eliminada"}
    finally:
        db.close()