from ConexionBD import conexionMysql
class ModelUsuario:

    def __init__(self):
        self.mibasededatos = conexionMysql()
        self.conexion = self.mibasededatos.conexion
        self.cursor=self.mibasededatos.cursor

    def obtener_conexion(self):
        return self.mibasededatos
    
    def obtener_Usuario(self, id):
        self.cursor.execute("SELECT * FROM usuario WHERE id = %s",(id,))
        return self.cursor.fetchone()
    
    def obtener_Usuarios (self):
        self.cursor.execute("SELECT * FROM usuario")
        return self.cursor.fetchall()
    
    def insertar_Usuario (self, nombre, email, contrasena):
        val=(nombre,email,contrasena)
        sql="INSERT INTO usuario (nombre, email, contrasena) VALUES (%s, %s,%s)"
        self.cursor.execute(sql,val)
        self.conexion.commit()
    
    def actualizar_Usuario (self,id, nombre, email, contrasena):
        val=(nombre,email,contrasena, id)
        sql="UPDATE  usuario SET nombre= %s, email= %s, contrasena= %s WHERE id= %s"
        self.cursor.execute(sql,val)
        self.conexion.commit()
    
    def eliminar_usuario(self, id):
        val=(id,)
        sql="DELETE FROM usuario WHERE id =%s"
        self.cursor.execute(sql,val)
        self.conexion.commit()

    def cerrar_conexion (self):
        self.cursor.close()
        self.conexion.close()

    def verificar_usuario (self, email, password):
        val = (email, password)
        sql = "SELECT email, contrasena From usuario WHERE email = %s AND contrasena = %s"
        self.cursor.execute(sql,val)

        user = self.cursor.fetchone()
        if user:
                return"index"
        else:
            return "contrasena Incorrecta"


