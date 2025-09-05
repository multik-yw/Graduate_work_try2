import secrets

from django.contrib.auth.views import PasswordResetConfirmView, PasswordResetView
from django.contrib.messages.views import SuccessMessageMixin
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView

from config.settings import EMAIL_HOST_USER
from users.forms import PasswordResetRequestForm, UserRegistrationForm, NewPasswordForm
from users.models import User


class UserCreateView(CreateView):
    """Представление для регистрации нового пользователя."""

    model = User
    form_class = UserRegistrationForm
    success_url = reverse_lazy("users:login")

    def form_valid(self, form):
        """Обработка валидной формы регистрации."""
        user = form.save(
            commit=False
        )  # Сохраняем пользователя, но не активируем его сразу
        user.is_active = False  # Делаем пользователя неактивным до подтверждения
        token = secrets.token_hex(16)  # Генерируем уникальный токен
        user.token = token  # Присваиваем токен пользователю
        user.save()  # Сохраняем пользователя в БД

        # Формируем ссылку для подтверждения электронной почты
        host = self.request.get_host()
        confirmation_url = f"http://{host}/users/email-confirm/{token}/"

        # Отправляем письмо с подтверждением
        send_mail(
            subject="Подтверждение почты на сайте ресторана 'Top's Restaurant'",
            message=(
                f"Здравствуйте! Спасибо за регистрацию на сайте 'Top's Restaurant'! "
                f"Чтобы подтвердить Вашу электронную почту, пожалуйста, перейдите по следующей ссылке: {confirmation_url}"
            ),
            from_email=EMAIL_HOST_USER,
            recipient_list=[user.email],
        )
        return super().form_valid(form)


def email_verification(request, token):
    """Подтверждение электронной почты пользователя по токену."""
    user = get_object_or_404(User, token=token)  # Получаем пользователя по токену
    user.is_active = True  # Активируем пользователя
    user.save()  # Сохраняем изменения
    return redirect(reverse("users:login"))  # Перенаправляем на страницу входа


class UserForgotPasswordView(SuccessMessageMixin, PasswordResetView):
    """Представление для сброса пароля по электронной почте."""

    form_class = PasswordResetRequestForm
    template_name = "users/user_password_reset.html"
    success_url = reverse_lazy("users:login")
    success_message = (
        "Инструкция по восстановлению пароля была отправлена на Вашу электронную почту."
    )
    email_template_name = "users/password_reset_mail.html"

    def get_context_data(self, **kwargs):
        """Добавление дополнительного контекста в шаблон."""
        context = super().get_context_data(**kwargs)
        context["title"] = "Восстановление пароля"
        return context


class UserPasswordResetConfirmView(SuccessMessageMixin, PasswordResetConfirmView):
    """Представление для установки нового пароля."""

    form_class = NewPasswordForm
    template_name = "users/user_password_set_new.html"
    success_url = reverse_lazy("users:login")
    success_message = "Пароль успешно изменен. Теперь Вы можете войти в систему."

    def get_context_data(self, **kwargs):
        """Добавление дополнительного контекста в шаблон."""
        context = super().get_context_data(**kwargs)
        context["title"] = "Установка нового пароля"
        return context
