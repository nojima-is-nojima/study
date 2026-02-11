from django.db import models


class StudyRecord(models.Model):
    date = models.DateField(auto_now_add=True)
    subject = models.CharField(max_length=100)
    hours = models.FloatField()
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.date}-{self.subject}({self.hours}h)"


# Create your models here.
