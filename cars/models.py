from django.db import models
from django.contrib.auth.models import User


# Create your models here.

class Brand(models.Model):
    name = models.CharField(max_length=64)
    logo = models.ImageField(upload_to="brands/")
    
    def __str__(self):
        return self.name
    
    
class CarModel(models.Model):
    name = models.CharField(max_length=64)
    brand = models.ForeignKey(Brand, on_delete=models.PROTECT)
    
    def __str__(self):
        return f"{self.brand} {self.name}"

class Car(models.Model):
    
    ENGINE_CHOICES = (
        ('petrol', 'Petrol'),
        ('diesel', 'Diesel'),
        ('hybrid', 'Hybrid'),
        ('plug-in-hybrid', 'Plug-in Hybrid'),
        ('electric', 'Electric'),
    )
        
    
    TRANSMISSION_CHOICES = (
        ('automatic', 'Automatic'),
        ('manual', 'Manual'),
        ('CVT', 'CVT')
    )
    
    DRIVETRAIN_CHOICES = (
        ('FWD', 'FWD'),
        ('AWD', 'AWD'),
        ('RWD', 'RWD'),
        ('4WD', '4WD')
    )
    
    WHEEL_CHOICES = (
        ('right', 'Right'),
        ('left', 'Left'),
    )
    
    VEHICLE_STATUS_CHOICES = (
        ('new', 'New'),
        ('used', 'Used')
    )
    
    CONDITION_CHOICES = (
        ('excellent', 'Excellent'),
        ('good', 'Good'),
        ('fair', 'Fair'),
        ('poor', 'Poor'),
    )
    
    
    model = models.ForeignKey(CarModel, on_delete=models.PROTECT)
    year = models.IntegerField()
    mileage = models.PositiveIntegerField()
    engine_type = models.CharField(choices=ENGINE_CHOICES, max_length=20)
    engine_displacement = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)
    transmission = models.CharField(choices=TRANSMISSION_CHOICES, max_length=32)
    drivetrain = models.CharField(choices=DRIVETRAIN_CHOICES, max_length=5)
    color = models.CharField(max_length=20)
    steering_wheel = models.CharField(choices=WHEEL_CHOICES, max_length=10)
    vehicle_status = models.CharField(choices=VEHICLE_STATUS_CHOICES, max_length=10)
    condition = models.CharField(choices=CONDITION_CHOICES, max_length=15)
    
    
    def __str__(self):
        return f"{self.model} {self.year}"
    
    

class Listing(models.Model):
    
    STATUS_CHOICES = (
        ('active', 'Active'),
        ('sold', 'Sold'),
        ('archived', 'Archived'),
    )
    
    car = models.OneToOneField(Car, on_delete=models.CASCADE)
    seller = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    price = models.DecimalField(max_digits=15, decimal_places=2)
    country = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    status = models.CharField(choices=STATUS_CHOICES, max_length=10)
    description = models.TextField()
    views_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return f"{self.car} - {self.seller}"
    

class CarImage(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE)
    image = models.ImageField(upload_to="cars/")
    
    def __str__(self):
        return str(self.listing)
    
    
