from django.db import models

# Create your models here.

class Books_trader(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    price = models.BigIntegerField()
    desc = models.CharField(max_length=1000)
    image = models.CharField(max_length=1000)
    created_at = models.TimeField(auto_now=True)
    
    def __str__(self):
        return self.title