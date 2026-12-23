
from django.contrib import admin
from .models import SiteSetting, HeroSlide


@admin.register(SiteSetting)
class SiteSettingAdmin(admin.ModelAdmin):
    list_display = (
        "brand_name",
        "company_name",
        "email",
        "phone",
    )

    fieldsets = (
        ("Brand Information", {
            "fields": (
                "brand_name",
                "company_name",
                "tagline",
                "logo",
                "footer_logo",
                "favicon",
            )
        }),
        ("Contact Information", {
            "fields": (
                "phone",
                "email",
                "whatsapp_number",
                "address",
            )
        }),
        ("Announcement", {
            "fields": (
                "announcement",
                "show_announcement",
            )
        }),
        ("Footer Information", {
            "fields": (
                "footer_description",
                "copyright_text",
            )
        }),
        ("Social Media", {
            "fields": (
                "instagram_url",
                "facebook_url",
                "youtube_url",
            )
        }),
    )

    def has_add_permission(self, request):
        return not SiteSetting.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HeroSlide)
class HeroSlideAdmin(admin.ModelAdmin):
    list_display = (
        "name",
        "title",
        "is_active",
        "display_order",
        "start_date",
        "end_date",
    )

    list_filter = ("is_active",)
    search_fields = ("name", "title", "subtitle")
    list_editable = ("is_active", "display_order")

    readonly_fields = ("created_at", "updated_at")

    fieldsets = (
        ("Slide Information", {
            "fields": ("name", "eyebrow", "title", "subtitle")
        }),
        ("Banner Design", {
            "fields": ("image",)
        }),
        ("Call To Action", {
            "fields": ("button_text", "button_url")
        }),
        ("Display Settings", {
            "fields": (
                "is_active",
                "display_order",
                "start_date",
                "end_date",
            )
        }),
        ("Timestamps", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",)
        }),
    )


from .models import SearchQuery


@admin.register(SearchQuery)
class SearchQueryAdmin(admin.ModelAdmin):
    list_display = (
        "search_term",
        "visitor_type",
        "user",
        "results_count",
        "searched_at",
    )

    list_filter = (
        "visitor_type",
        "searched_at",
    )

    search_fields = (
        "search_term",
        "user__username",
        "user__email",
    )

    readonly_fields = (
        "user",
        "visitor_type",
        "search_term",
        "results_count",
        "searched_at",
    )

    ordering = ("-searched_at",)

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False
