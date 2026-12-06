from django.db import models


class Site(models.Model):
    name = models.CharField("区画名", max_length=100)
    capacity = models.PositiveIntegerField("定員")
    price_per_night = models.PositiveIntegerField("1泊料金")

    def __str__(self):
        return self.name