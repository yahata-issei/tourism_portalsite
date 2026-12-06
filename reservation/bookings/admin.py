from django.contrib import admin
from .models import Site

@admin.register(Site)
class SiteAdmin(admin.ModelAdmin):
    list_display = ("name", "capacity", "price_per_night")
    search_fields = ("name",)