from django.contrib.auth.forms import (
    PasswordResetForm,
    SetPasswordForm,
    UserChangeForm,
    UserCreationForm,
)
from django.forms import ModelForm
from django.urls import reverse_lazy
from django.utils.safestring import mark_safe
from django.utils.translation import gettext_lazy as _

from reservations.forms import BaseFormMixin
from users.models import User


class UserRegistrationForm(BaseFormMixin, UserCreationForm):
    """Форма для регистрации нового пользователя."""

    class Meta:
        model = User
        fields = ("email", "first_name", "phone_number", "password1", "password2")
        labels = {
            "password1": "Пароль",
            "password2": "Подтверждение пароля",
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["password1"].help_text = mark_safe(
            "* Ваш пароль должен содержать как минимум 8 символов.<br>"
            "* Ваш пароль не может быть слишком похож на другую Вашу личную информацию.<br>"
            "* Ваш пароль не может быть часто используемым паролем.<br>"
            "* Ваш пароль не может состоять только из цифр."
        )
        self.fields["password2"].help_text = _(
            "Введите пароль ещё раз для подтверждения."
        )

        self.fields["password1"].error_messages = {
            "password_too_short": _("Пароль должен содержать минимум 8 символов."),
            "password_too_similar": _(
                "Пароль не должен быть похож на другую информацию."
            ),
            "password_too_common": _("Пароль не должен быть часто используемым."),
            "password_entirely_numeric": _("Пароль не может состоять только из цифр."),
        }

        # Применяем метки на русском языке
        for field_name, label in self.Meta.labels.items():
            self.fields[field_name].label = label


class UserProfileForm(BaseFormMixin, UserChangeForm):
    """Форма для изменения данных пользователя."""

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "email",
            "password",
            "phone_number",
            "avatar",
        )


class UserEditForm(BaseFormMixin, ModelForm):
    """Форма для редактирования профиля пользователя."""

    class Meta:
        model = User
        fields = (
            "first_name",
            "last_name",
            "email",
            "password",
            "phone_number",
            "avatar",
        )
        success_url = reverse_lazy("users:user_list")


class PasswordResetRequestForm(PasswordResetForm):
    """Форма для запроса восстановления пароля."""

    class Meta:
        labels = {
            "email": "Электронная почта",
        }

    def __init__(self, *args, **kwargs):
        """Обновление стилей формы."""
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update(
                {"class": "form-control", "autocomplete": "off"}
            )

        # Применяем метки на русском языке
        for field_name, label in self.Meta.labels.items():
            self.fields[field_name].label = label


class NewPasswordForm(SetPasswordForm):
    """Форма для установки нового пароля после подтверждения."""

    class Meta:
        labels = {
            "new_password1": "Новый пароль",
            "new_password2": "Подтверждение нового пароля",
        }

    def __init__(self, *args, **kwargs):
        """Обновление стилей формы."""
        super().__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs.update(
                {"class": "form-control", "autocomplete": "off"}
            )
            self.fields["new_password1"].help_text = mark_safe(
                "* Ваш пароль должен содержать как минимум 8 символов.<br>"
                "* Ваш пароль не может быть слишком похож на другую Вашу личную информацию.<br>"
                "* Ваш пароль не может быть часто используемым паролем.<br>"
                "* Ваш пароль не может состоять только из цифр."
            )
            self.fields["new_password2"].help_text = _(
                "Введите новый пароль ещё раз для подтверждения."
            )

            self.fields["new_password1"].error_messages = {
                "password_too_short": _("Пароль должен содержать минимум 8 символов."),
                "password_too_similar": _(
                    "Пароль не должен быть похож на другую информацию."
                ),
                "password_too_common": _("Пароль не должен быть часто используемым."),
                "password_entirely_numeric": _(
                    "Пароль не может состоять только из цифр."
                ),
            }

        for field_name, label in self.Meta.labels.items():
            self.fields[field_name].label = label
