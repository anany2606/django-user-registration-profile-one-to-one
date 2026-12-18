from django.contrib.auth.models import User
from django.db import models


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10)
    phone_no = models.CharField(max_length=15)
    adress = models.TextField(max_length=250)
    dob = models.DateField()

