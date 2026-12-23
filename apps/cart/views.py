from decimal import Decimal
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from .models import Cart, CartItem
from apps.catalog.models import Product

def get_cart(request):
    if not request.session.session_key:
        request.session.create()
    if request.user.is_authenticated:
        cart, _ = Cart.objects.get_or_create(user=request.user)
        if cart.session_key:
            guest = Cart.objects.filter(session_key=cart.session_key, user__isnull=True).first()
            if guest:
                for item in guest.items.all():
                    existing, created = CartItem.objects.get_or_create(cart=cart, product=item.product, defaults={"quantity": item.quantity})
                    if not created:
                        existing.quantity += item.quantity
                        existing.save()
                guest.delete()
        return cart
    cart, _ = Cart.objects.get_or_create(session_key=request.session.session_key, user__isnull=True)
    return cart

def cart_detail(request):
    cart = get_cart(request)
    items = cart.items.select_related("product")
    total = sum((item.line_total for item in items), Decimal("0.00"))
    return render(request, "cart/detail.html", {"cart": cart, "items": items, "total": total})

def add_to_cart(request, product_id):
    if request.method != "POST":
        return redirect("catalog:list")
    product = get_object_or_404(Product, pk=product_id, is_active=True)
    cart = get_cart(request)
    item, created = CartItem.objects.get_or_create(cart=cart, product=product, defaults={"quantity": 1})
    if not created:
        item.quantity += 1
        item.save()
    messages.success(request, f"{product.name} added to your cart.")
    return redirect(request.POST.get("next") or "cart:detail")

def update_cart(request, item_id):
    if request.method == "POST":
        cart = get_cart(request)
        item = get_object_or_404(CartItem, pk=item_id, cart=cart)
        try:
            qty = max(1, min(int(request.POST.get("quantity", 1)), 99))
            item.quantity = min(qty, item.product.stock) if item.product.stock else 1
            item.save()
        except ValueError:
            pass
    return redirect("cart:detail")

def remove_item(request, item_id):
    if request.method == "POST":
        cart = get_cart(request)
        get_object_or_404(CartItem, pk=item_id, cart=cart).delete()
    return redirect("cart:detail")
