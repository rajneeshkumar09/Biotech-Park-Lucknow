from django.db import models

# Create your models here.

class Feedback(models.Model):
    title = models.CharField(max_length=50)
    desc = models.CharField(max_length=150)
    feedtype = models.CharField(max_length=255)
    sid = models.CharField(max_length=30)