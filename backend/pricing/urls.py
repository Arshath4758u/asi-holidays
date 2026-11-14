from django.urls import path

from .views import EstimateView, GroupQuoteView

urlpatterns = [
    path("pricing/estimate/", EstimateView.as_view()),
    path("pricing/group-quote/", GroupQuoteView.as_view()),
]
