from django.contrib import admin
from .models import StudyRecord


@admin.register(StudyRecord)
class StudyRecordAdmin(admin.ModelAdmin):
    list_display = ("date", "hours")
    list_filter = ("date",)
    ordering = ("-date",)


# Register your models here.
