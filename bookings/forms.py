import re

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
            "phone": forms.TextInput(
                attrs={
                    "type": "tel",
                    "placeholder": "例：090-1234-5678 または 0942-12-3456",
                }
            ),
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

    def clean_phone(self):
        raw_phone = (self.cleaned_data.get("phone") or "").strip()

        # 数字とハイフン（全角・半角）以外の文字が含まれていたらエラー
        if not re.fullmatch(r"[0-9０-９\-ー−]+", raw_phone):
            raise forms.ValidationError(
                "電話番号は数字とハイフンのみで入力してください。"
            )

        # 全角数字を半角に揃え、ハイフンを除去して桁数と番号帯をチェック
        normalized = raw_phone.translate(
            str.maketrans("０１２３４５６７８９ー−", "0123456789--")
        )
        digits = normalized.replace("-", "")

        # 日本の電話番号は0から始まる10桁（固定電話など）または11桁（携帯・IP電話など）
        if not re.fullmatch(r"0\d{9,10}", digits):
            raise forms.ValidationError(
                "有効な日本の電話番号（0から始まる10桁または11桁）を入力してください。"
            )

        # 携帯電話（070 / 080 / 090）とIP電話（050）は11桁必須
        if digits.startswith(("050", "070", "080", "090")) and len(digits) != 11:
            raise forms.ValidationError(
                "携帯電話番号・050番号は11桁で入力してください。"
            )

        # 存在しない先頭番号帯（000, 010 など）やすべて同じ数字のダミー番号を除外
        if digits.startswith(("00", "010")) or len(set(digits[1:])) == 1:
            raise forms.ValidationError(
                "実際に使用できる電話番号を入力してください。"
            )

        return normalized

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