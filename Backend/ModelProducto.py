from ConexionBD import conexionMysql

class ModelProducto:

    def __init__(self):
        self.mibasededatos = conexionMysql()
        self.conexion = self.mibasededatos.conexion
        self.cursor = self.mibasededatos.cursor

    def obtener_conexion(self):
        return self.mibasededatos
    
    def obtener_Producto(self, id):
        self.cursor.execute("SELECT * FROM producto WHERE id = %s", (id,))
        return self.cursor.fetchone()
    
    def obtener_Productos(self):
        self.cursor.execute("SELECT * FROM producto")
        return self.cursor.fetchall()
    
    def insertar_Producto(self, nombre, descripcion, precio, stock):
        val = (nombre, descripcion, precio, stock)
        sql = "INSERT INTO producto (nombre, descripcion, precio, stock) VALUES (%s, %s, %s, %s)"
        self.cursor.execute(sql, val)
        self.conexion.commit()
    
    def actualizar_Producto(self, id, nombre, descripcion, precio, stock):
        val = (nombre, descripcion, precio, stock, id)
        sql = "UPDATE producto SET nombre = %s, descripcion = %s, precio = %s, stock = %s WHERE id = %s"
        self.cursor.execute(sql, val)
        self.conexion.commit()
    
    def eliminar_Producto(self, id):
        val = (id,)
        sql = "DELETE FROM producto WHERE id = %s"
        self.cursor.execute(sql, val)
        self.conexion.commit()

    def cerrar_conexion(self):
        self.cursor.close()
        self.conexion.close()