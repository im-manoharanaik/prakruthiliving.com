from django.urls import path
from . import views
app_name = "core"
urlpatterns = [
    path("", views.home, name="home"),
    path(
        "terms-and-conditions/",
        views.terms_conditions,
        name="terms"
        ),
    path(
        "refunds-cancellations/",
        views.refund_policy,
        name="refund_policy"
        ),
    ]
