from django.urls import path
from . import views
app_name = "payments"
urlpatterns = [
    path("create/<int:order_id>/", views.create_payment, name="create"),
    path("return/", views.payment_return, name="return"),
    path("webhook/", views.webhook, name="webhook"),
]
