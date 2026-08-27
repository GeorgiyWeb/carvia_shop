from django.contrib import admin
from .models import Brand, Model, Car, Listing, CarImage
# Register your models here.


admin.site.register(Brand)
admin.site.register(Model)
admin.site.register(Car)
admin.site.register(Listing)
admin.site.register(CarImage)