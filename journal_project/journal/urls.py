from django.urls import path
from . import views

app_name = "journal"

urlpatterns = [
    path("", views.list_entries, name="list_entries"),
    path("add/", views.add_entry, name="add_entry"),
    path("<int:pk>/edit/", views.edit_entry, name="edit_entry"),
    path("<int:pk>/delete/", views.delete_entry, name="delete_entry"),
]
