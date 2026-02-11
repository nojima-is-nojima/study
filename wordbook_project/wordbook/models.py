from django.db import models

class Word(models.Model):
    english = models.CharField(max_length=100,unique=True)
    meaning = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    mastered = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.english}-{self.meaning}"
