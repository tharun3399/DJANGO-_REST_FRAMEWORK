from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    phone_num=models.CharField(max_length=15, null=True)



# Create your models here.
