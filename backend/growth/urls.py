from django.urls import path

from .views import OfferDetailView, OfferListView, PageSEOView, UnsubscribeView

urlpatterns = [
    path("seo/<slug:slug>/", PageSEOView.as_view()),
    path("offers/", OfferListView.as_view()),
    path("offers/<slug:slug>/", OfferDetailView.as_view()),
    path("unsubscribe/", UnsubscribeView.as_view()),
]
