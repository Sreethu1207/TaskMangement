from django.contrib.auth.models import AbstractUser
from django.db import models


# Create your models here.
class Login(AbstractUser):
    is_user = models.BooleanField(default=False)


class UserRegistration(models.Model):
    user = models.OneToOneField(Login, on_delete=models.CASCADE, related_name='user')
    name = models.CharField(max_length=250)
    phone = models.IntegerField()


class Task(models.Model):
    user = models.ForeignKey(Login, on_delete=models.CASCADE, related_name='task')
    title = models.CharField(max_length=200)
    description=models.TextField()
    completed=models.BooleanField(default=False)
