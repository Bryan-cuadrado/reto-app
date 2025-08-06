import sqlite3 # cargando el modulo de sqlite

conexion =  sqlite3.connect("reto.db") #creando mi base de daticos ke se llama reto.db

cursor = conexion.cursor() # para ke recuerdes, el cursor es como el lapiz que escribe instrucciones en la base

cursor.execute("""
    
  CREATE TABLE IF NOT EXISTS retos (
     id INTEGER PRIMARY KEY AUTOINCREMENT,   
     titulo TEXT NOT NULL,                  
     descripcion TEXT,                      
     fecha_inicio,                          
     fecha_fin TEXT,
     estado TEXT                            
     )             
         """)

conexion.commit() #guarda los cambios hechos (crear la tabla)
conexion.close() #cierra la conexion con la base de datos ( siempre cerrar tras hacer)
