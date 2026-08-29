from django.shortcuts import render
from .models import Listing

# Create your views here.


def listing_list(request):
    listings = Listing.objects.all()
    context = {
        "listings" : listings
    }
    
    return render(request, "cars/listing_list.html", context)