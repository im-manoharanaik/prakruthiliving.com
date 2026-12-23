from django.db import models

class SiteSetting(models.Model):

    # Brand identity
    brand_name = models.CharField(
        max_length=150,
        default="Prakruthi Living"
    )
    company_name = models.CharField(
        max_length=200,
        default="JM Sustainables"
    )

    tagline = models.CharField(
        max_length=255,
        blank=True
    )

    logo = models.ImageField(
        upload_to="site/branding/",
        blank=True,
        null=True
    )

    footer_logo = models.ImageField(
        upload_to="site/branding/",
        blank=True,
        null=True
    )

    favicon = models.ImageField(
        upload_to="site/branding/",
        blank=True,
        null=True
    )

    # Contact details
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)

    # Footer information
    footer_description = models.TextField(blank=True)
    copyright_text = models.CharField(
        max_length=255,
        blank=True
    )

    # Announcement
    announcement = models.CharField(
        max_length=255,
        blank=True
    )
    show_announcement = models.BooleanField(default=True)

    # Social media
    instagram_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    youtube_url = models.URLField(blank=True)
    whatsapp_number = models.CharField(max_length=20, blank=True)

    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Website Settings"
        verbose_name_plural = "Website Settings"

    def __str__(self):
        return f"{self.brand_name} - {self.company_name}"



from django.db import models
from django.utils import timezone


class HeroSlide(models.Model):
    name = models.CharField(max_length=150)

    eyebrow = models.CharField(
        max_length=100,
        blank=True,
        help_text="Small text above the main heading"
    )

    title = models.CharField(max_length=200)
    subtitle = models.TextField(blank=True)

    image = models.ImageField(
        upload_to="hero_slides/"
    )

    button_text = models.CharField(
        max_length=50,
        default="SHOP NOW"
    )

    button_url = models.CharField(
        max_length=300,
        default="/products/",
        blank=True
    )

    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)

    start_date = models.DateTimeField(
        null=True,
        blank=True
    )

    end_date = models.DateTimeField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["display_order", "-created_at"]
        verbose_name = "Homepage Hero Slide"
        verbose_name_plural = "Homepage Hero Slides"

    def __str__(self):
        return self.name

    def is_currently_visible(self):
        now = timezone.now()

        if not self.is_active:
            return False

        if self.start_date and self.start_date > now:
            return False

        if self.end_date and self.end_date < now:
            return False

        return True


from django.conf import settings
from django.db import models


class SearchQuery(models.Model):
    VISITOR_CHOICES = [
        ("registered", "Registered User"),
        ("guest", "Guest Visitor"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="search_queries",
    )

    visitor_type = models.CharField(
        max_length=20,
        choices=VISITOR_CHOICES,
    )

    search_term = models.CharField(max_length=255, db_index=True)

    results_count = models.PositiveIntegerField(default=0)

    searched_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-searched_at"]
        verbose_name = "Search Query"
        verbose_name_plural = "Search Queries"

    def __str__(self):
        return self.search_term
