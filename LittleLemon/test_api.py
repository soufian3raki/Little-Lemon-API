#!/usr/bin/env python
"""
Script de prueba para verificar que todos los endpoints de la API funcionan correctamente.
"""
import requests
import json

BASE_URL = "http://127.0.0.1:8000"

def test_customer_flow():
    """Probar flujo completo de cliente"""
    print("=== PROBANDO FLUJO DE CLIENTE ===")
    
    # 1. Login de cliente
    login_data = {
        "username": "customer1",
        "password": "customer123"
    }
    response = requests.post(f"{BASE_URL}/auth/token/login/", json=login_data)
    if response.status_code == 200:
        token = response.json()["auth_token"]
        print("✅ Login exitoso")
    else:
        print("❌ Error en login:", response.text)
        return
    
    headers = {"Authorization": f"Token {token}"}
    
    # 2. Ver categorías
    response = requests.get(f"{BASE_URL}/api/categories/", headers=headers)
    if response.status_code == 200:
        print("✅ Categorías obtenidas:", len(response.json()), "categorías")
    else:
        print("❌ Error obteniendo categorías:", response.text)
    
    # 3. Ver menú
    response = requests.get(f"{BASE_URL}/api/menu-items/", headers=headers)
    if response.status_code == 200:
        menu_items = response.json()["results"]
        print("✅ Menú obtenido:", len(menu_items), "elementos")
    else:
        print("❌ Error obteniendo menú:", response.text)
    
    # 4. Añadir al carrito
    cart_data = {
        "menuitem_id": 1,
        "quantity": 2
    }
    response = requests.post(f"{BASE_URL}/api/cart/menu-items/", json=cart_data, headers=headers)
    if response.status_code == 201:
        print("✅ Item añadido al carrito")
    else:
        print("❌ Error añadiendo al carrito:", response.text)
    
    # 5. Ver carrito
    response = requests.get(f"{BASE_URL}/api/cart/menu-items/", headers=headers)
    if response.status_code == 200:
        cart_items = response.json()
        print("✅ Carrito obtenido:", len(cart_items), "elementos")
    else:
        print("❌ Error obteniendo carrito:", response.text)
    
    # 6. Crear pedido
    response = requests.post(f"{BASE_URL}/api/orders/", json={}, headers=headers)
    if response.status_code == 201:
        print("✅ Pedido creado exitosamente")
    else:
        print("❌ Error creando pedido:", response.text)
    
    # 7. Ver pedidos
    response = requests.get(f"{BASE_URL}/api/orders/", headers=headers)
    if response.status_code == 200:
        orders = response.json()["results"]
        print("✅ Pedidos obtenidos:", len(orders), "pedidos")
    else:
        print("❌ Error obteniendo pedidos:", response.text)

def test_manager_flow():
    """Probar flujo de gestor"""
    print("\n=== PROBANDO FLUJO DE GESTOR ===")
    
    # 1. Login de gestor
    login_data = {
        "username": "manager1",
        "password": "manager123"
    }
    response = requests.post(f"{BASE_URL}/auth/token/login/", json=login_data)
    if response.status_code == 200:
        token = response.json()["auth_token"]
        print("✅ Login de gestor exitoso")
    else:
        print("❌ Error en login de gestor:", response.text)
        return
    
    headers = {"Authorization": f"Token {token}"}
    
    # 2. Ver gestores
    response = requests.get(f"{BASE_URL}/api/groups/manager/users/", headers=headers)
    if response.status_code == 200:
        managers = response.json()
        print("✅ Gestores obtenidos:", len(managers), "gestores")
    else:
        print("❌ Error obteniendo gestores:", response.text)
    
    # 3. Ver repartidores
    response = requests.get(f"{BASE_URL}/api/groups/delivery-crew/users/", headers=headers)
    if response.status_code == 200:
        delivery_crew = response.json()
        print("✅ Repartidores obtenidos:", len(delivery_crew), "repartidores")
    else:
        print("❌ Error obteniendo repartidores:", response.text)
    
    # 4. Ver artículo destacado
    response = requests.get(f"{BASE_URL}/api/featured-item/", headers=headers)
    if response.status_code == 200:
        featured = response.json()
        print("✅ Artículo destacado obtenido:", featured["title"])
    else:
        print("❌ Error obteniendo artículo destacado:", response.text)
    
    # 5. Actualizar artículo destacado
    update_data = {"menuitem_id": 2}
    response = requests.patch(f"{BASE_URL}/api/featured-item/", json=update_data, headers=headers)
    if response.status_code == 200:
        print("✅ Artículo destacado actualizado")
    else:
        print("❌ Error actualizando artículo destacado:", response.text)

def test_delivery_flow():
    """Probar flujo de repartidor"""
    print("\n=== PROBANDO FLUJO DE REPARTIDOR ===")
    
    # 1. Login de repartidor
    login_data = {
        "username": "delivery1",
        "password": "delivery123"
    }
    response = requests.post(f"{BASE_URL}/auth/token/login/", json=login_data)
    if response.status_code == 200:
        token = response.json()["auth_token"]
        print("✅ Login de repartidor exitoso")
    else:
        print("❌ Error en login de repartidor:", response.text)
        return
    
    headers = {"Authorization": f"Token {token}"}
    
    # 2. Ver pedidos asignados
    response = requests.get(f"{BASE_URL}/api/orders/", headers=headers)
    if response.status_code == 200:
        orders = response.json()["results"]
        print("✅ Pedidos asignados obtenidos:", len(orders), "pedidos")
    else:
        print("❌ Error obteniendo pedidos asignados:", response.text)

def test_admin_flow():
    """Probar flujo de administrador"""
    print("\n=== PROBANDO FLUJO DE ADMINISTRADOR ===")
    
    # 1. Login de admin
    login_data = {
        "username": "admin",
        "password": "admin123"
    }
    response = requests.post(f"{BASE_URL}/auth/token/login/", json=login_data)
    if response.status_code == 200:
        token = response.json()["auth_token"]
        print("✅ Login de admin exitoso")
    else:
        print("❌ Error en login de admin:", response.text)
        return
    
    headers = {"Authorization": f"Token {token}"}
    
    # 2. Crear categoría
    category_data = {
        "slug": "test-category",
        "title": "Test Category"
    }
    response = requests.post(f"{BASE_URL}/api/categories/", json=category_data, headers=headers)
    if response.status_code == 201:
        print("✅ Categoría creada exitosamente")
    else:
        print("❌ Error creando categoría:", response.text)
    
    # 3. Crear elemento del menú
    menu_data = {
        "title": "Test Item",
        "price": "9.99",
        "featured": False,
        "category_id": 1,
        "inventory": 10
    }
    response = requests.post(f"{BASE_URL}/api/menu-items/", json=menu_data, headers=headers)
    if response.status_code == 201:
        print("✅ Elemento del menú creado exitosamente")
    else:
        print("❌ Error creando elemento del menú:", response.text)

def main():
    print("Iniciando pruebas de la API Little Lemon...")
    print("Asegúrate de que el servidor esté ejecutándose en http://127.0.0.1:8000")
    print()
    
    try:
        test_customer_flow()
        test_manager_flow()
        test_delivery_flow()
        test_admin_flow()
        print("\n🎉 ¡Todas las pruebas completadas!")
    except requests.exceptions.ConnectionError:
        print("❌ Error: No se puede conectar al servidor. Asegúrate de que esté ejecutándose.")
    except Exception as e:
        print(f"❌ Error inesperado: {e}")

if __name__ == "__main__":
    main()
