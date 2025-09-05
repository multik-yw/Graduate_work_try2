from django.contrib.auth.models import AbstractUser
from django.db import models

NULLABLE_OPTIONS = {"blank": True, "null": True}


class User(AbstractUser):
    """Модель пользователя с кастомизированными полями."""

    username = None
    email = models.EmailField(
        unique=True,
        verbose_name="Электронная почта",
        help_text="Введите Вашу электронную почту.",
    )
    first_name = models.CharField(
        max_length=50, verbose_name="Имя", help_text="Введите Ваше имя."
    )
    last_name = models.CharField(
        max_length=50, verbose_name="Фамилия", help_text="Введите Вашу фамилию."
    )
    phone_number = models.CharField(
        max_length=35,
        verbose_name="Телефон",
        help_text="Введите Ваш номер телефона.",
        **NULLABLE_OPTIONS,
    )

    avatar = models.ImageField(
        upload_to="users/avatars/",
        verbose_name="Аватар",
        **NULLABLE_OPTIONS,
        help_text="Загрузите изображение Вашего аватара",
    )

    token = models.CharField(max_length=100, verbose_name="Токен", **NULLABLE_OPTIONS)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    def __str__(self):
        """Возвращает строковое представление пользователя."""
        return self.email

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        permissions = [
            ("can_block_user", "Может блокировать пользователя"),
        ]
