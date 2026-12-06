from uuid import uuid4

from django.db import models


class Site(models.Model):
    name = models.CharField("区画名", max_length=100, unique=True)
    capacity = models.PositiveIntegerField("定員", default=6)
    price_per_night = models.PositiveIntegerField("1泊料金", default=1000)

    class Meta:
        ordering = ["name"]
        verbose_name = "区画"
        verbose_name_plural = "区画"

    def __str__(self):
        return self.name


class Booking(models.Model):
    class Status(models.TextChoices):
        CONFIRMED = "confirmed", "予約確定"
        CANCELLED = "cancelled", "キャンセル"

    reservation_code = models.UUIDField(
        "予約番号",
        default=uuid4,
        unique=True,
        editable=False,
    )
    site = models.ForeignKey(
        Site,
        verbose_name="区画",
        on_delete=models.PROTECT,
        related_name="bookings",
    )
    check_in = models.DateField("チェックイン")
    check_out = models.DateField("チェックアウト")
    people = models.PositiveSmallIntegerField("人数")
    name = models.CharField("氏名", max_length=100)
    phone = models.CharField("電話番号", max_length=20)
    email = models.EmailField("メールアドレス")
    status = models.CharField(
        "予約状態",
        max_length=12,
        choices=Status.choices,
        default=Status.CONFIRMED,
    )
    created_at = models.DateTimeField("予約日時", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "予約"
        verbose_name_plural = "予約"

    def __str__(self):
        return f"{self.site.name} - {self.reservation_code}"

    @property
    def nights(self):
        return (self.check_out - self.check_in).days

    @property
    def total_price(self):
        return self.nights * self.site.price_per_night