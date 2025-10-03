from django.db import models


# Create your models here.
class profile(models.Model):
    post=models.ImageField(upload_to='post/',blank=True)
    followers=models.BigIntegerField(blank=True)
    following=models.BigIntegerField(blank=True)

