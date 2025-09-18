#!/usr/bin/env python
import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'LittleLemon.settings')
django.setup()

from django.contrib.auth.models import User, Group
from LittleLemonAPI.models import Category, MenuItem, Order, OrderItem, Cart

def create_groups():
    """Crear los grupos de usuarios necesarios"""
    manager_group, created = Group.objects.get_or_create(name='Manager')
    delivery_group, created = Group.objects.get_or_create(name='Delivery crew')
    print("Grupos creados exitosamente")

def create_superuser():
    """Crear superusuario"""
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser(
            username='admin',
            email='admin@littlelemon.com',
            password='admin123',
            first_name='Admin',
            last_name='User'
        )
        print("Superusuario creado: admin/admin123")
    else:
        print("Superusuario ya existe")

def create_test_users():
    """Crear usuarios de prueba"""
    # Manager
    if not User.objects.filter(username='manager1').exists():
        manager = User.objects.create_user(
            username='manager1',
            email='manager1@littlelemon.com',
            password='manager123',
            first_name='Manager',
            last_name='One'
        )
        manager.groups.add(Group.objects.get(name='Manager'))
        print("Manager creado: manager1/manager123")
    
    # Delivery crew
    if not User.objects.filter(username='delivery1').exists():
        delivery = User.objects.create_user(
            username='delivery1',
            email='delivery1@littlelemon.com',
            password='delivery123',
            first_name='Delivery',
            last_name='One'
        )
        delivery.groups.add(Group.objects.get(name='Delivery crew'))
        print("Delivery crew creado: delivery1/delivery123")
    
    # Customer
    if not User.objects.filter(username='customer1').exists():
        customer = User.objects.create_user(
            username='customer1',
            email='customer1@littlelemon.com',
            password='customer123',
            first_name='Customer',
            last_name='One'
        )
        print("Cliente creado: customer1/customer123")

def create_categories():
    """Crear categorías de menú"""
    categories_data = [
        {'slug': 'appetizers', 'title': 'Appetizers'},
        {'slug': 'main-courses', 'title': 'Main Courses'},
        {'slug': 'desserts', 'title': 'Desserts'},
        {'slug': 'beverages', 'title': 'Beverages'},
    ]
    
    for cat_data in categories_data:
        category, created = Category.objects.get_or_create(
            slug=cat_data['slug'],
            defaults={'title': cat_data['title']}
        )
        if created:
            print(f"Categoría creada: {category.title}")

def create_menu_items():
    """Crear elementos del menú"""
    menu_items_data = [
        {
            'title': 'Bruschetta',
            'price': 8.99,
            'featured': True,
            'category_slug': 'appetizers',
            'inventory': 50
        },
        {
            'title': 'Caesar Salad',
            'price': 12.99,
            'featured': False,
            'category_slug': 'appetizers',
            'inventory': 30
        },
        {
            'title': 'Grilled Salmon',
            'price': 24.99,
            'featured': True,
            'category_slug': 'main-courses',
            'inventory': 20
        },
        {
            'title': 'Chicken Parmesan',
            'price': 18.99,
            'featured': False,
            'category_slug': 'main-courses',
            'inventory': 25
        },
        {
            'title': 'Tiramisu',
            'price': 7.99,
            'featured': False,
            'category_slug': 'desserts',
            'inventory': 15
        },
        {
            'title': 'Chocolate Cake',
            'price': 6.99,
            'featured': False,
            'category_slug': 'desserts',
            'inventory': 20
        },
        {
            'title': 'Italian Coffee',
            'price': 3.99,
            'featured': False,
            'category_slug': 'beverages',
            'inventory': 100
        },
        {
            'title': 'Fresh Lemonade',
            'price': 4.99,
            'featured': False,
            'category_slug': 'beverages',
            'inventory': 50
        },
    ]
    
    for item_data in menu_items_data:
        category = Category.objects.get(slug=item_data['category_slug'])
        menu_item, created = MenuItem.objects.get_or_create(
            title=item_data['title'],
            defaults={
                'price': item_data['price'],
                'featured': item_data['featured'],
                'category': category,
                'inventory': item_data['inventory']
            }
        )
        if created:
            print(f"Elemento del menú creado: {menu_item.title}")

def main():
    print("Configurando datos iniciales...")
    create_groups()
    create_superuser()
    create_test_users()
    create_categories()
    create_menu_items()
    print("¡Configuración completada!")

if __name__ == '__main__':
    main()
