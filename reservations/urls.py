from django.urls import path

from reservations.apps import ReservationsConfig
from reservations.views import (AboutPageView, ContactsView, FeedbackView, MainPageView,
                                MissionView, PersonalAccountView,
                                CreateReservationView, DeleteReservationView,
                                ReservationListView, UpdateReservationView,
                                ServicesView, TeamView, HistoryView, restaurant_info_view, team_management_view)

app_name = ReservationsConfig.name

urlpatterns = [
    path("", MainPageView.as_view(), name="main"),
    path("contacts/", ContactsView.as_view(), name="contacts"),
    path("feedback/", FeedbackView.as_view(), name="feedback"),
    path("about/", AboutPageView.as_view(), name="about"),
    path("services/", ServicesView.as_view(), name="services"),
    path("mission/", MissionView.as_view(), name="mission"),
    path("history/", HistoryView.as_view(), name="history"),
    path("team/", TeamView.as_view(), name="team"),
    path("reservation/", ReservationListView.as_view(), name="reservation_list"),
    path(
        "reservation/create/",
        CreateReservationView.as_view(),
        name="reservation_create",
    ),
    path(
        "reservation/<int:pk>/update/",
        UpdateReservationView.as_view(),
        name="reservation_update",
    ),
    path(
        "reservation/<int:pk>/delete/",
        DeleteReservationView.as_view(),
        name="reservation_delete",
    ),
    path(
        "personal_account/", PersonalAccountView.as_view(), name="personal_account"
    ),
    path('restaurant-info/', restaurant_info_view, name='restaurant_info'),
    path('team-management/', team_management_view, name='team_management'),
]