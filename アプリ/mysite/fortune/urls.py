from django.urls import path
from .views import today_fortune

urlpatterns = [path("", today_fortune, name="today_fortune")]
