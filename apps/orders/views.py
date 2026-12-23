import uuid
from decimal import Decimal
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render
from apps.cart.views import get_cart
from .models import Order, OrderItem

@login_required
def checkout(request):
    cart = get_cart(request)
    items = list(cart.items.select_related("product"))
    if not items:
        messages.info(request, "Your cart is empty.")
        return redirect("catalog:list")
    subtotal = sum((x.line_total for x in items), Decimal("0.00"))
    shipping = Decimal("0.00") if subtotal >= Decimal("999.00") else Decimal("60.00")
    tax = Decimal("0.00")  # Configure GST rates/product tax classes before enabling tax collection.
    total = subtotal + shipping + tax
    if request.method == "POST":
        data = request.POST
        required = ["full_name", "phone", "email", "address", "city", "state", "pincode"]
        if any(not data.get(k, "").strip() for k in required):
            messages.error(request, "Please complete all delivery details.")
        elif any(x.quantity > x.product.stock for x in items):
            messages.error(request, "One or more products no longer have sufficient stock.")
        else:
            with transaction.atomic():
                order = Order.objects.create(
                    user=request.user, order_number="PL" + uuid.uuid4().hex[:10].upper(),
                    full_name=data["full_name"], phone=data["phone"], email=data["email"],
                    address=data["address"], city=data["city"], state=data["state"], pincode=data["pincode"],
                    subtotal=subtotal, shipping_charge=shipping, tax_amount=tax, total=total,
                )
                for item in items:
                    OrderItem.objects.create(order=order, product=item.product, product_name=item.product.name,
                        sku=item.product.sku, unit_price=item.product.price, quantity=item.quantity,
                        line_total=item.line_total)
                return redirect("payments:create", order_id=order.pk)
    return render(request, "orders/checkout.html", {"items": items, "subtotal": subtotal, "shipping": shipping, "tax": tax, "total": total})

@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "orders/list.html", {"orders": orders})

@login_required
def order_detail(request, order_number):
    order = get_object_or_404(Order, order_number=order_number, user=request.user)
    return render(request, "orders/detail.html", {"order": order})
