from django.db import models

# Create your models here.
class To_Do_ListInfo(models.Model):
    note=models.CharField(max_length=300,)
    time=models.TimeField(default='00:00')
    status=models.CharField()

