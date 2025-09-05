from django.contrib import admin

from .models import Booking, DiningEstablishment, DiningTable


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "owner",
        "table",
        "reserved_at",
        "customer_name",
        "customer_contact",
    )
    list_filter = (
        "table",
        "customer_name",
        "reserved_at",
    )
    search_fields = (
        "table",
        "customer_name",
        "reserved_at",
    )


@admin.register(DiningEstablishment)
class DiningEstablishmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "description", "history", "mission")
    list_filter = ("name",)
    search_fields = ("name",)


@admin.register(DiningTable)
class DiningTableAdmin(admin.ModelAdmin):
    list_display = ("id", "number", "capacity")
    list_filter = ("number",)
    search_fields = ("number",)