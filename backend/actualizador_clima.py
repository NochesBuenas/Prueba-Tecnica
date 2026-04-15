import requests
import pymysql
import time

API_KEY = "ad33a9eb11d00b36b7f95077d3fb9e5f"  
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Callese_123',
    'database': 'prueba_tecnica',
    'cursorclass': pymysql.cursors.DictCursor
}

def obtener_clima(nombre_ciudad):
    url = f"https://api.openweathermap.org/data/2.5/weather?q={nombre_ciudad}&appid={API_KEY}&units=metric&lang=es"
    try:
        response = requests.get(url)
        if response.status_code == 200:
            data = response.json()
            return {
                "temp": data["main"]["temp"],
                "desc": data["weather"][0]["description"]
            }
        return None
    except:
        return None

def actualizar_base_de_datos():
    conexion = pymysql.connect(**DB_CONFIG)
    try:
        with conexion.cursor() as cursor:
            cursor.execute("SELECT id, nombre FROM ciudades")
            ciudades = cursor.fetchall()

            for ciudad in ciudades:
                print(f"Buscando clima para: {ciudad['nombre']}...")
                clima = obtener_clima(ciudad['nombre'])
                
                if clima:
                    sql = """UPDATE ciudades 
                             SET temperatura = %s, descripcion = %s 
                             WHERE id = %s"""
                    cursor.execute(sql, (clima['temp'], clima['desc'], ciudad['id']))
                    print(f" -> Actualizado: {clima['temp']}°C")
            
            conexion.commit()
    finally:
        conexion.close()

if __name__ == "__main__":
    actualizar_base_de_datos()