import mysql.connector
from mysql.connector import Error

class conexionMysql:
    def __init__(self):
        self.conexion = None
        self.cursor = None
        try:
            self.mibasededatos = mysql.connector.connect(
                host="localhost",
                port="3306",
                user="root",
                password="",
                database="api",
                autocommit=True
            )
            self.conexion = self.mibasededatos
            self.cursor = self.conexion.cursor()
            if self.mibasededatos.is_connected():
                db_info = self.mibasededatos.get_server_info()
                print("conectado a mysql, version", db_info)
        except Error as e:
            print(f"error al conectar a mysql, version: {e}")

    def cerrar_conexion(self):
        if self.mibasededatos.is_connected():
            self.cursor.close()
            self.conexion.close()
            print("conexion cerrada correctamente")

if __name__=="__main__":
    conexion=conexionMysql()
    conexion.cerrar_conexion()


