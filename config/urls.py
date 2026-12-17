from django.contrib import admin
from django.urls import include, path

from . import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("booking/", include("bookings.urls")),
    path("access/", views.access_map, name="access"),
    path("about/", views.tosu_gaiyo, name="about"),
    path("spots/", views.kanko_detail, name="kanko-detail"),
    path("", views.home, name="home"),
]