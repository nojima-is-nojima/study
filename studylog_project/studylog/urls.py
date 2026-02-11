from django.urls import path
from . import views

app_name = "studylog"

urlpatterns = [
    path("", views.list_records, name="list_records"),
    path("add/", views.add_record, name="add_record"),
    path("<int:pk>/edit/", views.edit_record, name="edit_record"),
    path("<int:pk>delete/", views.delete_record, name="delete_record"),
]
