from django.urls import path

from .views import BookCallView, ConsultantListView, ReviewListCreateView, SlotListView

urlpatterns = [
    path("consultants/", ConsultantListView.as_view()),
    path("reviews/", ReviewListCreateView.as_view()),
    path("call-slots/", SlotListView.as_view()),
    path("book-call/", BookCallView.as_view()),
]
