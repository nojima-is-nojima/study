from django import forms
from .models import StudyRecord


class StudyRecordForm(forms.ModelForm):
    class Meta:
        model = StudyRecord
        fields = ["subject", "hours", "notes"]
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 3}),
        }
