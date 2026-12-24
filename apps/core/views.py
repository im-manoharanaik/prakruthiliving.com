from django.utils import timezone

from django.db.models import Q
from django.shortcuts import render
from apps.catalog.models import Product, Category
from apps.core.models import HeroSlide

def home(request):
    products = Product.objects.filter(is_active=True, is_featured=True).select_related("category")[:8]
    categories = Category.objects.filter(is_active=True, parent__isnull=True)[:6]
    now = timezone.now()

    hero_slides = HeroSlide.objects.filter(
        is_active=True
        ).filter(
            Q(start_date__isnull=True) | Q(start_date__lte=now),
            Q(end_date__isnull=True) | Q(end_date__gte=now),).order_by("display_order", "-created_at")



    return render(request, "core/home.html", {"products": products, "categories": categories,"hero_slides": hero_slides})


def terms_conditions(request):
    return render(request, "core/terms_conditions.html")


def refund_policy(request):
    return render(request, "core/refund_policy.html")