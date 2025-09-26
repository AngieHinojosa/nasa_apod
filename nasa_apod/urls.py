from django.urls import path
from .views import seleccionar_fecha

urlpatterns = [
    path("", seleccionar_fecha, name="seleccionar_fecha"),
]