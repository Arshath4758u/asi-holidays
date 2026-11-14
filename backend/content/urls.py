from django.urls import path

from .views import FAQView, PolicyListView, SiteSettingsView

urlpatterns = [
    path("site/", SiteSettingsView.as_view()),
    path("policies/", PolicyListView.as_view()),
    path("faq/", FAQView.as_view()),
]
