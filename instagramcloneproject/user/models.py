from django.db import models

# Create your models here.
class instagram_users(models.Model):
    mobile_number=models.BigIntegerField()
    email_id=models.EmailField()
    full_name=models.CharField(max_length=50)
    user_name=models.CharField(max_length=50)
    password=models.CharField(max_length=8)
    profile_picture=models.ImageField(upload_to='post/')
    bio=models.CharField(max_length=500)
    follower=models.BigIntegerField(blank=True)
    followings=models.BigIntegerField(blank=True)
    post=models.ImageField(upload_to='post/',blank=True)
    

def __str__(self):
    return self.full_name