from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.
class CustomUser(AbstractUser):
    
    user_type = models.IntegerField(default=1)
    status = models.BooleanField(default=True)
    phone = models.CharField(max_length=15, blank=True)
    profile = models.ImageField(upload_to="image/",null=True )
    gender = models.CharField(max_length=10)
    age = models.PositiveSmallIntegerField(null=True)
    
class Categories(models.Model):
    
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    Category=models.CharField(max_length=255,null=True, blank=True)
    description=models.CharField(max_length=255,null=True, blank=True)


class Products(models.Model):
    
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE,null=True)
    name=models.CharField( max_length=150,null=True,blank=True)
    image = models.ImageField(upload_to="image/",null=True )
    description=models.CharField(max_length=255,null=True, blank=True)
    brand=models.CharField( max_length=150,null=True,blank=True)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    category=models.ForeignKey(Categories,on_delete=models.CASCADE,null=True)
    
    
class Cart(models.Model):
    user=models.ForeignKey(CustomUser,on_delete=models.CASCADE)
    product=models.ForeignKey(Products, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)

    
    
