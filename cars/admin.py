from django.contrib import admin
from .models import Brand, CarModel, Car, Listing, CarImage
# Register your models here.


admin.site.register(Brand)
admin.site.register(CarModel)
admin.site.register(Car)
admin.site.register(Listing)
admin.site.register(CarImage)