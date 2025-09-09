from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import (
    CreateView,
    DeleteView,
    ListView,
    TemplateView,
    UpdateView,
)

from reservations.forms import TableReservationForm, RestaurantInfoForm, TeamMemberForm
from reservations.models import Booking, DiningEstablishment, RestaurantInfo, TeamMember


def home(request):
    """Отображение главной страницы."""
    return render(request, "home.html")


class ContactsView(TemplateView):
    """Представление страницы контактов."""

    template_name = "reservations/contacts.html"

    def post(self, request, *args, **kwargs):
        """Обработка POST-запроса для отправки обратной связи."""
        if request.method == "POST":
            name = request.POST.get("name")
            messages.success(
                request, f"Спасибо, {name}! Ваше сообщение успешно отправлено."
            )
            return redirect("reservations:contacts")
        return render(request, self.template_name)


class FeedbackView(TemplateView):
    """Представление страницы обратной связи."""

    template_name = "reservations/feedback.html"


class MainPageView(ListView):
    """Представление главной страницы ресторана."""

    model = DiningEstablishment
    template_name = "reservations/main.html"


class AboutPageView(ListView):
    """Представление страницы о ресторане."""

    model = DiningEstablishment
    template_name = "reservations/about.html"


class ReservationListView(ListView):
    """Представление списка бронирований."""

    model = Booking
    template_name = "reservations/reservation_list.html"
    context_object_name = "reservations"
    success_url = reverse_lazy("reservations:reservation_list")
    form_class = TableReservationForm

    def get_object(self, queryset=None):
        """Получение объекта бронирования для редактирования."""
        self.object = super().get_object(queryset)
        if self.request.user == self.object.owner:
            return self.object
        raise PermissionDenied("У Вас нет прав для доступа к этому бронированию.")

    def get_context_data(self, **kwargs):
        """Добавление данных в контекст шаблона."""
        context = super().get_context_data(**kwargs)
        context["form"] = TableReservationForm()
        return context

    def post(self, request, *args, **kwargs):
        """Обработка POST-запроса для создания нового бронирования."""
        form = self.form_class(request.POST)

        if form.is_valid():
            reservation = form.save(commit=False)

            if reservation.reserved_at and reservation.reserved_at < timezone.now():
                messages.error(
                    request,
                    "Дата бронирования не может быть в прошлом. Пожалуйста, выберите другое время.",
                )
                return self.get(request, *args, **kwargs)

            start_time = reservation.reserved_at
            end_time = start_time + timedelta(minutes=60)

            if (
                Booking.objects.filter(reserved_at__range=(start_time, end_time))
                .exclude(id=reservation.id)
                .exists()
            ):
                messages.error(
                    request,
                    "К сожалению, на это время уже занято. Выберите другой стол или дату.",
                )
                return self.get(request, *args, **kwargs)

            reservation.save()
            messages.success(request, "Ваше бронирование успешно зарегистрировано!")
            return redirect(self.success_url)

        messages.error(request, "Пожалуйста, исправьте ошибки в форме.")
        return self.get(request, *args, **kwargs)

    def get_queryset(self):
        """Фильтрация и сортировка бронирований."""
        now = timezone.now()
        in_progress_time = now - timedelta(minutes=60)
        return Booking.objects.filter(reserved_at__gte=in_progress_time).order_by(
            "table", "reserved_at"
        )


class CreateReservationView(CreateView):
    """Представление для создания нового бронирования."""

    model = Booking
    form_class = TableReservationForm
    template_name = "reservations/reservation_list.html"
    success_url = reverse_lazy("reservations:reservation_list")


class UpdateReservationView(UpdateView, LoginRequiredMixin):
    """Представление для редактирования существующего бронирования."""

    model = Booking
    form_class = TableReservationForm
    template_name = "reservations/reservation_list.html"
    context_object_name = "reservation"
    success_url = reverse_lazy("reservations:personal_account")

    def get_object(self, queryset=None):
        """Получение объекта для редактирования."""
        reservation = super().get_object(queryset)
        if self.request.user != reservation.owner:
            raise PermissionDenied("Вы не можете редактировать это бронирование.")
        return reservation

    def get_context_data(self, **kwargs):
        """Добавление данных в контекст шаблона."""
        context = super().get_context_data(**kwargs)
        context["from_personal_account"] = True
        return context

    def form_valid(self, form):
        """Обработка данных формы при успешной валидации."""
        reservation = form.save(commit=False)

        if reservation.reserved_at and reservation.reserved_at < timezone.now():
            messages.error(self.request, "Дата бронирования не может быть в прошлом.")
            return self.form_invalid(form)

        start_time = reservation.reserved_at
        end_time = start_time + timedelta(minutes=60)

        if (
            Booking.objects.filter(reserved_at__range=(start_time, end_time))
            .exclude(id=reservation.id)
            .exists()
        ):
            messages.error(self.request, "К сожалению, на это время уже занято.")
            return self.form_invalid(form)

        reservation.save()
        messages.success(self.request, "Бронирование успешно обновлено!")
        return super().form_valid(form)


class DeleteReservationView(DeleteView):
    """Представление для удаления бронирования."""

    model = Booking
    success_url = reverse_lazy("reservations:personal_account")

    def get_object(self, queryset=None):
        """Получение объекта для удаления."""
        self.object = super().get_object(queryset)
        if self.request.user == self.object.owner:
            return self.object
        raise PermissionDenied("У Вас нет прав для удаления этого бронирования.")


class PersonalAccountView(ListView):
    """Представление личного кабинета пользователя."""

    model = Booking
    template_name = "reservations/personal_account.html"

    def get_queryset(self):
        """Фильтрация бронирований по владельцу."""
        return Booking.objects.filter(owner=self.request.user).order_by(
            "reserved_at", "table"
        )


class ServicesView(TemplateView):
    """Представление страницы услуг."""

    template_name = "reservations/services.html"


class MissionView(TemplateView):
    """Представление страницы миссии и ценностей."""

    template_name = "reservations/mission.html"


class TeamView(TemplateView):
    """Представление страницы команды."""

    template_name = "reservations/team.html"


class HistoryView(TemplateView):
    """Представление страницы истории."""

    template_name = "reservations/history.html"


def restaurant_info_view(request):
    restaurant_info = RestaurantInfo.objects.first()
    if request.method == "POST":
        form = RestaurantInfoForm(request.POST, instance=restaurant_info)
        if form.is_valid():
            form.save()
            return redirect("reservations:restaurant_info")
    else:
        form = RestaurantInfoForm(instance=restaurant_info)
    return render(request, "reservations/restaurant_info.html", {"form": form})


def team_management_view(request):
    team_members = TeamMember.objects.all()
    if request.method == "POST":
        form = TeamMemberForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("reservations:team_management")
    else:
        form = TeamMemberForm()
    return render(
        request,
        "reservations/team_management.html",
        {"team_members": team_members, "form": form},
    )
