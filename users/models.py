from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

# Create your models here.

def validate_phone(value):
    if not value:
        raise ValidationError("Phone number is required.")
    
    
    cleaned = ''.join(c for c in value if c.isdigit() or c == '+')
    
    
    if cleaned != value:
        raise ValidationError("Phone number can contain only digits and '+' symbol.")
    
    
    if len(cleaned) < 10:
        raise ValidationError("Phone number is too short (minimum 10 digits).")

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    phone = models.CharField(max_length=20, validators=[validate_phone]) 
    avatar = models.ImageField(upload_to="avatars/", blank=True, null=True)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.00)
    
    def __str__(self):
        return f"{self.user.username}'s profile"