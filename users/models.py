from django.contrib.auth.models import AbstractUser, BaseUserManager
from django.db import models

NULLABLE_OPTIONS = {"blank": True, "null": True}


class UserManager(BaseUserManager):
    """Менеджер для модели User."""

    def create_user(self, email, password=None, **extra_fields):
        """Создает и возвращает пользователя с электронной почтой и паролем."""
        if not email:
            raise ValueError("Пользователи должны иметь адрес электронной почты.")
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """Создает и возвращает суперпользователя с электронной почтой и паролем."""
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Суперпользователь должен иметь is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Суперпользователь должен иметь is_superuser=True.")

        return self.create_user(email, password, **extra_fields)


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

    objects = UserManager()

    def __str__(self):
        """Возвращает строковое представление пользователя."""
        return self.email

    class Meta:
        verbose_name = "Пользователь"
        verbose_name_plural = "Пользователи"
        permissions = [
            ("can_block_user", "Может блокировать пользователя"),
        ]
