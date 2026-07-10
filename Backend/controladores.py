from flask import Flask, jsonify, request
from flask_cors import CORS
from ModelUsuario import ModelUsuario
from ModelProducto import ModelProducto

app = Flask(__name__)
app.config['SECRET_KEY'] = '7110c8ae51a4b5af97be6534caeabb9bd3380af90b23a5d1616bf319bc29810da20fe'

CORS(app)

usuario = ModelUsuario()
producto = ModelProducto()



@app.route('/login', methods=['POST'])
def loginusuario():
    data = request.get_json(force=True) or {}
    email = data.get('email')
    password = data.get('password')
    resultado = usuario.verificar_usuario(email, password)
    return jsonify({"mensaje": resultado})

@app.route('/usuario', methods=['GET'])
def listar_Usuarios():
    return jsonify(usuario.obtener_Usuarios())

@app.route('/usuario/<int:id>', methods=['GET'])
def listar_Usuario(id):
    datos_usuario = usuario.obtener_Usuario(id)
    if datos_usuario:
        return jsonify(datos_usuario)
    return jsonify({"error": "USUARIO NO ENCONTRADO"}), 404

@app.route('/nuevo_usuario', methods=['POST'])
def Crear_Usuario():
    data = request.get_json(force=True) or {}
    nombre = data.get('nombre')
    email = data.get('email')
    contrasena = data.get('contrasena')
    usuario.insertar_Usuario(nombre, email, contrasena)
    return jsonify({"mensaje": "USUARIO CREADO EXITOSAMENTE"})

@app.route('/Actualizar_usuario/<int:id>', methods=['PUT'])
def actualizar_Usuario(id):
    data = request.get_json(force=True) or {}
    nombre = data.get('nombre')
    email = data.get('email')
    contrasena = data.get('contrasena')
    
    if nombre is None and email is None and contrasena is None:
        return jsonify({"error": "NO SE PROPORCIONARON DATOS PARA ACTUALIZAR"}), 400

    usuario_Existente = usuario.obtener_Usuario(id)
    if usuario_Existente:
        usuario.actualizar_Usuario(id, nombre, email, contrasena)
        return jsonify({"mensaje": "USUARIO ACTUALIZADO CORRECTAMENTE"})
    else:
        return jsonify({"error": "USUARIO NO EXISTE"}), 404

@app.route('/eliminar_usuario/<int:id>', methods=['DELETE'])
def eliminar_usuario(id):
    if usuario.obtener_Usuario(id):
        usuario.eliminar_usuario(id)
        return jsonify({"mensaje": "USUARIO ELIMINADO CORRECTAMENTE"})
    else:
        return jsonify({"error": "EL USUARIO NO EXISTE"}), 404



@app.route('/producto', methods=['GET'])
def listar_Productos():
    return jsonify(producto.obtener_Productos())

@app.route('/producto/<int:id>', methods=['GET'])
def listar_Producto(id):
    datos_producto = producto.obtener_Producto(id)
    if datos_producto:
        return jsonify(datos_producto)
    return jsonify({"error": "PRODUCTO NO ENCONTRADO"}), 404

@app.route('/nuevo_producto', methods=['POST'])
def Crear_Producto():
    data = request.get_json(force=True) or {}
    nombre = data.get('nombre')
    descripcion = data.get('descripcion')
    precio = data.get('precio')
    stock = data.get('stock')
    producto.insertar_Producto(nombre, descripcion, precio, stock)
    return jsonify({"mensaje": "PRODUCTO CREADO EXITOSAMENTE"})

@app.route('/Actualizar_producto/<int:id>', methods=['PUT'])
def actualizar_Producto(id):
    data = request.get_json(force=True) or {}
    nombre = data.get('nombre')
    descripcion = data.get('descripcion')
    precio = data.get('precio')
    stock = data.get('stock')

    if nombre is None and descripcion is None and precio is None and stock is None:
        return jsonify({"error": "NO SE PROPORCIONARON DATOS PARA ACTUALIZAR"}), 400

    producto_Existente = producto.obtener_Producto(id)
    if producto_Existente:
        producto.actualizar_Producto(id, nombre, descripcion, precio, stock)
        return jsonify({"mensaje": "PRODUCTO ACTUALIZADO CORRECTAMENTE"})
    else:
        return jsonify({"error": "PRODUCTO NO EXISTE"}), 404

@app.route('/eliminar_producto/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    if producto.obtener_Producto(id):
        producto.eliminar_Producto(id)
        return jsonify({"mensaje": "PRODUCTO ELIMINADO CORRECTAMENTE"})
    else:
        return jsonify({"error": "EL PRODUCTO NO EXISTE"}), 404


if __name__ == '__main__':
    app.run(debug=True)