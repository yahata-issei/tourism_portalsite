from datetime import date, timedelta

from django.db import transaction
from django.shortcuts import get_object_or_404, redirect, render

from .forms import BookingForm
from .models import Booking, Site

PENDING_BOOKING_SESSION_KEY = "pending_booking_data"
BOOKING_HISTORY_SESSION_KEY = "booking_history_codes"
CALENDAR_DAYS = 14


def _build_preview_data(raw_data):
    if not raw_data:
        return None

    site = get_object_or_404(Site, pk=raw_data["site_id"])
    check_in = date.fromisoformat(raw_data["check_in"])
    check_out = date.fromisoformat(raw_data["check_out"])
    nights = max((check_out - check_in).days, 0)
    total_price = nights * site.price_per_night

    return {
        "site": site,
        "check_in": check_in,
        "check_out": check_out,
        "nights": nights,
        "total_price": total_price,
        "people": raw_data["people"],
        "name": raw_data["name"],
        "phone": raw_data["phone"],
        "email": raw_data["email"],
    }


def _get_session_bookings_with_totals(history_codes):
    if not history_codes:
        return []

    bookings_by_code = {
        str(booking.reservation_code): booking
        for booking in Booking.objects.select_related("site").filter(
            reservation_code__in=history_codes
        )
    }

    items = []
    for code in history_codes:
        booking = bookings_by_code.get(str(code))
        if not booking:
            continue
        nights = max((booking.check_out - booking.check_in).days, 0)
        total_price = nights * booking.site.price_per_night

        items.append(
            {
                "booking": booking,
                "nights": nights,
                "total_price": total_price,
            }
        )
    return items


def _build_availability_calendar(days=CALENDAR_DAYS):
    today = date.today()
    dates = [today + timedelta(days=offset) for offset in range(days)]
    end_date = dates[-1] + timedelta(days=1)

    sites = list(Site.objects.order_by("name"))
    confirmed_bookings = Booking.objects.filter(
        status=Booking.Status.CONFIRMED,
        check_in__lt=end_date,
        check_out__gt=today,
    ).values_list("site_id", "check_in", "check_out")

    booked_map = {}
    for site_id, check_in, check_out in confirmed_bookings:
        booked_map.setdefault(site_id, []).append((check_in, check_out))

    rows = []
    for site in sites:
        site_intervals = booked_map.get(site.pk, [])
        cells = []
        for target_day in dates:
            is_booked = any(
                check_in <= target_day < check_out
                for check_in, check_out in site_intervals
            )
            cells.append(
                {
                    "date": target_day,
                    "is_available": not is_booked,
                }
            )
        rows.append(
            {
                "site": site,
                "cells": cells,
            }
        )

    return {
        "dates": dates,
        "rows": rows,
        "days": days,
    }


def reservation_create(request):
    if request.method == "POST":
        form = BookingForm(request.POST)

        if form.is_valid():
            pending_payload = {
                "site_id": form.cleaned_data["site"].pk,
                "check_in": form.cleaned_data["check_in"].isoformat(),
                "check_out": form.cleaned_data["check_out"].isoformat(),
                "people": form.cleaned_data["people"],
                "name": form.cleaned_data["name"],
                "phone": form.cleaned_data["phone"],
                "email": form.cleaned_data["email"],
            }

            request.session[PENDING_BOOKING_SESSION_KEY] = pending_payload
            return redirect("bookings:confirm")
    else:
        pending_data = request.session.get(PENDING_BOOKING_SESSION_KEY)
        if pending_data:
            initial_data = {
                "site": pending_data.get("site_id"),
                "check_in": pending_data.get("check_in"),
                "check_out": pending_data.get("check_out"),
                "people": pending_data.get("people"),
                "name": pending_data.get("name"),
                "phone": pending_data.get("phone"),
                "email": pending_data.get("email"),
            }
            form = BookingForm(initial=initial_data)
        else:
            form = BookingForm()

    history_codes = request.session.get(BOOKING_HISTORY_SESSION_KEY, [])
    booking_history = _get_session_bookings_with_totals(history_codes)
    calendar = _build_availability_calendar()

    return render(
        request,
        "bookings/reservation_form.html",
        {
            "form": form,
            "booking_history": booking_history,
            "calendar": calendar,
        },
    )


def reservation_confirm(request):
    pending_data = request.session.get(PENDING_BOOKING_SESSION_KEY)
    if not pending_data:
        return redirect("bookings:create")

    preview = _build_preview_data(pending_data)
    error_message = None

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "back":
            return redirect("bookings:create")

        if action == "submit":
            site_id = preview["site"].pk
            check_in = preview["check_in"]
            check_out = preview["check_out"]

            with transaction.atomic():
                site = Site.objects.select_for_update().get(pk=site_id)

                overlapping_booking = Booking.objects.filter(
                    site=site,
                    status=Booking.Status.CONFIRMED,
                    check_in__lt=check_out,
                    check_out__gt=check_in,
                ).exists()

                if overlapping_booking:
                    error_message = (
                        "選択した日程はすでに予約されています。"
                        "「内容を修正する」から別の区画か日程を選び直してください。"
                    )
                else:
                    booking = Booking(
                        site=site,
                        check_in=check_in,
                        check_out=check_out,
                        people=preview["people"],
                        name=preview["name"],
                        phone=preview["phone"],
                        email=preview["email"],
                        status=Booking.Status.CONFIRMED,
                    )
                    booking.save()

                    code_str = str(booking.reservation_code)
                    request.session.pop(PENDING_BOOKING_SESSION_KEY, None)
                    history_codes = request.session.get(BOOKING_HISTORY_SESSION_KEY, [])
                    if code_str not in history_codes:
                        history_codes.insert(0, code_str)
                    request.session[BOOKING_HISTORY_SESSION_KEY] = history_codes

                    return redirect(
                        "bookings:complete",
                        code=booking.reservation_code,
                    )

    return render(
        request,
        "bookings/reservation_confirm.html",
        {
            "preview": preview,
            "error_message": error_message,
        },
    )


def reservation_complete(request, code):
    booking = get_object_or_404(Booking, reservation_code=code)
    nights = max((booking.check_out - booking.check_in).days, 0)
    total_price = nights * booking.site.price_per_night
    is_cancelled = booking.status == getattr(Booking.Status, "CANCELLED", "CANCELLED")

    return render(
        request,
        "bookings/confirmation.html",
        {
            "booking": booking,
            "nights": nights,
            "total_price": total_price,
            "is_cancelled": is_cancelled,
        },
    )


def reservation_cancel(request, code):
    booking = get_object_or_404(Booking, reservation_code=code)

    if request.method == "POST":
        cancelled_status = getattr(Booking.Status, "CANCELLED", "CANCELLED")
        if booking.status != cancelled_status:
            booking.status = cancelled_status
            booking.save(update_fields=["status"])

    return redirect("bookings:complete", code=booking.reservation_code)