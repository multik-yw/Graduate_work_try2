
from django import forms
from django.forms import ModelForm

from reservations.models import Booking, DiningEstablishment, RestaurantInfo, TeamMember


class BaseFormMixin:
    """Базовый миксин для стилизации форм."""
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name, field in self.fields.items():
            field.widget.attrs["class"] = "form-control"


class NewRestaurantForm(BaseFormMixin, ModelForm):
    """Форма для добавления нового ресторана."""

    class Meta:
        model = DiningEstablishment
        fields = "__all__"


class TableReservationForm(ModelForm):
    """Форма для резервирования столика."""

    class Meta:
        """Настройка виджетов для формы резервирования столика."""

        model = Booking
        fields = ["owner", "table", "reserved_at", "customer_name", "customer_contact"]
        widgets = {
            "reserved_at": forms.DateTimeInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Выберите дату и время",
                    "type": "datetime-local",  # Для выбора даты и времени
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super(TableReservationForm, self).__init__(*args, **kwargs)
        self.fields["table"].widget.attrs.update({"class": "form-control"})
        self.fields["customer_name"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Введите имя для бронирования",
            }
        )
        self.fields["customer_contact"].widget.attrs.update(
            {
                "class": "form-control",
                "placeholder": "Введите контактный номер телефона",
            }
        )
        self.fields["owner"].widget.attrs.update({"class": "form-control"})


class RestaurantInfoForm(forms.ModelForm):
    class Meta:
        model = RestaurantInfo
        fields = ['description', 'mission']

class TeamMemberForm(forms.ModelForm):
    class Meta:
        model = TeamMember
        fields = ['name', 'position', 'photo']
