from django.urls import path

from .views import CurrencyListView, DestinationDetailView, DestinationListView, FinderView

urlpatterns = [
    path("currencies/", CurrencyListView.as_view()),
    path("destinations/", DestinationListView.as_view()),
    path("destinations/<slug:slug>/", DestinationDetailView.as_view()),
    path("finder/", FinderView.as_view()),
]
