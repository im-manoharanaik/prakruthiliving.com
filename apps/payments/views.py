import uuid
import requests
from django.conf import settings
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import HttpResponse, JsonResponse
from django.shortcuts import get_object_or_404, redirect
from django.views.decorators.csrf import csrf_exempt
from apps.orders.models import Order
from .models import PaymentTransaction

def cashfree_base():
    return "https://sandbox.cashfree.com/pg" if settings.CASHFREE_ENV == "sandbox" else "https://api.cashfree.com/pg"

@login_required
def create_payment(request, order_id):
    order = get_object_or_404(Order, pk=order_id, user=request.user)
    if order.payment_status == "PAID":
        return redirect("orders:detail", order_number=order.order_number)
    if not settings.CASHFREE_APP_ID or not settings.CASHFREE_SECRET_KEY:
        messages.error(request, "Cashfree credentials are not configured. Add them to your .env file.")
        return redirect("orders:detail", order_number=order.order_number)
    cf_order_id = "PL" + uuid.uuid4().hex[:18].upper()
    payload = {
        "order_id": cf_order_id, "order_amount": float(order.total), "order_currency": "INR",
        "customer_details": {"customer_id": str(request.user.pk), "customer_name": order.full_name,
            "customer_email": order.email, "customer_phone": order.phone},
        "order_meta": {"return_url": settings.SITE_URL.rstrip("/") + "/payments/return/?order_id=" + cf_order_id}
    }
    headers = {"x-client-id": settings.CASHFREE_APP_ID, "x-client-secret": settings.CASHFREE_SECRET_KEY,
        "x-api-version": "2023-08-01", "Content-Type": "application/json"}
    try:
        response = requests.post(cashfree_base() + "/orders", json=payload, headers=headers, timeout=25)
        response.raise_for_status()
        result = response.json()
        order.cashfree_order_id = cf_order_id
        order.save(update_fields=["cashfree_order_id"])
        PaymentTransaction.objects.create(order=order, provider_order_id=cf_order_id, amount=order.total,
                                           status="CREATED", response_payload=result)
        return render(request, "payments/checkout_redirect.html", {
            "payment_session_id": result["payment_session_id"],
            "cashfree_mode": "sandbox" if settings.CASHFREE_ENV == "sandbox" else "production",
        })
    except (requests.RequestException, KeyError, ValueError) as exc:
        messages.error(request, "Unable to start payment. Please try again or contact support.")
        return redirect("orders:detail", order_number=order.order_number)

@login_required
def payment_return(request):
    cf_order_id = request.GET.get("order_id")
    order = get_object_or_404(Order, cashfree_order_id=cf_order_id, user=request.user)
    headers = {"x-client-id": settings.CASHFREE_APP_ID, "x-client-secret": settings.CASHFREE_SECRET_KEY,
               "x-api-version": "2023-08-01"}
    try:
        response = requests.get(cashfree_base() + "/orders/" + cf_order_id, headers=headers, timeout=20)
        response.raise_for_status()
        data = response.json()
        if data.get("order_status") == "PAID":
            was_paid = order.payment_status == "PAID"
            order.payment_status = "PAID"
            order.status = "CONFIRMED"
            order.save(update_fields=["payment_status", "status"])
            PaymentTransaction.objects.filter(order=order, provider_order_id=cf_order_id).update(status="PAID", response_payload=data)
            # Decrement stock once, after server-side payment verification.
            if not was_paid:
                from django.db import transaction
                from django.db.models import F
                with transaction.atomic():
                    for line in order.items.select_related("product"):
                        type(line.product).objects.filter(pk=line.product_id, stock__gte=line.quantity).update(stock=F("stock")-line.quantity)
        else:
            PaymentTransaction.objects.filter(order=order, provider_order_id=cf_order_id).update(status=data.get("order_status", "PENDING"), response_payload=data)
    except requests.RequestException:
        messages.warning(request, "Payment status could not be verified yet. Please check your order again.")
    return redirect("orders:detail", order_number=order.order_number)

@csrf_exempt
def webhook(request):
    # Verify Cashfree webhook signature before using webhook data in production.
    # Payment is independently verified via Cashfree order-status API on the return endpoint.
    if request.method != "POST":
        return HttpResponse(status=405)
    return JsonResponse({"received": True})
