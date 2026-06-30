import sqlite3

#paso 1 para abrir la conexion
con = sqlite3.connect("libreria.db")

#paso 2 para crear la "llamada"
cur = con.cursor()

sql = "select * from categorias"
respuesta = cur.execute(sql)

#mostrar los datos
for fila in respuesta:
    print(fila)

#paso 3 para cerrar la conexion
con.close()