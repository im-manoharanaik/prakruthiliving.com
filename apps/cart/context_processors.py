from .models import Cart

def cart_count(request):
    count = 0
    if request.user.is_authenticated:
        cart = Cart.objects.filter(user=request.user).first()
    else:
        cart = Cart.objects.filter(session_key=request.session.session_key or "").first()
    if cart:
        count = sum(item.quantity for item in cart.items.all())
    return {"cart_item_count": count}
