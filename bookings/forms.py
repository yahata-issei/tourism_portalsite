from datetime import date

from django import forms
from django.core.validators import RegexValidator

from .models import Booking, Site

phone_validator = RegexValidator(
    regex=r"^[0-9\-]{10,15}$",
    message="電話番号は数字とハイフン（10〜15文字）で入力してください。",
)


class BookingForm(forms.Form):
    site = forms.ModelChoiceField(
        queryset=Site.objects.order_by("name"),
        label="区画・プラン",
        empty_label="区画を選択してください",
    )
    check_in = forms.DateField(
        label="チェックイン日",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    check_out = forms.DateField(
        label="チェックアウト日",
        widget=forms.DateInput(attrs={"type": "date"}),
    )
    people = forms.IntegerField(
        label="宿泊人数",
        min_value=1,
        max_value=6,
        initial=2,
        help_text="1区画につき6名まで利用できます。",
    )
    name = forms.CharField(
        label="予約者氏名",
        max_length=100,
    )
    phone = forms.CharField(
        label="電話番号",
        max_length=20,
        validators=[phone_validator],
        help_text="例：090-1234-5678",
    )
    email = forms.EmailField(
        label="メールアドレス",
        max_length=254,
    )

    def clean(self):
        cleaned_data = super().clean()
        site = cleaned_data.get("site")
        check_in = cleaned_data.get("check_in")
        check_out = cleaned_data.get("check_out")
        people = cleaned_data.get("people")

        if check_in and check_in < date.today():
            self.add_error("check_in", "過去の日付は選択できません。")

        if check_in and check_out and check_out <= check_in:
            self.add_error(
                "check_out",
                "チェックアウト日はチェックイン日より後の日付を指定してください。",
            )

        if site and people and people > site.capacity:
            self.add_error(
                "people",
                f"この区画の定員は{site.capacity}名までです。",
            )

        if site and check_in and check_out and check_out > check_in:
            overlapping = Booking.objects.filter(
                site=site,
                status=Booking.Status.CONFIRMED,
                check_in__lt=check_out,
                check_out__gt=check_in,
            ).exists()
            if overlapping:
                self.add_error(
                    None,
                    "指定した日程はすでに予約が入っています。別の日程または区画をお選びください。",
                )

        return cleaned_data