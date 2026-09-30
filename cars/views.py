from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .forms import UserRegistrationForm
from .models import Listing


# Create your views here.

@login_required
def dashboard(request):
    return render(request, "cars/registration/dashboard.html", {"section" : "dashboard"})



def register(request):
    if request.method == "POST":
        user_form = UserRegistrationForm(request.POST)
        
        if user_form.is_valid():
            new_user = user_form.save(commit=False)
            
            cd_password = user_form.cleaned_data['password'] 
            new_user.set_password(cd_password)
            new_user.save()
            
            return render(request, "cars/registration/register_done.html", {'new_user': new_user})
        
    else:    
        user_form = UserRegistrationForm()
    return render(request, "cars/registration/register.html", {'user_form' : user_form})
 



def listing_list(request):
    listings = Listing.objects.all()
    context = {
        "listings" : listings
    }
    
    return render(request, "cars/listing_list.html", context)




