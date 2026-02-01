from django.shortcuts import render, get_object_or_404, redirect
from .models import Product, ProductVariant, Cart, CartItem, Order

# Главная страница → редирект на список продуктов
def home(request):
    return redirect('product_list')

# Список товаров
def product_list(request):
    products = Product.objects.all()
    return render(request, 'shop/product_list.html', {'products': products})

# Детали товара
def product_detail(request, id):
    product = get_object_or_404(Product, id=id)
    variants = product.variants.all()
    return render(request, 'shop/product_detail.html', {'product': product, 'variants': variants})

# Добавить в корзину
def add_to_cart(request, variant_id):
    variant = get_object_or_404(ProductVariant, id=variant_id)

    # Получаем корзину сессии
    cart_id = request.session.get('cart_id')
    if cart_id:
        cart = Cart.objects.filter(id=cart_id).first()
    else:
        cart = Cart.objects.create(user=None)  # user=None, так как нет авторизации
        request.session['cart_id'] = cart.id

    # Проверяем, есть ли этот товар в корзине
    item, created = CartItem.objects.get_or_create(cart=cart, variant=variant)
    if not created:
        item.quantity += 1
        item.save()
    return redirect('cart')

# Корзина
def cart(request):
    cart_id = request.session.get('cart_id')
    cart = Cart.objects.filter(id=cart_id).first()
    items = cart.items.all() if cart else []
    total = sum(item.variant.product.price * item.quantity for item in items)
    return render(request, 'shop/cart.html', {'cart': cart, 'items': items, 'total': total})

# Оформление заказа
def checkout(request):
    cart_id = request.session.get('cart_id')
    cart = Cart.objects.filter(id=cart_id).first()
    if not cart or not cart.items.exists():
        return redirect('product_list')

    total_price = sum(item.variant.product.price * item.quantity for item in cart.items.all())
    order = Order.objects.create(user=None, total_price=total_price)

    # Переносим товары из корзины в заказ
    for item in cart.items.all():
        order.items.create(
            variant=item.variant,
            price=item.variant.product.price,
            quantity=item.quantity
        )

    # Очищаем корзину
    cart.items.all().delete()
    return render(request, 'shop/order_success.html', {'order': order})


