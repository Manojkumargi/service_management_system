from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomerRegistrationForm

def customer_register(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        form = CustomerRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = CustomerRegistrationForm()
        
    return render(request, 'accounts/register.html', {'form': form})
