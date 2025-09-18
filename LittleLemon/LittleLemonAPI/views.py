from rest_framework import generics, status, viewsets
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from django.contrib.auth.models import User, Group
from django.shortcuts import get_object_or_404
from django.db.models import Sum
from decimal import Decimal
from datetime import date

from .models import Category, MenuItem, Cart, Order, OrderItem
from .serializers import (
    CategorySerializer, MenuItemSerializer, CartSerializer, 
    OrderSerializer, OrderCreateSerializer, OrderUpdateSerializer,
    UserSerializer
)


class CategoriesView(generics.ListCreateAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]


class MenuItemsView(generics.ListCreateAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer
    search_fields = ['title', 'category__title']
    ordering_fields = ['price', 'title']
    filterset_fields = ['category', 'featured']

    def get_permissions(self):
        if self.request.method == 'GET':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]


class SingleMenuItemView(generics.RetrieveUpdateDestroyAPIView):
    queryset = MenuItem.objects.all()
    serializer_class = MenuItemSerializer

    def get_permissions(self):
        if self.request.method == 'GET':
            permission_classes = [IsAuthenticated]
        else:
            permission_classes = [IsAdminUser]
        return [permission() for permission in permission_classes]


class CartView(generics.ListCreateAPIView, generics.DestroyAPIView):
    serializer_class = CartSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

    def delete(self, request, *args, **kwargs):
        Cart.objects.filter(user=request.user).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


class OrdersView(generics.ListCreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.groups.filter(name='Manager').exists():
            return Order.objects.all()
        elif self.request.user.groups.filter(name='Delivery crew').exists():
            return Order.objects.filter(delivery_crew=self.request.user)
        else:
            return Order.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        # Crear el pedido
        cart_items = Cart.objects.filter(user=self.request.user)
        if not cart_items.exists():
            return Response(
                {"error": "El carrito está vacío"}, 
                status=status.HTTP_400_BAD_REQUEST
            )

        total = sum(item.menuitem.price * item.quantity for item in cart_items)
        order = serializer.save(user=self.request.user, total=total, date=date.today())

        # Crear los items del pedido
        for cart_item in cart_items:
            OrderItem.objects.create(
                order=order,
                menuitem=cart_item.menuitem,
                quantity=cart_item.quantity,
                unit_price=cart_item.menuitem.price,
                price=cart_item.menuitem.price * cart_item.quantity
            )

        # Limpiar el carrito
        cart_items.delete()

        return Response(OrderSerializer(order).data, status=status.HTTP_201_CREATED)


class SingleOrderView(generics.RetrieveUpdateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        if self.request.user.groups.filter(name='Manager').exists():
            return Order.objects.all()
        elif self.request.user.groups.filter(name='Delivery crew').exists():
            return Order.objects.filter(delivery_crew=self.request.user)
        else:
            return Order.objects.filter(user=self.request.user)

    def get_serializer_class(self):
        if self.request.method in ['PUT', 'PATCH']:
            return OrderUpdateSerializer
        return OrderSerializer


@api_view(['GET', 'POST'])
@permission_classes([IsAdminUser])
def managers(request):
    if request.method == 'GET':
        managers_group = Group.objects.get(name='Manager')
        managers = User.objects.filter(groups=managers_group)
        serializer = UserSerializer(managers, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        username = request.data.get('username')
        if not username:
            return Response(
                {"error": "Username es requerido"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = get_object_or_404(User, username=username)
        managers_group = Group.objects.get(name='Manager')
        managers_group.user_set.add(user)
        
        return Response(
            {"message": f"Usuario {username} añadido al grupo de gestores"}, 
            status=status.HTTP_201_CREATED
        )


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def manager_detail(request, pk):
    user = get_object_or_404(User, pk=pk)
    managers_group = Group.objects.get(name='Manager')
    managers_group.user_set.remove(user)
    
    return Response(
        {"message": f"Usuario {user.username} removido del grupo de gestores"}, 
        status=status.HTTP_200_OK
    )


@api_view(['GET', 'POST'])
@permission_classes([IsAdminUser])
def delivery_crew(request):
    if request.method == 'GET':
        delivery_group = Group.objects.get(name='Delivery crew')
        delivery_crew = User.objects.filter(groups=delivery_group)
        serializer = UserSerializer(delivery_crew, many=True)
        return Response(serializer.data)
    
    elif request.method == 'POST':
        username = request.data.get('username')
        if not username:
            return Response(
                {"error": "Username es requerido"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        user = get_object_or_404(User, username=username)
        delivery_group = Group.objects.get(name='Delivery crew')
        delivery_group.user_set.add(user)
        
        return Response(
            {"message": f"Usuario {username} añadido al equipo de reparto"}, 
            status=status.HTTP_201_CREATED
        )


@api_view(['DELETE'])
@permission_classes([IsAdminUser])
def delivery_crew_detail(request, pk):
    user = get_object_or_404(User, pk=pk)
    delivery_group = Group.objects.get(name='Delivery crew')
    delivery_group.user_set.remove(user)
    
    return Response(
        {"message": f"Usuario {user.username} removido del equipo de reparto"}, 
        status=status.HTTP_200_OK
    )


@api_view(['GET', 'PATCH'])
@permission_classes([IsAuthenticated])
def featured_item(request):
    if request.method == 'GET':
        featured_item = MenuItem.objects.filter(featured=True).first()
        if featured_item:
            serializer = MenuItemSerializer(featured_item)
            return Response(serializer.data)
        return Response({"message": "No hay artículo destacado"}, status=status.HTTP_404_NOT_FOUND)
    
    elif request.method == 'PATCH':
        if not request.user.groups.filter(name='Manager').exists():
            return Response(
                {"error": "Solo los gestores pueden actualizar el artículo del día"}, 
                status=status.HTTP_403_FORBIDDEN
            )
        
        menuitem_id = request.data.get('menuitem_id')
        if not menuitem_id:
            return Response(
                {"error": "menuitem_id es requerido"}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Quitar featured de todos los items
        MenuItem.objects.filter(featured=True).update(featured=False)
        
        # Marcar el nuevo item como featured
        menuitem = get_object_or_404(MenuItem, id=menuitem_id)
        menuitem.featured = True
        menuitem.save()
        
        serializer = MenuItemSerializer(menuitem)
        return Response(serializer.data)