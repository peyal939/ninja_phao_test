from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("create/", views.item_create, name="item_create"),
    path("update/<int:pk>/", views.item_update, name="item_update"),
    path("delete/<int:pk>/", views.item_delete, name="item_delete"),
    path("iot-data/", views.iot_data, name="iot_data"),
]
