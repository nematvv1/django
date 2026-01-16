from django.db import models

# Create your models here.
class  Car(models.Model):
    model=models.CharField(max_length=20)
    brand=models.CharField(max_length=23)
    price=models.DecimalField(max_digits=10,decimal_places=2)
    color=models.CharField(max_length=20)
    desc=models.TextField(blank=True,null=True)
    year=models.IntegerField()
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    is_active=models.BooleanField(default=False)

class Book(models.Model):
    name=models.CharField(max_length=20)
    price=models.DecimalField(max_digits=10,decimal_places=3)
    year=models.IntegerField()
    aftor=models.CharField(30)

