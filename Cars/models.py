from django.db import models

# Create your models here.

class Brands(models.Model):
    brandname = models.CharField(max_length=50)
    established_year = models.PositiveIntegerField()
    country = models.CharField(max_length=50)
    headquarter = models.CharField(max_length=100)
    parent_Organization  = models.CharField(max_length=100)
    
    def __str__(self):
        return self.brandname
    
class Cars(models.Model):
    modelname = models.CharField(max_length=100)
    brand = models.ForeignKey(Brands, on_delete=models.CASCADE, related_name="Car")
    varients = models.PositiveIntegerField()
    starting_price = models.PositiveIntegerField()
    car_type = models.CharField (max_length=100, choices=[
        ('SUV', 'SUV'),
        ('Sedan', 'Sedan'),
        ('CUV', 'CUV'),
        ('Hatchback', 'Hatchback'),
        ('Cupe','Cupe'),
        ('Off_Roader','Off-Roader')
    ])
    launch_year = models.PositiveIntegerField()
    features = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return self.modelname
    
    
    
    
    
    
