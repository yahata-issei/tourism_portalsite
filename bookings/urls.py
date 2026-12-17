from django.urls import path

from . import views

app_name = "bookings"

urlpatterns = [
    path("", views.reservation_create, name="create"),
    path("confirm/", views.reservation_confirm, name="confirm"),
    path(
        "complete/<uuid:code>/",
        views.reservation_complete,
        name="complete",
    ),
    path(
        "cancel/<uuid:code>/",
        views.reservation_cancel,
        name="cancel",
    ),
]