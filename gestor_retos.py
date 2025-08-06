import sqlite3

# conectamos a nuestra base de datos

conexion = sqlite3.connect("reto.db")
cursor = conexion.cursor()

# con esto insertamos un reto

titulo = "Leer 5 libros"
descripcion = "Quiero leer 5 libros durante vacaciones"
fecha_inicio = "2025-07-31"
fecha_fin = "2025-08-20"
estado = "Activo"

# A continuacion, estamos insertando los datos del reto, 
# se usa ? para evitar errores de inyeccion de code, los valores reales se pasan en la tupla (titulo,descripcion)
cursor.execute("""
  INSERT INTO retos(titulo, descripcion, fecha_inicio, fecha_fin, estado)             
  VALUES(?,?,?,?,?)
  """,(titulo, descripcion, fecha_inicio,fecha_fin, estado ))       

conexion.commit() 
print("reto insertado correctamente")    

#para leer los retos
cursor.execute("SELECT * FROM retos") # Lee los retos de la base de datos
retos = cursor.fetchall() # "EL fetchall" se encarga de traer todos estos retos como una lista de tuplas, cada tupla es un reto


# Aca recorremos los retos y mostramos el (reto 0) que esel ID, el (reto 1) que es el titulo, y el (reto 5) que es el estado
print("\n📋 Lista de retos:")
for reto in retos:
    print(f"- [{reto[0]}] {reto[1]} ({reto[5]})") # id, titulo, estado
    
    
    conexion.close()
               
               
               