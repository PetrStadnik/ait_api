from django.urls import path

app_name = 'api'
from . import views
urlpatterns = [
    path("info", views.info, name="info"),
]