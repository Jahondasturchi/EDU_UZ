from django.urls import path

from . import views

urlpatterns = [
    path("subjects/", views.subject_list),
    path("subjects/<slug:slug>/grades/<int:grade>/", views.plan_list),
    path("plans/<int:pk>/", views.plan_detail),
    path("lessons/<int:pk>/", views.lesson_detail),
]
