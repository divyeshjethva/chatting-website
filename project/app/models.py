from django.db import models

# Create your models here.

class User(models.Model):
    name = models.CharField(max_length=50,default='name')
    email = models.EmailField(default='no email')
    bio = models.CharField(default='none')
    profile = models.ImageField(default='',upload_to='profile/')
    password = models.CharField(max_length=10)
    
    def __str__(self):
        return f'{self.name} | {self.email}'
    
class msg(models.Model):
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    msg = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)  # set once at creation
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f'{self.user.name} | {self.msg}'
    