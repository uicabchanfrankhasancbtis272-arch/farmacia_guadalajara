from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from pymongo import MongoClient
from flask_bcrypt import Bcrypt
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
import datetime
import os
from bson import ObjectId

app = Flask(__name__)
app.secret_key = 'farmacia-guadalajara-secret-key-2024'

# Configuración MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client.farmacia_guadalajara

# Configuración Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

bcrypt = Bcrypt(app)

# Modelo Usuario
class User(UserMixin):
    def __init__(self, user_data):
        self.id = str(user_data['_id'])
        self.email = user_data['email']
        self.nombre = user_data['nombre']
        self.telefono = user_data.get('telefono', '')
        self.direccion = user_data.get('direccion', {})

@login_manager.user_loader
def load_user(user_id):
    user_data = db.usuarios.find_one({'_id': ObjectId(user_id)})
    return User(user_data) if user_data else None

# Rutas de Autenticación
@app.route('/registro', methods=['GET', 'POST'])
def registro():
    if request.method == 'POST':
        usuario = {
            "nombre": request.form['nombre'],
            "email": request.form['email'],
            "password": bcrypt.generate_password_hash(request.form['password']).decode('utf-8'),
            "telefono": request.form['telefono'],
            "direccion": {
                "calle": request.form['calle'],
                "ciudad": request.form['ciudad'],
                "codigo_postal": request.form['codigo_postal']
            },
            "fecha_registro": datetime.datetime.utcnow()
        }
        
        if db.usuarios.find_one({'email': usuario['email']}):
            flash('El email ya está registrado', 'error')
        else:
            result = db.usuarios.insert_one(usuario)
            flash('Registro exitoso. Por favor inicia sesión.', 'success')
            return redirect(url_for('login'))
    
    return render_template('auth/register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = db.usuarios.find_one({'email': request.form['email']})
        if usuario and bcrypt.check_password_hash(usuario['password'], request.form['password']):
            user_obj = User(usuario)
            login_user(user_obj)
            flash('Inicio de sesión exitoso', 'success')
            next_page = request.args.get('next')
            return redirect(next_page) if next_page else redirect(url_for('index'))
        else:
            flash('Email o contraseña incorrectos', 'error')
    
    return render_template('auth/login.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Sesión cerrada', 'info')
    return redirect(url_for('index'))

# Página Principal
@app.route('/')
def index():
    productos_destacados = list(db.productos.find({'destacado': True}).limit(8))
    productos_oferta = list(db.productos.find({'oferta': True}).limit(4))
    return render_template('index.html', 
                         productos=productos_destacados, 
                         productos_oferta=productos_oferta)

# Catálogo de Productos
@app.route('/catalogo')
def catalogo():
    categoria = request.args.get('categoria', '')
    busqueda = request.args.get('busqueda', '')
    
    query = {}
    if categoria:
        query['categoria'] = categoria
    if busqueda:
        query['nombre'] = {'$regex': busqueda, '$options': 'i'}
    
    productos = list(db.productos.find(query))
    categorias = db.productos.distinct('categoria')
    return render_template('productos/catalogo.html', 
                         productos=productos, 
                         categorias=categorias,
                         categoria_actual=categoria,
                         busqueda_actual=busqueda)

# Detalle de Producto
@app.route('/producto/<producto_id>')
def detalle_producto(producto_id):
    try:
        producto = db.productos.find_one({'_id': ObjectId(producto_id)})
        if not producto:
            flash('Producto no encontrado', 'error')
            return redirect(url_for('catalogo'))
        return render_template('productos/detalle.html', producto=producto)
    except:
        flash('Producto no encontrado', 'error')
        return redirect(url_for('catalogo'))

# Carrito de Compras
@app.route('/carrito')
@login_required
def carrito():
    carrito_data = db.carritos.find_one({'usuario_id': current_user.id})
    return render_template('carrito/carrito.html', carrito=carrito_data)

@app.route('/agregar_carrito/<producto_id>', methods=['POST'])
@login_required
def agregar_carrito(producto_id):
    try:
        cantidad = int(request.form.get('cantidad', 1))
        producto = db.productos.find_one({'_id': ObjectId(producto_id)})
        
        if not producto:
            flash('Producto no encontrado', 'error')
            return redirect(url_for('catalogo'))
        
        # Buscar o crear carrito
        carrito = db.carritos.find_one({'usuario_id': current_user.id})
        
        if not carrito:
            carrito = {
                'usuario_id': current_user.id,
                'productos': [],
                'total': 0,
                'fecha_actualizacion': datetime.datetime.utcnow()
            }
            db.carritos.insert_one(carrito)
        
        # Verificar si el producto ya está en el carrito
        producto_existente = None
        for p in carrito['productos']:
            if p['producto_id'] == producto_id:
                producto_existente = p
                break
        
        if producto_existente:
            # Actualizar cantidad
            db.carritos.update_one(
                {'usuario_id': current_user.id, 'productos.producto_id': producto_id},
                {'$inc': {'productos.$.cantidad': cantidad}}
            )
        else:
            # Agregar nuevo producto
            nuevo_producto = {
                'producto_id': producto_id,
                'nombre': producto['nombre'],
                'precio': producto['precio'],
                'imagen': producto.get('imagen', 'default.jpg'),
                'cantidad': cantidad
            }
            db.carritos.update_one(
                {'usuario_id': current_user.id},
                {'$push': {'productos': nuevo_producto}}
            )
        
        # Actualizar total
        db.carritos.update_one(
            {'usuario_id': current_user.id},
            {'$set': {'fecha_actualizacion': datetime.datetime.utcnow()}}
        )
        
        flash('Producto agregado al carrito', 'success')
        return redirect(url_for('carrito'))
    
    except Exception as e:
        flash('Error al agregar producto al carrito', 'error')
        return redirect(url_for('catalogo'))

@app.route('/eliminar_carrito/<producto_id>', methods=['POST'])
@login_required
def eliminar_carrito(producto_id):
    db.carritos.update_one(
        {'usuario_id': current_user.id},
        {'$pull': {'productos': {'producto_id': producto_id}}}
    )
    flash('Producto eliminado del carrito', 'success')
    return redirect(url_for('carrito'))

# Perfil de Usuario
@app.route('/perfil')
@login_required
def perfil():
    usuario = db.usuarios.find_one({'_id': ObjectId(current_user.id)})
    pedidos = list(db.pedidos.find({'usuario_id': current_user.id}).sort('fecha', -1).limit(5))
    return render_template('perfil/perfil.html', usuario=usuario, pedidos=pedidos)

@app.route('/actualizar_perfil', methods=['POST'])
@login_required
def actualizar_perfil():
    db.usuarios.update_one(
        {'_id': ObjectId(current_user.id)},
        {'$set': {
            'nombre': request.form['nombre'],
            'telefono': request.form['telefono'],
            'direccion': {
                'calle': request.form['calle'],
                'ciudad': request.form['ciudad'],
                'codigo_postal': request.form['codigo_postal']
            }
        }}
    )
    flash('Perfil actualizado correctamente', 'success')
    return redirect(url_for('perfil'))

# Recetas Médicas
@app.route('/recetas')
@login_required
def recetas():
    recetas_usuario = list(db.recetas.find({'usuario_id': current_user.id}))
    return render_template('recetas/gestion.html', recetas=recetas_usuario)

@app.route('/subir_receta', methods=['GET', 'POST'])
@login_required
def subir_receta():
    if request.method == 'POST':
        receta = {
            'usuario_id': current_user.id,
            'medico': request.form['medico'],
            'fecha_emision': request.form['fecha_emision'],
            'estado': 'pendiente',
            'fecha_subida': datetime.datetime.utcnow()
        }
        db.recetas.insert_one(receta)
        flash('Receta subida correctamente', 'success')
        return redirect(url_for('recetas'))
    
    return render_template('recetas/subir.html')

# API para búsqueda
@app.route('/api/buscar')
def api_buscar():
    busqueda = request.args.get('q', '')
    if busqueda:
        productos = list(db.productos.find({
            'nombre': {'$regex': busqueda, '$options': 'i'}
        }).limit(5))
        resultados = [{
            'id': str(p['_id']),
            'nombre': p['nombre'],
            'precio': p['precio'],
            'imagen': p.get('imagen', 'default.jpg')
        } for p in productos]
        return jsonify(resultados)
    return jsonify([])

if __name__ == '__main__':
    app.run(debug=True)
    # Ruta para historial de pedidos
@app.route('/historial')
@login_required
def historial():
    pedidos = list(db.pedidos.find({'usuario_id': current_user.id}).sort('fecha', -1))
    return render_template('perfil/historial.html', pedidos=pedidos)

# Ruta para simular pedidos (para testing)
@app.route('/simular_pedido', methods=['POST'])
@login_required
def simular_pedido():
    carrito = db.carritos.find_one({'usuario_id': current_user.id})
    if carrito and carrito['productos']:
        pedido = {
            'usuario_id': current_user.id,
            'productos': carrito['productos'],
            'total': sum(p['precio'] * p['cantidad'] for p in carrito['productos']),
            'fecha': datetime.datetime.utcnow(),
            'estado': 'completado'
        }
        db.pedidos.insert_one(pedido)
        # Limpiar carrito
        db.carritos.update_one(
            {'usuario_id': current_user.id},
            {'$set': {'productos': []}}
        )
        flash('¡Pedido realizado con éxito!', 'success')
    return redirect(url_for('historial'))