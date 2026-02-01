from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views
from .api import CategoryAPI, ProductAPI, VariantAPI, CartAPI, OrderAPI

# DRF роутер
router = DefaultRouter()
router.register('categories', CategoryAPI)
router.register('products', ProductAPI)
router.register('variants', VariantAPI)
router.register('carts', CartAPI)
router.register('orders', OrderAPI)

urlpatterns = [
    path('', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('product/<int:id>/', views.product_detail, name='product_detail'),
    path('add/<int:variant_id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('api/', include(router.urls)),
]
