from django.urls import path

from . import views

urlpatterns = [
    path("live/", views.create_session),
    path("live/<str:code>/", views.session_info),
    path("live/<str:code>/host/", views.host_state),
    path("live/<str:code>/host/<str:action>/", views.host_action),
    path("live/<str:code>/join/", views.join),
    path("live/<str:code>/play/", views.play_state),
    path("live/<str:code>/answer/", views.answer),
    path("live/<str:code>/done/", views.done),
]
