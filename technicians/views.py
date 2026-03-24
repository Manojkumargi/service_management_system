from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from .models import Technician
from .forms import TechnicianCreationForm

def is_admin(user):
    return user.is_authenticated and user.role == 'Admin'

@user_passes_test(is_admin)
def technician_list(request):
    technicians = Technician.objects.all()
    return render(request, 'technicians/technician_list.html', {'technicians': technicians})

@user_passes_test(is_admin)
def technician_create(request):
    if request.method == 'POST':
        form = TechnicianCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('technician_list')
    else:
        form = TechnicianCreationForm()
    return render(request, 'technicians/technician_form.html', {'form': form, 'title': 'Add Technician'})

@user_passes_test(is_admin)
def technician_delete(request, pk):
    technician = get_object_or_404(Technician, pk=pk)
    if request.method == 'POST':
        technician.user.delete() # Also deletes Technician due to CASCADE
        return redirect('technician_list')
    return render(request, 'technicians/technician_confirm_delete.html', {'technician': technician})
