from rest_framework import viewsets, permissions
from .models import *
from .serializers import *


# Категории
class CategoryAPI(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    permission_classes = [permissions.AllowAny]


# Товары
class ProductAPI(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    permission_classes = [permissions.AllowAny]


# Варианты
class VariantAPI(viewsets.ModelViewSet):
    queryset = ProductVariant.objects.all()   # ✅ ВАЖНО
    serializer_class = ProductVariantSerializer
    permission_classes = [permissions.AllowAny]


# Корзина
class CartAPI(viewsets.ModelViewSet):

    queryset = Cart.objects.all()   # ✅ ВАЖНО
    serializer_class = CartSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Cart.objects.filter(user=self.request.user)


# Заказы
class OrderAPI(viewsets.ModelViewSet):

    queryset = Order.objects.all()   # ✅ ВАЖНО
    serializer_class = OrderSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

