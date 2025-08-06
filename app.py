from flask import Flask, redirect, render_template, request
import sqlite3

app = Flask(__name__) #eto e pa crear la app


#FUNCIONES

#Esta es una funcion auxiliar, que se conecta a la base de datos y devuelve la lista de retos
def obtener_retos():
    conexion = sqlite3.connect("reto.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM retos")
    retos = cursor.fetchall()
    conexion.close()
    return retos

def insertar_reto(titulo, descripcion, fecha_inicio, fecha_fin, estado):
    conexion = sqlite3.connect("reto.db")
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO retos (titulo, descripcion, fecha_inicio, fecha_fin, estado)
        VALUES (?, ?, ?, ?, ?)
    """, (titulo, descripcion, fecha_inicio, fecha_fin, estado))
    conexion.commit()
    conexion.close() 
    
def obtener_reto_por_id(id):
    conexion= sqlite3.connect("reto.db")
    cursor = conexion.cursor()
    cursor.execute("SELECT * FROM retos WHERE id = ?",(id,))
    reto = cursor.fetchone()
    conexion.close()
    return reto
    
         
# RUTAS
@app.route("/")
def home():
    retos = obtener_retos()
    return render_template("home.html", retos=retos)


#Esto crea el formulario y le dice a Flask: “Voy a enviarte datos que quiero guardar”

@app.route("/nuevo", methods=["GET", "POST"])
def nuevo():
    if request.method == "POST":
        titulo = request.form["titulo"]
        descripcion = request.form["descripcion"]
        fecha_inicio = request.form["fecha_inicio"]
        fecha_fin = request.form["fecha_fin"]
        estado = request.form["estado"]

        insertar_reto(titulo, descripcion, fecha_inicio, fecha_fin, estado)
        return redirect("/")  # después de guardar, vuelve a la página principal

    return render_template("nuevo.html")  # si es GET, muestra el formulario

@app.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    reto = obtener_reto_por_id(id)
    if request.method == "POST":
        titulo = request.form["titulo"]
        descripcion = request.form["descripcion"]
        fecha_inicio = request.form["fecha_inicio"]
        fecha_fin = request.form["fecha_fin"]
        estado = request.form["estado"]

        conexion = sqlite3.connect("reto.db")
        cursor = conexion.cursor()
        cursor.execute("""
            UPDATE retos
            SET titulo = ?, descripcion = ?, fecha_inicio = ?, fecha_fin = ?, estado = ?
            WHERE id = ?
        """, (titulo, descripcion, fecha_inicio, fecha_fin, estado, id))
        conexion.commit()
        conexion.close()

        return redirect("/")
    return render_template("editar.html", reto=reto)


@app.route("/eliminar/<int:id>", methods=["POST"])
def eliminar(id):
    conexion = sqlite3.connect("reto.db")
    cursor = conexion.cursor()
    cursor.execute("DELETE FROM retos WHERE id = ?", (id,))
    conexion.commit()
    conexion.close()
    return redirect("/")






if __name__ == "__main__":
    app.run(debug=True) #eto se encarga de poner en marcha el servidor web, ademas el debug es pa que Flask me muestre errores si algo falla



