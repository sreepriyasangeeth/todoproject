from django.db import models

# Create your models here.
class Task(models.Model):
    title = models.CharField()
    description = models.TextField()
    due_date = models.DateField()
    status = models.CharField()