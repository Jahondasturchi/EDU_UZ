from django.urls import path

from . import views

urlpatterns = [
    path("lessons/<int:pk>/material/", views.material_detail),
    path("lessons/<int:pk>/test/", views.test_detail),
]
