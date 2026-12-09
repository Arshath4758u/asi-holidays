from django.urls import path

from .views import LoginView, LogoutView, MeView, RegisterView, SavedTripDetailView, SavedTripsView

urlpatterns = [
    path("account/register/", RegisterView.as_view()),
    path("account/login/", LoginView.as_view()),
    path("account/logout/", LogoutView.as_view()),
    path("account/me/", MeView.as_view()),
    path("account/saved/", SavedTripsView.as_view()),
    path("account/saved/<slug:slug>/", SavedTripDetailView.as_view()),
]
