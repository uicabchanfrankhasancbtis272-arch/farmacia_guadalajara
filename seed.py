from pymongo import MongoClient
import datetime
from bson import ObjectId

client = MongoClient("mongodb://localhost:27017/")
db = client.farmacia_guadalajara

# Limpiar colecciones existentes
db.usuarios.delete_many({})
db.productos.delete_many({})
db.carritos.delete_many({})
db.recetas.delete_many({})

# Insertar productos de ejemplo
productos = [
    {
        "_id": ObjectId(),
        "nombre": "Paracetamol 500mg",
        "descripcion": "Analgésico y antipirético para el alivio del dolor y la fiebre",
        "precio": 45.50,
        "categoria": "Medicamentos",
        "stock": 100,
        "imagen": "paracetamol.jpg",
        "destacado": True,
        "oferta": False,
        "requiere_receta": False
    },
    {
        "_id": ObjectId(),
        "nombre": "Vitamina C 1000mg",
        "descripcion": "Suplemento vitamínico para fortalecer el sistema inmunológico",
        "precio": 120.00,
        "categoria": "Vitaminas",
        "stock": 50,
        "imagen": "vitamina_c.jpg",
        "destacado": True,
        "oferta": True,
        "requiere_receta": False
    },
    {
        "_id": ObjectId(),
        "nombre": "Jarabe para la tos",
        "descripcion": "Alivia la tos seca y productiva, efecto expectorante",
        "precio": 85.00,
        "categoria": "Medicamentos",
        "stock": 30,
        "imagen": "jarabe_tos.jpg",
        "destacado": False,
        "oferta": False,
        "requiere_receta": True
    },
    {
        "_id": ObjectId(),
        "nombre": "Pañales KleenBebé Suavelastic",
        "descripcion": "Pañales ultra absorbentes para bebé, talla G",
        "precio": 299.00,
        "categoria": "Bebes",
        "stock": 25,
        "imagen": "panales_kleenbebe.jpg",
        "destacado": True,
        "oferta": True,
        "requiere_receta": False
    },
    {
        "_id": ObjectId(),
        "nombre": "Protector Solar Neutrogena 50FPS",
        "descripcion": "Protector solar facial oil-free, protección UVA/UVB",
        "precio": 189.00,
        "categoria": "Cuidado Personal",
        "stock": 40,
        "imagen": "neutrogena_solar.jpg",
        "destacado": True,
        "oferta": True,
        "requiere_receta": False
    },
    {
        "_id": ObjectId(),
        "nombre": "ShampooAnticaída ",
        "descripcion": "Shampoo profesional para prevenir la caída del cabello",
        "precio": 156.00,
        "categoria": "Cuidado Personal",
        "stock": 35,
        "imagen": "https://supernaturista.com/cdn/shop/products/82024_476f56be-1fac-4c1f-92f7-4be4bbe507fe.jpg?v=1760569879",
        "destacado": False,
        "oferta": False,
        "requiere_receta": False
    },
    {
        "_id": ObjectId(),
        "nombre": "Multivitamínico Completo",
        "descripcion": "Complejo multivitamínico con minerales esenciales",
        "precio": 245.00,
        "categoria": "Vitaminas",
        "stock": 60,
        "imagen": "multivitaminico.jpg",
        "destacado": True,
        "oferta": False,
        "requiere_receta": False
    },
    {
        "_id": ObjectId(),
        "nombre": "Toallas Húmedas Bebé",
        "descripcion": "Toallas húmedas hipoalergénicas para bebé",
        "precio": 67.50,
        "categoria": "Bebes",
        "stock": 80,
        "imagen": "toallas_humedas.jpg",
        "destacado": False,
        "oferta": True,
        "requiere_receta": False
    }
]

db.productos.insert_many(productos)

# Crear usuario de ejemplo
usuario_ejemplo = {
    "nombre": "Juan Pérez",
    "email": "cliente@ejemplo.com",
    "password": "$2b$12$Q1HVLImR4n6L7jY2q2q2Qe9v9Q2q2q2q2q2q2q2q2q2q2q2q2q2q2",  # password: 123456
    "telefono": "555-123-4567",
    "direccion": {
        "calle": "Av. Principal 123",
        "ciudad": "Guadalajara",
        "codigo_postal": "44100"
    },
    "fecha_registro": datetime.datetime.utcnow()
}

db.usuarios.insert_one(usuario_ejemplo)

print("✅ Datos de ejemplo insertados correctamente")
print("📧 Usuario de prueba: cliente@ejemplo.com")
print("🔑 Contraseña: 123456")
# seed.py actualizado
productos = [
    {
        "_id": ObjectId(),
        "nombre": "Paracetamol 500mg",
        "descripcion": "Analgésico y antipirético para el alivio del dolor y la fiebre. Efectivo y seguro.",
        "precio": 45.50,
        "categoria": "Medicamentos",
        "stock": 100,
        "imagen": "medicamentos/paracetamol.jpg",
        "destacado": True,
        "oferta": False,
        "requiere_receta": False,
        "activo": True,
        "marca": "Genérico",
        "presentacion": "Tabletas 20 piezas",
        "principio_activo": "Paracetamol",
        "dosis": "500mg"
    },
    {
        "_id": ObjectId(),
        "nombre": "Vitamina C 1000mg",
        "descripcion": "Suplemento vitamínico para fortalecer el sistema inmunológico. Antioxidante poderoso.",
        "precio": 120.00,
        "categoria": "Vitaminas",
        "stock": 50,
        "imagen": "vitaminas/vitamina-c.jpg",
        "destacado": True,
        "oferta": True,
        "requiere_receta": False,
        "activo": True,
        "marca": "Nature's Best",
        "presentacion": "Tabletas 30 piezas",
        "principio_activo": "Ácido Ascórbico",
        "dosis": "1000mg"
    },
    # ... más productos con imágenes
]