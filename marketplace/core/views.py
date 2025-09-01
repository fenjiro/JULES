from django.shortcuts import render, redirect
from .forms import SellerRegistrationForm

# Create your views here.

def seller_registration(request):
    if request.method == 'POST':
        form = SellerRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            # Redirect to a success page, for now let's use the root URL
            return redirect('/')
    else:
        form = SellerRegistrationForm()
    return render(request, 'registration/seller_registration.html', {'form': form})
