from django.db import models

# Create your models here.

class post(models.Model):
    upload_image=models.ImageField(upload_to='post/',blank=True)
    caption=models.CharField(max_length=50)
    like=models.BigIntegerField(blank=True)
    command=models.CharField(blank=True)