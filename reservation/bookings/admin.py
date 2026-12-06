from django.contrib import admin

from .models import Booking, Site


@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ("name", "capacity", "price_per_night")
    search_fields = ("name",)


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "reservation_code",
        "site",
        "check_in",
        "check_out",
        "people",
        "name",
        "phone",
        "status",
        "created_at",
    )
    list_filter = ("status", "check_in")
    search_fields = ("name", "phone", "email", "site__name")
    readonly_fields = ("reservation_code", "created_at")