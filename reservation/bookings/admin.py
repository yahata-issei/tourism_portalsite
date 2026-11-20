from django.contrib import admin
from .models import Booking, Campsite, Site


class SiteInline(admin.TabularInline):
    model = Site
    extra = 1


@admin.register(Campsite)
class CampsiteAdmin(admin.ModelAdmin):
    list_display = ("name", "location")
    search_fields = ("name", "location")
    inlines = [SiteInline]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("guest_name", "site", "check_in", "check_out")
    list_filter = ("check_in", "site__campsite")
    search_fields = ("guest_name", "guest_email")