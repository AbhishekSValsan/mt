from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone

class Medicine(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    stock = models.PositiveIntegerField(default=0)
    added_date = models.DateTimeField(default=timezone.now)

