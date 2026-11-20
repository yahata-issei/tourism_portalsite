from django.db import models
from django.db.models import F, Q


class Site(models.Model):
    name = models.CharField("区画名", max_length=100)
    capacity = models.PositiveIntegerField("定員")
    price_per_night = models.PositiveIntegerField("1泊料金")

    def __str__(self):
        return self.name


class Booking(models.Model):
    site = models.ForeignKey(
        Site,
        on_delete=models.PROTECT,
        related_name="bookings",
        verbose_name="区画",
    )
    guest_name = models.CharField("予約者名", max_length=100)
    guest_email = models.EmailField("メールアドレス")
    check_in = models.DateField("チェックイン")
    check_out = models.DateField("チェックアウト")
    created_at = models.DateTimeField("予約日時", auto_now_add=True)

    class Meta:
        ordering = ["check_in"]
        constraints = [
            models.CheckConstraint(
                condition=Q(check_out__gt=F("check_in")),
                name="booking_checkout_after_checkin",
            ),
        ]

    def __str__(self):
        return f"{self.guest_name}: {self.site} ({self.check_in})"