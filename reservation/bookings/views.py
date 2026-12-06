from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm
from .models import Booking, Site


def reservation_create(request):
    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            site_id = form.cleaned_data["site"].pk
            check_in = form.cleaned_data["check_in"]
            check_out = form.cleaned_data["check_out"]

            with transaction.atomic():
                site = Site.objects.select_for_update().get(pk=site_id)

                overlapping_booking = Booking.objects.filter(
                    site=site,
                    status=Booking.Status.CONFIRMED,
                    check_in__lt=check_out,
                    check_out__gt=check_in,
                ).exists()

                if overlapping_booking:
                    form.add_error(
                        "site",
                        "選択した日程はすでに予約されています。別の区画か日程を選んでください。",
                    )
                else:
                    booking = form.save(commit=False)
                    booking.site = site
                    booking.status = Booking.Status.CONFIRMED
                    booking.save()

                    return redirect(
                        "bookings:complete",
                        code=booking.reservation_code,
                    )
    else:
        form = BookingForm()

    return render(request, "bookings/reservation_form.html", {"form": form})


def reservation_complete(request, code):
    booking = get_object_or_404(Booking, reservation_code=code)

    return render(
        request,
        "bookings/confirmation.html",
        {"booking": booking},
    )