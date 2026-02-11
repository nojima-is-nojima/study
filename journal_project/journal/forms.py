from django import forms
from .models import JournalEntry


class JournalEntryForm(forms.ModelForm):
    class Meta:
        model = JournalEntry
        fields = ["title", "content"]
        widgets = {
            "title": forms.TextInput(
                attrs={
                    "class": "w-full rounded-lg border px-3 py-2",
                    "placeholder": "タイトル",
                }
            ),
            "content": forms.Textarea(
                attrs={
                    "class": "w-full rounded-lg border px-3 py-2 h-48",
                    "placeholder": "本文",
                    "rows": 10,
                }
            ),
        }
