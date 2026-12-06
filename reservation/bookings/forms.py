from django import forms

from .models import Booking, Site


class BookingForm(forms.ModelForm):
    class Meta:
        model = Booking
        fields = [
            "site",
            "check_in",
            "check_out",
            "people",
            "name",
            "phone",
            "email",
        ]
        widgets = {
            "check_in": forms.DateInput(attrs={"type": "date"}),
            "check_out": forms.DateInput(attrs={"type": "date"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["site"].queryset = Site.objects.order_by("name")
        self.fields["site"].label_from_instance = (
            lambda site: (
                f"{site.name}（定員{site.capacity}名・"
                f"1泊{site.price_per_night:,}円）"
            )
        )

    def clean(self):
        cleaned_data = super().clean()

        site = cleaned_data.get("site")
        check_in = cleaned_data.get("check_in")
        check_out = cleaned_data.get("check_out")
        people = cleaned_data.get("people")

        if check_in and check_out and check_out <= check_in:
            self.add_error("check_out", "チェックアウト日はチェックイン日より後にしてください。")

        if people is not None and people < 1:
            self.add_error("people", "人数は1名以上にしてください。")

        if site and people is not None and people > site.capacity:
            self.add_error("people", f"この区画の定員は{site.capacity}名です。")

        if site and check_in and check_out and check_out > check_in:
            overlapping_booking = Booking.objects.filter(
                site=site,
                status=Booking.Status.CONFIRMED,
                check_in__lt=check_out,
                check_out__gt=check_in,
            ).exists()

            if overlapping_booking:
                self.add_error(
                    "site",
                    "選択した日程はすでに予約されています。別の区画か日程を選んでください。",
                )

        return cleaned_data