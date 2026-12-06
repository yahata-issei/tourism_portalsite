from django.urls import path

from . import views

app_name = "bookings"

urlpatterns = [
    path("", views.reservation_create, name="create"),
    path(
        "complete/<uuid:code>/",
        views.reservation_complete,
        name="complete",
    ),
]