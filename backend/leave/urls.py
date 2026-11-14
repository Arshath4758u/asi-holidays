from django.urls import path

from .views import LeavePlanView

urlpatterns = [
    path("leave-plan/", LeavePlanView.as_view()),
]
