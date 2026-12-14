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

    # 事前予約する貸出備品（数量）
    gear_tent = forms.IntegerField(
        label="テント（1張 ¥1,500）",
        min_value=0,
        max_value=10,
        initial=0,
        required=False,
    )
    gear_tarp = forms.IntegerField(
        label="タープ（1張 ¥800）",
        min_value=0,
        max_value=10,
        initial=0,
        required=False,
    )
    gear_firewood = forms.IntegerField(
        label="焚火の木（1束 ¥600）",
        min_value=0,
        max_value=30,
        initial=0,
        required=False,
    )
    gear_table = forms.IntegerField(
        label="テーブル（1台 ¥500）",
        min_value=0,
        max_value=10,
        initial=0,
        required=False,
    )
    gear_chair = forms.IntegerField(
        label="チェア（1脚 ¥300）",
        min_value=0,
        max_value=20,
        initial=0,
        required=False,
    )
    gear_power_station = forms.IntegerField(
        label="ポータブル電源（1台 ¥1,200）",
        min_value=0,
        max_value=10,
        initial=0,
        required=False,
    )
    gear_lantern = forms.IntegerField(
        label="LEDランタン（1個 ¥300）",
        min_value=0,
        max_value=20,
        initial=0,
        required=False,
    )

    def clean(self):
        cleaned_data = super().clean()
        site = cleaned_data.get("site")
        check_in = cleaned_data.get("check_in")
        check_out = cleaned_data.get("check_out")
        people = cleaned_data.get("people")

        gear_fields = [
            "gear_tent",
            "gear_tarp",
            "gear_firewood",
            "gear_table",
            "gear_chair",
            "gear_power_station",
            "gear_lantern",
        ]
        for field_name in gear_fields:
            val = cleaned_data.get(field_name)
            if val is None:
                cleaned_data[field_name] = 0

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