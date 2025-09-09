from django.db import models
from users.models import User

NULLABLE_OPTIONS = {"blank": True, "null": True}


class DiningEstablishment(models.Model):
    """Модель для ресторана."""

    name = models.CharField(
        max_length=50,
        verbose_name="Название заведения",
        help_text="Введите название заведения",
    )
    description = models.TextField(
        verbose_name="Описание", help_text="Введите подробное описание"
    )
    history = models.TextField(
        verbose_name="История заведения",
        help_text="Введите историю заведения",
        **NULLABLE_OPTIONS,
    )
    mission = models.TextField(
        verbose_name="Миссия и ценности",
        help_text="Опишите миссию и ценности заведения",
        **NULLABLE_OPTIONS,
    )
    owner = models.ForeignKey(
        User,
        verbose_name="Владелец",
        help_text="Выберите владельца заведения",
        **NULLABLE_OPTIONS,
        on_delete=models.SET_NULL,
    )

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Ресторан"
        verbose_name_plural = "Рестораны"
        ordering = ["name"]


class DiningTable(models.Model):
    """Модель для столов."""

    number = models.IntegerField(unique=True, verbose_name="Номер стола")
    capacity = models.IntegerField(verbose_name="Вместимость стола")
    is_available = models.BooleanField(default=True, verbose_name="Стол доступен")
    owner = models.ForeignKey(
        User,
        verbose_name="Владелец стола",
        help_text="Укажите владельца стола",
        **NULLABLE_OPTIONS,
        on_delete=models.SET_NULL,
    )

    def __str__(self):
        return f"Стол №{self.number} (Вместимость: {self.capacity})"


class Booking(models.Model):
    """Модель для бронирования столиков."""

    table = models.ForeignKey(
        DiningTable, on_delete=models.CASCADE, verbose_name="Столик"
    )
    reserved_at = models.DateTimeField(verbose_name="Дата и время бронирования")
    customer_name = models.CharField(max_length=100, verbose_name="Имя клиента")
    customer_contact = models.CharField(
        max_length=100, verbose_name="Контактная информация"
    )
    owner = models.ForeignKey(
        User,
        verbose_name="Пользователь",
        **NULLABLE_OPTIONS,
        on_delete=models.SET_NULL,
    )

    def __str__(self):
        return f"Бронирование для {self.customer_name} на {self.reserved_at} за столиком {self.table}"

    class Meta:
        verbose_name = "Бронирование"
        verbose_name_plural = "Бронирования"
        ordering = ["reserved_at"]


class RestaurantInfo(models.Model):
    """Модель для хранения информации о ресторане."""
    description = models.TextField(verbose_name="Описание ресторана")
    mission = models.TextField(verbose_name="Миссия и ценности")

    def __str__(self):
        return "Информация о ресторане"


class TeamMember(models.Model):
    """Модель для хранения информации о членах команды."""
    name = models.CharField(max_length=100, verbose_name="Имя")
    position = models.CharField(max_length=100, verbose_name="Должность")
    photo = models.ImageField(upload_to='team_photos/', verbose_name="Фото")

    def __str__(self):
        return self.name
