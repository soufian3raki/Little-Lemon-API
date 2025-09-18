# 🍋 Little Lemon API

> API REST para el restaurante Little Lemon desarrollada con Django y Django REST Framework

[![Django](https://img.shields.io/badge/Django-4.2.7-green.svg)](https://www.djangoproject.com/)
[![DRF](https://img.shields.io/badge/DRF-3.14.0-red.svg)](https://www.django-rest-framework.org/)
[![Python](https://img.shields.io/badge/Python-3.11-blue.svg)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-3-lightblue.svg)](https://www.sqlite.org/)

## ✨ Características

- 🔐 **Autenticación** con tokens y JWT
- 👥 **Gestión de roles** (Admin, Manager, Delivery Crew, Customer)
- 🛠️ **CRUD completo** para menú, categorías, pedidos y carrito
- 📄 **Paginación y filtrado** avanzado
- 🔒 **Sistema de permisos** basado en grupos
- 🚀 **API REST** completamente funcional

## 🛠️ Tecnologías Utilizadas

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| 🐍 **Django** | 4.2.7 | Framework web |
| 🔌 **Django REST Framework** | 3.14.0 | API REST |
| 🔑 **Djoser** | 2.2.0 | Autenticación |
| 🗄️ **SQLite** | 3 | Base de datos |
| 🖼️ **Pillow** | 10.1.0 | Manejo de imágenes |

## 🚀 Instalación

### 1️⃣ Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2️⃣ Ejecutar migraciones
```bash
python manage.py migrate
```

### 3️⃣ Crear datos iniciales
```bash
python setup_data.py
```

### 4️⃣ Iniciar servidor
```bash
python manage.py runserver
```

## 🌐 URLs Principales

| Servicio | URL | Descripción |
|----------|-----|-------------|
| 🔗 **API** | http://127.0.0.1:8000/api/ | Endpoints principales |
| ⚙️ **Admin** | http://127.0.0.1:8000/admin/ | Panel de administración |
| 🔐 **Auth** | http://127.0.0.1:8000/auth/ | Autenticación |

## 🔑 Credenciales de Prueba

### 👑 Superusuario
- **Usuario**: `admin`
- **Contraseña**: `admin123`

### 👨‍💼 Gestores
- **Usuario**: `manager1`
- **Contraseña**: `manager123`

### 🚚 Equipo de Reparto
- **Usuario**: `delivery1`
- **Contraseña**: `delivery123`

### 👤 Clientes
- **Usuario**: `customer1`
- **Contraseña**: `customer123`

## 📚 Endpoints Principales

### 🔐 Autenticación
| Método | Endpoint | Descripción | Permisos |
|--------|----------|-------------|----------|
| `POST` | `/auth/users/` | Registro de usuarios | Público |
| `POST` | `/auth/token/login/` | Login (obtener token) | Público |
| `POST` | `/auth/token/logout/` | Logout | Autenticado |

### 🍽️ Menú
| Método | Endpoint | Descripción | Permisos |
|--------|----------|-------------|----------|
| `GET` | `/api/menu-items/` | Listar elementos del menú | Autenticado |
| `POST` | `/api/menu-items/` | Crear elemento del menú | Admin |
| `GET` | `/api/menu-items/{id}/` | Obtener elemento específico | Autenticado |
| `PUT` | `/api/menu-items/{id}/` | Actualizar elemento | Admin |
| `DELETE` | `/api/menu-items/{id}/` | Eliminar elemento | Admin |

### 📂 Categorías
| Método | Endpoint | Descripción | Permisos |
|--------|----------|-------------|----------|
| `GET` | `/api/categories/` | Listar categorías | Autenticado |
| `POST` | `/api/categories/` | Crear categoría | Admin |

### 🛒 Carrito
| Método | Endpoint | Descripción | Permisos |
|--------|----------|-------------|----------|
| `GET` | `/api/cart/menu-items/` | Ver carrito | Cliente |
| `POST` | `/api/cart/menu-items/` | Añadir al carrito | Cliente |
| `DELETE` | `/api/cart/menu-items/` | Vaciar carrito | Cliente |

### 📋 Pedidos
| Método | Endpoint | Descripción | Permisos |
|--------|----------|-------------|----------|
| `GET` | `/api/orders/` | Listar pedidos | Autenticado |
| `POST` | `/api/orders/` | Crear pedido | Cliente |
| `GET` | `/api/orders/{id}/` | Obtener pedido específico | Autenticado |
| `PUT` | `/api/orders/{id}/` | Actualizar pedido | Manager/Delivery |

### 👥 Gestión de Usuarios (Admin/Manager)
| Método | Endpoint | Descripción | Permisos |
|--------|----------|-------------|----------|
| `GET` | `/api/groups/manager/users/` | Listar gestores | Admin/Manager |
| `POST` | `/api/groups/manager/users/` | Añadir gestor | Admin/Manager |
| `DELETE` | `/api/groups/manager/users/{id}/` | Remover gestor | Admin/Manager |
| `GET` | `/api/groups/delivery-crew/users/` | Listar repartidores | Admin/Manager |
| `POST` | `/api/groups/delivery-crew/users/` | Añadir repartidor | Admin/Manager |
| `DELETE` | `/api/groups/delivery-crew/users/{id}/` | Remover repartidor | Admin/Manager |

### ⭐ Artículo del Día (Manager)
| Método | Endpoint | Descripción | Permisos |
|--------|----------|-------------|----------|
| `GET` | `/api/featured-item/` | Obtener artículo destacado | Autenticado |
| `PATCH` | `/api/featured-item/` | Actualizar artículo destacado | Manager |

## 🔍 Filtros y Búsqueda

### 🍽️ Menú
| Parámetro | Descripción | Ejemplo |
|-----------|-------------|---------|
| `?search=término` | Buscar por título o categoría | `?search=pizza` |
| `?category=id` | Filtrar por categoría | `?category=1` |
| `?featured=true` | Solo elementos destacados | `?featured=true` |
| `?ordering=price` | Ordenar por precio | `?ordering=price` |
| `?ordering=-price` | Ordenar por precio descendente | `?ordering=-price` |

## 🔐 Permisos por Rol

| Rol | Permisos |
|-----|----------|
| 👑 **Admin** | Acceso completo a todos los endpoints |
| 👨‍💼 **Manager** | Gestión de menú, categorías, usuarios y pedidos |
| 🚚 **Delivery Crew** | Ver y actualizar pedidos asignados |
| 👤 **Customer** | Ver menú, gestionar carrito y pedidos propios |

## 💻 Ejemplos de Uso

### 1️⃣ Login y obtener token
```bash
curl -X POST http://127.0.0.1:8000/auth/token/login/ \
  -H "Content-Type: application/json" \
  -d '{"username": "customer1", "password": "customer123"}'
```

### 2️⃣ Ver elementos del menú
```bash
curl -X GET http://127.0.0.1:8000/api/menu-items/ \
  -H "Authorization: Token YOUR_TOKEN_HERE"
```

### 3️⃣ Añadir al carrito
```bash
curl -X POST http://127.0.0.1:8000/api/cart/menu-items/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{"menuitem_id": 1, "quantity": 2}'
```

### 4️⃣ Crear pedido
```bash
curl -X POST http://127.0.0.1:8000/api/orders/ \
  -H "Authorization: Token YOUR_TOKEN_HERE" \
  -H "Content-Type: application/json" \
  -d '{}'
```

## 📁 Estructura del Proyecto

```
LittleLemon/
├── 📁 LittleLemon/          # Configuración del proyecto
│   ├── ⚙️ settings.py
│   ├── 🔗 urls.py
│   └── 🌐 wsgi.py
├── 📁 LittleLemonAPI/       # Aplicación principal
│   ├── 🗄️ models.py
│   ├── 👁️ views.py
│   ├── 🔄 serializers.py
│   ├── 🔗 urls.py
│   └── ⚙️ admin.py
├── 📄 requirements.txt      # Dependencias
├── 🐍 setup_data.py         # Script de datos iniciales
├── 🧪 test_api.py           # Script de pruebas
├── 📝 notes.txt             # Credenciales
├── 📖 README.md             # Documentación
└── 🗄️ db.sqlite3           # Base de datos
```

## 🧪 Pruebas

Para ejecutar las pruebas automatizadas:

```bash
python test_api.py
```

## 📦 Envío del Proyecto

El proyecto está listo para envío con el archivo `LittleLemon_Project.zip` que contiene:
- ✅ Todo el código fuente
- ✅ Base de datos SQLite con datos de prueba
- ✅ Archivo `notes.txt` con credenciales
- ✅ Documentación completa
- ✅ Scripts de prueba

## 🎯 Funcionalidades Implementadas

### ✅ **21/21 Requisitos Completados**

1. ✅ El administrador puede asignar usuarios al grupo de gestores
2. ✅ El administrador puede acceder al grupo de gestores con un token de administrador
3. ✅ El admin puede añadir elementos de menú
4. ✅ El admin puede añadir categorías
5. ✅ Los gestores pueden iniciar sesión
6. ✅ Los gestores pueden actualizar el artículo del día
7. ✅ Los gestores pueden asignar usuarios al equipo de reparto
8. ✅ Los gestores pueden asignar pedidos a los repartidores
9. ✅ Los repartidores pueden acceder a los pedidos que se les han asignado
10. ✅ El personal de reparto puede actualizar un pedido como entregado
11. ✅ Los clientes pueden registrarse
12. ✅ Los clientes pueden iniciar sesión con su nombre de usuario y contraseña y obtener tokens de acceso
13. ✅ Los clientes pueden navegar por todas las categorías
14. ✅ Los clientes pueden examinar todos los elementos del menú a la vez
15. ✅ Los clientes pueden examinar los elementos del menú por categoría
16. ✅ Los clientes pueden paginar los elementos del menú
17. ✅ Los clientes pueden ordenar los artículos del menú por precio
18. ✅ Los clientes pueden añadir artículos del menú a la cesta
19. ✅ Los clientes pueden acceder a los artículos añadidos previamente a la cesta
20. ✅ Los clientes pueden hacer pedidos
21. ✅ Los clientes pueden examinar sus propios pedidos

---

<div align="center">

**🍋 ¡Proyecto Little Lemon API Completado! 🍋**

*Desarrollado con ❤️ usando Django y Django REST Framework*

</div>